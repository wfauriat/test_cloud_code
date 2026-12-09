#!/usr/bin/env python3
"""End-to-end steady-regime UQ study on the DFG 2D-1 cylinder benchmark.

Executes:
1. Campaign design (N=80 Sobol samples on `campaign` mesh) + corner robustness checks.
2. Owned GP and PCE scalar surrogates + WeightedPOD FieldSurrogates (u, v, p)
   with 5-fold CV (Q2, RMSE, NRMSE, 90%/95% predictive coverage).
3. Learning curves (Q2 vs N in {12, 20, 32, 48, 64}) comparing GP, PCE, and
   sklearn LinearRegression baseline on a held-out 16-sample test set.
4. Sobol sensitivity analysis (S1, ST with 95% bootstrap CIs), Morris screening,
   spatial per-node Sobol maps on velocity u, and dimensional-analysis verification.
5. No-inverse-crime Bayesian calibration using 12 `fine`-mesh synthetic truths,
   identifiability check (with vs without dimensional Delta_p), Laplace & MCMC
   posteriors with surrogate variance, R-hat/ESS diagnostics, and 90%/95% coverage.
6. Publication-quality figures in `docs/figures/steady_*.png` and JSON summary in
   `runs/steady_study/summary.json`.
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

import matplotlib
import numpy as np
from matplotlib.tri import Triangulation
from sklearn.linear_model import LinearRegression

from ufe.assembly import assemble_mass_p1, assemble_mass_p2
from ufe.geometry import DFGGeometry
from ufe.mesh import generate_dfg_mesh
from ufe.steady import (
    STATUS_DIVERGED,
    STATUS_MESH_ERROR,
    STATUS_NON_CONVERGED,
    STATUS_OK,
    SteadyConfig,
    solve_steady_ns,
)
from uqkit.calibration import (
    CalibrationProblem,
    GaussianLikelihood,
    check_empirical_coverage,
    laplace_posterior,
    mcmc_posterior,
    summarize_posterior,
)
from uqkit.dataset import EvalResult, RunStatus, StudyRunner
from uqkit.doe import sample_lhs, sample_sobol
from uqkit.sensitivity import field_sobol_maps, morris_analysis, sobol_indices
from uqkit.space import Parameter, ParameterSpace
from uqkit.surrogates import (
    FieldSurrogate,
    GaussianProcessSurrogate,
    PCESurrogate,
    cross_validate_surrogate,
    q2_score,
)

ROOT = Path(__file__).resolve().parents[1]

SCALAR_QOIS = ("C_D", "C_L", "Delta_p", "L_a")
PARAM_NAMES = ("U_max", "nu", "cy", "rx")
RUNS_DIR = ROOT / "runs" / "steady_study"
FIG_DIR = ROOT / "docs" / "figures"

_STATUS_MAP = {
    STATUS_OK: RunStatus.OK,
    STATUS_NON_CONVERGED: RunStatus.NON_CONVERGED,
    STATUS_DIVERGED: RunStatus.DIVERGED,
    STATUS_MESH_ERROR: RunStatus.MESH_ERROR,
}


def make_parameter_space() -> ParameterSpace:
    """Define the 4D steady-regime DFG parameter space (Re ~ 9..37)."""
    return ParameterSpace(
        [
            Parameter("U_max", "uniform", (0.20, 0.40), role="uncertain", default=0.30),
            Parameter("nu", "uniform", (8.0e-4, 1.3e-3), role="uncertain", default=1.0e-3),
            Parameter("cy", "uniform", (0.185, 0.215), role="uncertain", default=0.20),
            Parameter("rx", "uniform", (0.045, 0.055), role="uncertain", default=0.05),
        ]
    )


def _evaluate_dfg(params: dict[str, float], level: str, save_fields: bool) -> EvalResult:
    """Evaluate steady Navier-Stokes on DFG cylinder at given mesh level."""
    t0 = time.perf_counter()
    geom = DFGGeometry(cy=float(params["cy"]), rx=float(params["rx"]), ry=float(params["rx"]))
    try:
        mesh = generate_dfg_mesh(level=level, geometry=geom)
    except Exception as exc:  # noqa: BLE001
        return EvalResult(
            params=params,
            status=RunStatus.MESH_ERROR,
            runtime_s=time.perf_counter() - t0,
            error_message=f"{type(exc).__name__}: {exc}",
        )

    cfg = SteadyConfig(nu=float(params["nu"]), u_max=float(params["U_max"]))
    res = solve_steady_ns(mesh, cfg, geometry=geom)
    run_status = _STATUS_MAP.get(res.status, RunStatus.FAILED)

    scalars: dict[str, float] = {}
    fields: dict[str, np.ndarray] = {}
    if run_status == RunStatus.OK:
        scalars = {k: float(res.qois[k]) for k in SCALAR_QOIS}
        if save_fields:
            fields = {"u": res.u, "v": res.v, "p": res.p}

    return EvalResult(
        params=params,
        status=run_status,
        scalars=scalars,
        fields=fields,
        runtime_s=float(res.runtime_s),
        metadata={
            "level": level,
            "iterations": int(res.iterations),
            "residual_norm": float(res.residual_norm),
            "topology_hash": str(mesh.metadata["topology_hash"]),
        },
    )


def evaluate_steady_campaign(params: dict[str, float]) -> EvalResult:
    """Top-level picklable evaluator for `campaign` mesh with fields."""
    return _evaluate_dfg(params, level="campaign", save_fields=True)


def evaluate_steady_fine(params: dict[str, float]) -> EvalResult:
    """Top-level picklable evaluator for `fine` mesh (scalars only)."""
    return _evaluate_dfg(params, level="fine", save_fields=False)


class _MultiScalarSurrogate:
    """Adapter bundling independent GP surrogates for Bayesian calibration."""

    def __init__(self, surrogates: dict[str, GaussianProcessSurrogate], qoi_names: tuple[str, ...]) -> None:
        self.surrogates = surrogates
        self.qoi_names = qoi_names

    def predict(self, x: np.ndarray, return_std: bool = True) -> tuple[np.ndarray, np.ndarray] | np.ndarray:
        x_arr = np.asarray(x, dtype=np.float64)
        is_1d = x_arr.ndim == 1
        means = []
        stds = []
        for k in self.qoi_names:
            if return_std:
                m, s = self.surrogates[k].predict(x_arr, return_std=True)
                means.append(m)
                stds.append(s)
            else:
                m = self.surrogates[k].predict(x_arr, return_std=False)
                means.append(m)
        if is_1d:
            m_out = np.array(means, dtype=np.float64)
            if not return_std:
                return m_out
            return m_out, np.array(stds, dtype=np.float64)
        m_out = np.column_stack(means)
        if not return_std:
            return m_out
        return m_out, np.column_stack(stds)


class _FixedNuWrapper:
    """Fix `nu` at a constant value when calibrating `(U_max, cy, rx)`."""

    def __init__(self, multi_surr: _MultiScalarSurrogate, nu_fixed: float) -> None:
        self.multi_surr = multi_surr
        self.nu_fixed = float(nu_fixed)

    def predict(self, x: np.ndarray, return_std: bool = True) -> tuple[np.ndarray, np.ndarray] | np.ndarray:
        x_arr = np.asarray(x, dtype=np.float64)
        if x_arr.ndim == 1:
            full = np.array([x_arr[0], self.nu_fixed, x_arr[1], x_arr[2]], dtype=np.float64)
        else:
            nu_col = np.full((x_arr.shape[0], 1), self.nu_fixed, dtype=np.float64)
            full = np.hstack([x_arr[:, :1], nu_col, x_arr[:, 1:3]])
        return self.multi_surr.predict(full, return_std=return_std)


def run_campaign_and_corners(space: ParameterSpace) -> tuple[Any, Any]:
    """Run N=80 Sobol campaign and corner-of-box robustness checks."""
    print("[1/6] Running N=80 Sobol campaign on 'campaign' mesh...")
    x_sobol = sample_sobol(space, n=80, seed=42)
    runner = StudyRunner(
        evaluate_steady_campaign,
        checkpoint_path=RUNS_DIR / "campaign",
        max_workers=2,
    )
    ds = runner.run(x_sobol, space=space)

    # Corner-of-box robustness checks + 1 intentional out-of-domain wall collision
    corners = [
        {"U_max": 0.20, "nu": 1.3e-3, "cy": 0.185, "rx": 0.045},  # min Re corner
        {"U_max": 0.40, "nu": 8.0e-4, "cy": 0.215, "rx": 0.055},  # max Re corner
        {"U_max": 0.40, "nu": 8.0e-4, "cy": 0.185, "rx": 0.055},  # max Re, low cy
        {"U_max": 0.20, "nu": 8.0e-4, "cy": 0.215, "rx": 0.045},  # low U_max, low nu
        {"U_max": 0.30, "nu": 1.0e-3, "cy": 0.040, "rx": 0.050},  # wall collision -> MESH_ERROR
    ]
    corner_runner = StudyRunner(
        evaluate_steady_campaign,
        checkpoint_path=RUNS_DIR / "corners",
        max_workers=2,
    )
    corner_ds = corner_runner.run(corners, space=space)
    return ds, corner_ds


def run_surrogates_and_cv(
    ds: Any,
    space: ParameterSpace,
) -> tuple[dict[str, Any], dict[str, GaussianProcessSurrogate], FieldSurrogate, Any]:
    """Run 5-fold CV for GP, PCE, and FieldSurrogates, plus learning curves."""
    print("[2/6] Fitting surrogates, running 5-fold CV, and computing learning curves...")
    cv_results: dict[str, Any] = {"scalars": {}, "fields": {}, "learning_curves": {}}
    full_gps: dict[str, GaussianProcessSurrogate] = {}

    for qoi in SCALAR_QOIS:
        x_ok, y_ok = ds.get_valid_scalars(qoi)
        gp_cv = cross_validate_surrogate(
            lambda: GaussianProcessSurrogate(kernel="matern52", mean="constant", n_restarts=3, seed=42),
            x_ok,
            y_ok,
            n_splits=5,
            seed=42,
        )
        pce_cv = cross_validate_surrogate(
            lambda: PCESurrogate(degree=3, space=space, method="ridge", alpha=1e-6),
            x_ok,
            y_ok,
            n_splits=5,
            seed=42,
        )
        cv_results["scalars"][qoi] = {
            "gp": {
                "q2": gp_cv.q2,
                "rmse": gp_cv.rmse,
                "nrmse": gp_cv.nrmse,
                "cov90": gp_cv.coverage[0.90],
                "cov95": gp_cv.coverage[0.95],
                "y_true": y_ok,
                "y_pred": gp_cv.y_pred,
                "y_std": gp_cv.y_std,
            },
            "pce": {
                "q2": pce_cv.q2,
                "rmse": pce_cv.rmse,
                "nrmse": pce_cv.nrmse,
                "y_true": y_ok,
                "y_pred": pce_cv.y_pred,
            },
        }
        gp_full = GaussianProcessSurrogate(kernel="matern52", mean="constant", n_restarts=3, seed=42)
        gp_full.fit(x_ok, y_ok)
        full_gps[qoi] = gp_full

    # Learning curves on nested Sobol prefixes N in {12, 20, 32, 48, 64}, evaluated on held-out [64:80]
    train_sizes = [12, 20, 32, 48, 64]
    for qoi in SCALAR_QOIS:
        x_ok, y_ok = ds.get_valid_scalars(qoi)
        x_pool, y_pool = x_ok[:64], y_ok[:64]
        x_test, y_test = x_ok[64:80], y_ok[64:80]
        lc_qoi: dict[str, list[float]] = {"N": train_sizes, "gp_q2": [], "pce_q2": [], "lin_q2": []}
        for n_tr in train_sizes:
            x_tr, y_tr = x_pool[:n_tr], y_pool[:n_tr]
            gp_m = GaussianProcessSurrogate(kernel="matern52", mean="constant", n_restarts=3, seed=42).fit(x_tr, y_tr)
            pce_m = PCESurrogate(degree=3, space=space, method="ridge", alpha=1e-5).fit(x_tr, y_tr)
            lin_m = LinearRegression().fit(x_tr, y_tr)

            lc_qoi["gp_q2"].append(float(q2_score(y_test, gp_m.predict(x_test, return_std=False))))
            lc_qoi["pce_q2"].append(float(q2_score(y_test, pce_m.predict(x_test, return_std=False))))
            lc_qoi["lin_q2"].append(float(q2_score(y_test, lin_m.predict(x_test))))
        cv_results["learning_curves"][qoi] = lc_qoi

    # Field surrogates with FE mass matrices
    ref_mesh = generate_dfg_mesh("campaign", DFGGeometry())
    m_p2 = assemble_mass_p2(ref_mesh)
    m_p1 = assemble_mass_p1(ref_mesh)

    for fname, w_mat in (("u", m_p2), ("v", m_p2), ("p", m_p1)):
        x_f, f_ok = ds.get_valid_fields(fname)
        f_cv = cross_validate_surrogate(
            lambda w=w_mat: FieldSurrogate(
                surrogate_type="gp",
                surrogate_kwargs={"kernel": "matern52", "mean": "constant", "n_restarts": 2, "seed": 42},
                energy_threshold=0.999,
                weight_matrix=w,
            ),
            x_f,
            f_ok,
            n_splits=5,
            seed=42,
        )
        cv_results["fields"][fname] = {
            "q2": f_cv.q2,
            "rmse": f_cv.rmse,
            "nrmse": f_cv.nrmse,
            "cov90": f_cv.coverage[0.90],
            "cov95": f_cv.coverage[0.95],
        }

    x_u, u_ok = ds.get_valid_fields("u")
    field_surr_u = FieldSurrogate(
        surrogate_type="gp",
        surrogate_kwargs={"kernel": "matern52", "mean": "constant", "n_restarts": 2, "seed": 42},
        energy_threshold=0.999,
        weight_matrix=m_p2,
    ).fit(x_u, u_ok)

    return cv_results, full_gps, field_surr_u, ref_mesh


def run_sensitivity_and_dim_check(
    space: ParameterSpace,
    full_gps: dict[str, GaussianProcessSurrogate],
    field_surr_u: FieldSurrogate,
) -> dict[str, Any]:
    """Compute Sobol indices, Morris screening, field Sobol maps, and Re-similarity check."""
    print("[3/6] Running Sobol, Morris, field Sobol maps, and dimensional-analysis check...")
    sens: dict[str, Any] = {"sobol": {}, "morris": {}, "dim_check": {}}

    for qoi in SCALAR_QOIS:
        sob = sobol_indices(full_gps[qoi], space, n=2048, n_bootstrap=200, ci_level=0.95, seed=42)
        mor = morris_analysis(full_gps[qoi], space, n_trajectories=30, num_levels=4, seed=42)
        sens["sobol"][qoi] = sob.to_dict()
        sens["morris"][qoi] = {
            "names": mor.names,
            "mu": mor.mu.tolist(),
            "mu_star": mor.mu_star.tolist(),
            "sigma": mor.sigma.tolist(),
            "ranking": mor.ranking(),
        }

    field_sob = field_sobol_maps(field_surr_u, space, n=512, seed=42)
    sens["field_u"] = field_sob

    # Direct dimensional-analysis check: two points with identical Re = 20.0 at nominal geometry
    p_a = {"U_max": 0.24, "nu": 8.0e-4, "cy": 0.20, "rx": 0.05}
    p_b = {"U_max": 0.36, "nu": 1.2e-3, "cy": 0.20, "rx": 0.05}
    res_a = evaluate_steady_campaign(p_a)
    res_b = evaluate_steady_campaign(p_b)
    sens["dim_check"] = {
        "Re_a": (2.0 / 3.0) * p_a["U_max"] * (2.0 * p_a["rx"]) / p_a["nu"],
        "Re_b": (2.0 / 3.0) * p_b["U_max"] * (2.0 * p_b["rx"]) / p_b["nu"],
        "C_D_diff": abs(res_a.scalars["C_D"] - res_b.scalars["C_D"]),
        "C_L_diff": abs(res_a.scalars["C_L"] - res_b.scalars["C_L"]),
        "L_a_diff": abs(res_a.scalars["L_a"] - res_b.scalars["L_a"]),
        "Delta_p_ratio": res_b.scalars["Delta_p"] / res_a.scalars["Delta_p"],
        "expected_U_ratio_sq": (p_b["U_max"] / p_a["U_max"]) ** 2,
    }
    return sens


def run_calibration_study(
    space: ParameterSpace,
    full_gps: dict[str, GaussianProcessSurrogate],
) -> dict[str, Any]:
    """Run no-inverse-crime calibration on 12 fine-mesh synthetic truths."""
    print("[4/6] Running no-inverse-crime Bayesian calibration (12 fine-mesh truths)...")
    # Calibrate 3D space (U_max, cy, rx) with nu=1e-3 AND check 4D identifiability
    cal_space_3d = ParameterSpace(
        [
            Parameter("U_max", "uniform", (0.20, 0.40), role="calibrated", default=0.30),
            Parameter("cy", "uniform", (0.185, 0.215), role="calibrated", default=0.20),
            Parameter("rx", "uniform", (0.045, 0.055), role="calibrated", default=0.05),
        ]
    )
    x_truths_3d = sample_lhs(cal_space_3d, n=12, seed=77)
    truth_dicts = [
        {"U_max": float(r[0]), "nu": 1.0e-3, "cy": float(r[1]), "rx": float(r[2])}
        for r in x_truths_3d
    ]

    fine_runner = StudyRunner(
        evaluate_steady_fine,
        checkpoint_path=RUNS_DIR / "fine_truths",
        max_workers=2,
    )
    fine_ds = fine_runner.run(truth_dicts, space=space)

    # Realistic observation noise stds (larger than ~0.1-0.5% fine-vs-campaign discrepancy)
    obs_stds = np.array([0.03, 0.001, 0.002, 0.002], dtype=np.float64)
    obs_cov = obs_stds ** 2
    rng = np.random.default_rng(2026)

    multi_surr = _MultiScalarSurrogate(full_gps, SCALAR_QOIS)
    forward_3d = _FixedNuWrapper(multi_surr, nu_fixed=1.0e-3)

    lap_cov_90: list[np.ndarray] = []
    lap_cov_95: list[np.ndarray] = []
    mcmc_cov_90: list[np.ndarray] = []
    mcmc_cov_95: list[np.ndarray] = []
    r_hats: list[np.ndarray] = []
    ess_list: list[np.ndarray] = []
    acc_rates: list[float] = []
    cases: list[dict[str, Any]] = []

    for i in range(len(truth_dicts)):
        theta_true = x_truths_3d[i]
        y_fine = np.array([fine_ds.scalars[k][i] for k in SCALAR_QOIS], dtype=np.float64)
        y_obs = y_fine + rng.normal(0.0, obs_stds)

        lik = GaussianLikelihood(y_obs=y_obs, obs_cov=obs_cov)
        prob = CalibrationProblem(
            space=cal_space_3d,
            forward_model=forward_3d,
            likelihood=lik,
            include_surrogate_variance=True,
        )

        lap = laplace_posterior(prob, n_starts=5, seed=100 + i, n_samples=2000)
        mcmc = mcmc_posterior(
            prob,
            n_samples=1500,
            n_chains=4,
            burn_in=500,
            method="adaptive_mh",
            seed=200 + i,
        )

        lap_c90 = check_empirical_coverage(lap.samples, theta_true, level=0.90)
        lap_c95 = check_empirical_coverage(lap.samples, theta_true, level=0.95)
        mc_c90 = check_empirical_coverage(mcmc.samples, theta_true, level=0.90)
        mc_c95 = check_empirical_coverage(mcmc.samples, theta_true, level=0.95)

        lap_cov_90.append(lap_c90.covered)
        lap_cov_95.append(lap_c95.covered)
        mcmc_cov_90.append(mc_c90.covered)
        mcmc_cov_95.append(mc_c95.covered)
        r_hats.append(mcmc.diagnostics.r_hat)
        ess_list.append(mcmc.diagnostics.ess)
        acc_rates.append(mcmc.acceptance_rate)

        cases.append(
            {
                "theta_true": theta_true,
                "y_obs": y_obs,
                "lap_mean": lap.mean,
                "lap_std": lap.std,
                "lap_samples": lap.samples,
                "mcmc_mean": mcmc.mean,
                "mcmc_std": mcmc.std,
                "mcmc_samples": mcmc.samples,
                "mcmc_summary": summarize_posterior(mcmc.samples, names=cal_space_3d.names),
            }
        )

    # Identifiability experiment on case 0 in full 4D (U_max, nu, cy, rx):
    # Compare 4D calibration WITHOUT Delta_p (only C_D, C_L, L_a) vs WITH Delta_p
    y_fine_0 = np.array([fine_ds.scalars[k][0] for k in SCALAR_QOIS], dtype=np.float64)
    y_obs_0 = y_fine_0 + np.array([0.005, 0.0002, 0.0005, 0.0005])
    prob_no_dp = CalibrationProblem(
        space=space,
        forward_model=_MultiScalarSurrogate(full_gps, ("C_D", "C_L", "L_a")),
        likelihood=GaussianLikelihood(y_obs_0[[0, 1, 3]], obs_cov[[0, 1, 3]]),
        include_surrogate_variance=True,
    )
    prob_with_dp = CalibrationProblem(
        space=space,
        forward_model=multi_surr,
        likelihood=GaussianLikelihood(y_obs_0, obs_cov),
        include_surrogate_variance=True,
    )
    lap_no_dp = laplace_posterior(prob_no_dp, n_starts=5, seed=42, n_samples=1000)
    lap_with_dp = laplace_posterior(prob_with_dp, n_starts=5, seed=42, n_samples=1000)

    def _corr_u_nu(cov: np.ndarray) -> float:
        return float(cov[0, 1] / np.sqrt(max(cov[0, 0] * cov[1, 1], 1e-30)))

    return {
        "param_names": cal_space_3d.names,
        "obs_stds": obs_stds.tolist(),
        "n_truths": len(truth_dicts),
        "laplace_cov90_per_param": np.mean(lap_cov_90, axis=0).tolist(),
        "laplace_cov95_per_param": np.mean(lap_cov_95, axis=0).tolist(),
        "laplace_cov90_overall": float(np.mean(lap_cov_90)),
        "laplace_cov95_overall": float(np.mean(lap_cov_95)),
        "mcmc_cov90_per_param": np.mean(mcmc_cov_90, axis=0).tolist(),
        "mcmc_cov95_per_param": np.mean(mcmc_cov_95, axis=0).tolist(),
        "mcmc_cov90_overall": float(np.mean(mcmc_cov_90)),
        "mcmc_cov95_overall": float(np.mean(mcmc_cov_95)),
        "max_rhat": float(np.max(r_hats)),
        "min_ess": float(np.min(ess_list)),
        "mean_acceptance": float(np.mean(acc_rates)),
        "identifiability": {
            "without_Delta_p_std": lap_no_dp.std.tolist(),
            "without_Delta_p_corr_U_nu": _corr_u_nu(lap_no_dp.cov),
            "with_Delta_p_std": lap_with_dp.std.tolist(),
            "with_Delta_p_corr_U_nu": _corr_u_nu(lap_with_dp.cov),
        },
        "cases": cases,
    }


def make_figures(
    cv_results: dict[str, Any],
    sens: dict[str, Any],
    cal: dict[str, Any],
    ref_mesh: Any,
) -> list[str]:
    """Generate all 5 publication-quality PNG figures in docs/figures/."""
    print("[5/6] Generating publication-quality figures...")
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIG_DIR.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(
        {
            "font.size": 10,
            "axes.titlesize": 11,
            "axes.labelsize": 10,
            "legend.fontsize": 8.5,
            "figure.dpi": 150,
        }
    )
    generated: list[str] = []

    # 1. Learning curves
    fig, axes = plt.subplots(2, 2, figsize=(10, 7.2), sharex=True)
    for ax, qoi in zip(axes.ravel(), SCALAR_QOIS, strict=True):
        lc = cv_results["learning_curves"][qoi]
        n_vals = lc["N"]
        ax.plot(n_vals, lc["gp_q2"], "o-", lw=2, label="GP (Matérn 5/2)")
        ax.plot(n_vals, lc["pce_q2"], "s--", lw=1.8, label="PCE (deg 3, ridge)")
        ax.plot(n_vals, lc["lin_q2"], "^:", lw=1.6, label="Linear Regression")
        ax.set_title(f"Learning Curve: {qoi}")
        ax.set_ylabel(r"Held-out $Q^2$")
        ax.set_ylim(min(0.4, min(lc["lin_q2"]) - 0.05), 1.02)
        ax.grid(True, alpha=0.3)
        ax.legend(loc="lower right")
    axes[1, 0].set_xlabel("Training sample size N")
    axes[1, 1].set_xlabel("Training sample size N")
    fig.suptitle("Steady DFG Cylinder: Surrogate Learning Curves (Held-out Test N=16)", fontweight="bold")
    fig.tight_layout()
    p1 = FIG_DIR / "steady_learning_curves.png"
    fig.savefig(p1, dpi=200)
    plt.close(fig)
    generated.append(str(p1.relative_to(ROOT)))

    # 2. Parity plots (5-fold CV GP with 95% predictive bars)
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    for ax, qoi in zip(axes.ravel(), SCALAR_QOIS, strict=True):
        d_gp = cv_results["scalars"][qoi]["gp"]
        yt, yp, ys = d_gp["y_true"], d_gp["y_pred"], d_gp["y_std"]
        lo, hi = float(np.min(yt)), float(np.max(yt))
        pad = 0.05 * (hi - lo)
        ax.errorbar(yt, yp, yerr=1.96 * ys, fmt="o", ms=4, alpha=0.75, elinewidth=1, capsize=2, label="GP CV ± 1.96σ")
        ax.plot([lo - pad, hi + pad], [lo - pad, hi + pad], "k--", lw=1.2, label="1:1 line")
        ax.set_title(f"{qoi}: Q²={d_gp['q2']:.5f}, 95% cov={d_gp['cov95']:.1%}")
        ax.set_xlabel(f"True {qoi} (campaign)")
        ax.set_ylabel(f"CV Predicted {qoi}")
        ax.grid(True, alpha=0.3)
        ax.legend(loc="upper left")
    fig.suptitle("5-Fold Cross-Validation Parity Plots (GP Surrogate, N=80)", fontweight="bold")
    fig.tight_layout()
    p2 = FIG_DIR / "steady_parity_plots.png"
    fig.savefig(p2, dpi=200)
    plt.close(fig)
    generated.append(str(p2.relative_to(ROOT)))

    # 3. Sobol indices S1, ST with 95% CIs
    fig, axes = plt.subplots(2, 2, figsize=(10, 7.5))
    x_pos = np.arange(len(PARAM_NAMES))
    width = 0.36
    for ax, qoi in zip(axes.ravel(), SCALAR_QOIS, strict=True):
        s = sens["sobol"][qoi]
        s1 = np.array(s["S1"])
        st = np.array(s["ST"])
        s1_err = [np.maximum(0.0, s1 - np.array(s["S1_ci_low"])), np.maximum(0.0, np.array(s["S1_ci_high"]) - s1)]
        st_err = [np.maximum(0.0, st - np.array(s["ST_ci_low"])), np.maximum(0.0, np.array(s["ST_ci_high"]) - st)]
        ax.bar(x_pos - width / 2, s1, width, yerr=s1_err, capsize=3, label="$S_1$ (first-order)")
        ax.bar(x_pos + width / 2, st, width, yerr=st_err, capsize=3, label="$S_T$ (total)")
        ax.set_xticks(x_pos)
        ax.set_xticklabels(PARAM_NAMES)
        ax.set_ylim(0, 1.05)
        ax.set_ylabel("Sobol Index")
        ax.set_title(f"Sobol Sensitivity: {qoi}")
        ax.grid(True, axis="y", alpha=0.3)
        ax.legend(loc="upper right")
    fig.suptitle("Global Sensitivity Analysis: Sobol Indices with 95% Bootstrap CIs", fontweight="bold")
    fig.tight_layout()
    p3 = FIG_DIR / "steady_sobol_indices.png"
    fig.savefig(p3, dpi=200)
    plt.close(fig)
    generated.append(str(p3.relative_to(ROOT)))

    # 4. Spatial field Sobol map for u-velocity
    field_sob = sens["field_u"]
    n_p1 = ref_mesh.n_p1_nodes
    tri_p1 = Triangulation(ref_mesh.nodes[:n_p1, 0], ref_mesh.nodes[:n_p1, 1], ref_mesh.triangles[:, :3])
    fig, axes = plt.subplots(4, 1, figsize=(11, 8.5), sharex=True, sharey=True)
    for idx, (ax, pname) in enumerate(zip(axes, PARAM_NAMES, strict=True)):
        st_p1 = np.clip(field_sob.ST[idx, :n_p1], 0.0, 1.0)
        tcf = ax.tricontourf(tri_p1, st_p1, levels=np.linspace(0.0, 1.0, 21), cmap="viridis")
        ax.set_aspect("equal")
        ax.set_ylabel("y [m]")
        ax.set_title(f"Total Sobol Index $S_T(x, y)$ for $u$-velocity: {pname}")
    axes[-1].set_xlabel("x [m]")
    cbar = fig.colorbar(tcf, ax=axes.ravel().tolist(), shrink=0.85, pad=0.02)
    cbar.set_label("$S_T$")
    fig.suptitle("Spatial Total-Effect Sobol Maps on DFG Channel (u-velocity)", fontweight="bold")
    p4 = FIG_DIR / "steady_field_sobol_map.png"
    fig.savefig(p4, dpi=200, bbox_inches="tight")
    plt.close(fig)
    generated.append(str(p4.relative_to(ROOT)))

    # 5. Calibration posteriors (Case 0 Laplace vs MCMC marginals + 12-truth coverage summary)
    fig, axes = plt.subplots(1, 4, figsize=(13.5, 3.6))
    case0 = cal["cases"][0]
    for j, pname in enumerate(cal["param_names"]):
        ax = axes[j]
        ax.hist(case0["mcmc_samples"][:, j], bins=30, density=True, alpha=0.55, label="MCMC")
        ax.hist(case0["lap_samples"][:, j], bins=30, density=True, histtype="step", lw=1.8, label="Laplace")
        ax.axvline(case0["theta_true"][j], color="red", ls="--", lw=1.8, label="True (fine)")
        ax.set_title(f"Posterior: {pname}")
        ax.set_xlabel(pname)
        ax.grid(True, alpha=0.3)
        if j == 0:
            ax.set_ylabel("Density")
            ax.legend(loc="upper right")

    ax_cov = axes[3]
    x_c = np.arange(2)
    w_c = 0.35
    ax_cov.bar(x_c - w_c / 2, [cal["laplace_cov90_overall"], cal["laplace_cov95_overall"]], w_c, label="Laplace")
    ax_cov.bar(x_c + w_c / 2, [cal["mcmc_cov90_overall"], cal["mcmc_cov95_overall"]], w_c, label="MCMC")
    ax_cov.axhline(0.90, color="gray", ls=":", lw=1.2, label="Nominal 90%/95%")
    ax_cov.axhline(0.95, color="gray", ls="--", lw=1.2)
    ax_cov.set_xticks(x_c)
    ax_cov.set_xticklabels(["90% CI", "95% CI"])
    ax_cov.set_ylim(0, 1.08)
    ax_cov.set_title(f"Empirical Coverage (N={cal['n_truths']})")
    ax_cov.legend(loc="lower right")
    ax_cov.grid(True, axis="y", alpha=0.3)

    fig.suptitle("No-Inverse-Crime Calibration (Fine-Mesh Synthetic Truths, Surrogate Variance Included)", fontweight="bold")
    fig.tight_layout()
    p5 = FIG_DIR / "steady_calibration_posteriors.png"
    fig.savefig(p5, dpi=200)
    plt.close(fig)
    generated.append(str(p5.relative_to(ROOT)))

    return generated


def main() -> None:
    t_wall0 = time.perf_counter()
    t_cpu0 = time.process_time()

    space = make_parameter_space()
    ds, corner_ds = run_campaign_and_corners(space)
    cv_results, full_gps, field_surr_u, ref_mesh = run_surrogates_and_cv(ds, space)
    sens = run_sensitivity_and_dim_check(space, full_gps, field_surr_u)
    cal = run_calibration_study(space, full_gps)
    figures = make_figures(cv_results, sens, cal, ref_mesh)

    wall_s = time.perf_counter() - t_wall0
    cpu_s = time.process_time() - t_cpu0

    # Save serializable summary JSON
    summary = {
        "n_campaign": len(ds),
        "n_campaign_ok": int(np.sum(ds.ok_mask())),
        "campaign_mean_solve_s": float(np.mean(ds.runtimes_s)),
        "corners": [
            {
                "params": {k: float(corner_ds.X[i, j]) for j, k in enumerate(corner_ds.param_names)},
                "status": corner_ds.statuses[i].value,
                "error": corner_ds.error_messages[i],
            }
            for i in range(len(corner_ds))
        ],
        "cv_scalars": {
            qoi: {
                "gp": {k: v for k, v in cv_results["scalars"][qoi]["gp"].items() if k not in ("y_true", "y_pred", "y_std")},
                "pce": {k: v for k, v in cv_results["scalars"][qoi]["pce"].items() if k not in ("y_true", "y_pred")},
            }
            for qoi in SCALAR_QOIS
        },
        "cv_fields": cv_results["fields"],
        "learning_curves": cv_results["learning_curves"],
        "sobol": sens["sobol"],
        "morris": sens["morris"],
        "dim_check": sens["dim_check"],
        "calibration": {k: v for k, v in cal.items() if k != "cases"},
        "figures": figures,
        "wall_seconds": wall_s,
        "cpu_seconds": cpu_s,
    }
    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    summary_path = RUNS_DIR / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"[6/6] Done in {wall_s:.2f}s wall ({cpu_s:.2f}s CPU). Summary -> {summary_path}")


if __name__ == "__main__":
    main()
