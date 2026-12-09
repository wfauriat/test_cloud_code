"""Verification tests for uqkit.sensitivity and uqkit.calibration."""

from __future__ import annotations

import numpy as np
import pytest

from uqkit.calibration import (
    CalibrationProblem,
    GaussianLikelihood,
    check_empirical_coverage,
    laplace_posterior,
    mcmc_posterior,
    summarize_posterior,
)
from uqkit.doe import sample_lhs
from uqkit.sensitivity import (
    field_sobol_maps,
    morris_analysis,
    sobol_indices,
    sobol_indices_from_samples,
)
from uqkit.space import Parameter, ParameterSpace
from uqkit.surrogates.field import FieldSurrogate
from uqkit.surrogates.gp import GaussianProcessSurrogate


def _ishigami(x: np.ndarray, a: float = 7.0, b: float = 0.1) -> np.ndarray:
    x1, x2, x3 = x[:, 0], x[:, 1], x[:, 2]
    return np.sin(x1) + a * (np.sin(x2) ** 2) + b * (x3 ** 4) * np.sin(x1)


def _ishigami_exact_sobol(a: float = 7.0, b: float = 0.1) -> tuple[np.ndarray, np.ndarray]:
    v1 = 0.5 + b * (np.pi ** 4) / 5.0 + (b ** 2) * (np.pi ** 8) / 50.0
    v2 = (a ** 2) / 8.0
    v13 = 8.0 * (b ** 2) * (np.pi ** 8) / 225.0
    v_tot = v1 + v2 + v13
    s1 = np.array([v1 / v_tot, v2 / v_tot, 0.0], dtype=np.float64)
    st = np.array([(v1 + v13) / v_tot, v2 / v_tot, v13 / v_tot], dtype=np.float64)
    return s1, st


def test_ishigami_sobol_within_bootstrap_ci() -> None:
    space = ParameterSpace(
        [
            Parameter("x1", "uniform", (-np.pi, np.pi)),
            Parameter("x2", "uniform", (-np.pi, np.pi)),
            Parameter("x3", "uniform", (-np.pi, np.pi)),
        ]
    )
    res = sobol_indices(
        _ishigami,
        space,
        n=4096,
        seed=42,
        n_bootstrap=300,
        ci_level=0.95,
    )
    s1_exact, st_exact = _ishigami_exact_sobol()

    assert res.S1.shape == (3,)
    assert res.ST.shape == (3,)
    assert np.allclose(res.S1, s1_exact, atol=0.03)
    assert np.allclose(res.ST, st_exact, atol=0.03)

    # Exact analytic indices must fall inside (or within tiny MC tolerance of) 95% bootstrap CIs
    assert np.all(s1_exact >= res.S1_ci_low - 1e-3)
    assert np.all(s1_exact <= res.S1_ci_high + 1e-3)
    assert np.all(st_exact >= res.ST_ci_low - 1e-3)
    assert np.all(st_exact <= res.ST_ci_high + 1e-3)


def test_morris_screening_ranking() -> None:
    space = ParameterSpace(
        [
            Parameter("linear", "uniform", (0.0, 1.0)),
            Parameter("nonlinear", "uniform", (0.0, 1.0)),
            Parameter("inactive", "uniform", (0.0, 1.0)),
        ]
    )

    def fn(x: np.ndarray) -> np.ndarray:
        return 4.0 * x[:, 0] + 5.0 * (x[:, 1] - 0.5) ** 2

    res = morris_analysis(fn, space, n_trajectories=30, num_levels=6, seed=7)
    assert res.mu_star[2] == pytest.approx(0.0, abs=1e-12)
    assert res.sigma[2] == pytest.approx(0.0, abs=1e-12)
    assert res.mu_star[0] > 3.5
    assert res.sigma[0] < 1e-10  # purely linear
    assert res.mu_star[1] > 1.0
    assert res.sigma[1] > 1.0  # strongly nonlinear
    assert res.ranking()[-1] == "inactive"


def test_field_sobol_maps_direct_and_pod_surrogate() -> None:
    space = ParameterSpace(
        [
            Parameter("left", "uniform", (0.0, 1.0)),
            Parameter("right", "uniform", (0.0, 1.0)),
            Parameter("dummy", "uniform", (0.0, 1.0)),
        ]
    )
    nx, ny = 8, 5
    gx = np.linspace(0.0, 1.0, nx)
    gy = np.linspace(0.0, 1.0, ny)
    xx, _ = np.meshgrid(gx, gy, indexing="ij")
    x_flat = xx.ravel()  # (40,)

    def field_fn(theta: np.ndarray) -> np.ndarray:
        # Linear spatial blend from left parameter (x=0) to right parameter (x=1)
        return theta[:, 0:1] * (1.0 - x_flat[None, :]) + theta[:, 1:2] * x_flat[None, :]

    direct = field_sobol_maps(field_fn, space, n=512, seed=11)
    assert direct.S1.shape == (3, nx * ny)
    assert direct.ST.shape == (3, nx * ny)

    left_edge = x_flat == 0.0
    right_edge = x_flat == 1.0
    assert np.allclose(direct.S1[0, left_edge], 1.0, atol=0.03)
    assert np.allclose(direct.S1[1, left_edge], 0.0, atol=0.03)
    assert np.allclose(direct.S1[0, right_edge], 0.0, atol=0.03)
    assert np.allclose(direct.S1[1, right_edge], 1.0, atol=0.03)
    assert np.allclose(direct.ST[2], 0.0, atol=1e-12)

    # Now test POD-accelerated FieldSurrogate path
    x_train = sample_lhs(space, n=40, seed=12)
    f_train = field_fn(x_train)
    fsurr = FieldSurrogate(
        surrogate_type="pce",
        surrogate_kwargs={"degree": 2, "space": space},
        energy_threshold=0.9999,
    ).fit(x_train, f_train)

    pod_res = field_sobol_maps(fsurr, space, n=512, seed=11)
    assert np.allclose(pod_res.S1, direct.S1, atol=0.03)
    assert np.allclose(pod_res.ST, direct.ST, atol=0.03)


def test_sensitivity_nan_policy() -> None:
    space = ParameterSpace(
        [
            Parameter("x1", "uniform", (0.0, 1.0)),
            Parameter("x2", "uniform", (0.0, 1.0)),
        ]
    )
    n = 64
    y = np.ones(n * 4, dtype=np.float64)
    y[3] = np.nan

    with pytest.raises(ValueError, match="non-finite"):
        sobol_indices_from_samples(y, n=n, d=2, nan_policy="raise")

    res = sobol_indices_from_samples(y, n=n, d=2, n_bootstrap=20, nan_policy="omit")
    assert res.n_valid == n - 1

    def flaky_model(x: np.ndarray) -> np.ndarray:
        out = 2.0 * x[:, 0] + x[:, 1]
        out[0] = np.nan
        return out

    with pytest.raises(ValueError, match="non-finite"):
        morris_analysis(flaky_model, space, n_trajectories=10, nan_policy="raise")

    m_res = morris_analysis(flaky_model, space, n_trajectories=10, nan_policy="omit")
    assert np.all(m_res.n_valid_effects >= 9)


def test_conjugate_linear_gaussian_calibration() -> None:
    # Prior: theta ~ N(mu_0, Sigma_0)
    mu0 = np.array([1.0, -0.5], dtype=np.float64)
    std0 = np.array([1.5, 1.0], dtype=np.float64)
    sigma0 = np.diag(std0 ** 2)
    space = ParameterSpace(
        [
            Parameter("theta0", "normal", (float(mu0[0]), float(std0[0]))),
            Parameter("theta1", "normal", (float(mu0[1]), float(std0[1]))),
        ]
    )

    a_mat = np.array(
        [
            [2.0, -1.0],
            [0.5, 1.5],
            [-1.0, 2.0],
            [1.0, 1.0],
        ],
        dtype=np.float64,
    )
    y_obs = np.array([2.1, -0.2, -1.8, 1.3], dtype=np.float64)
    obs_var = np.array([0.04, 0.09, 0.04, 0.16], dtype=np.float64)
    surr_std = np.array([0.1, 0.05, 0.1, 0.05], dtype=np.float64)
    total_var = obs_var + surr_std ** 2

    # Exact closed-form Gaussian posterior
    prec0 = np.linalg.inv(sigma0)
    prec_obs = np.diag(1.0 / total_var)
    cov_exact = np.linalg.inv(prec0 + a_mat.T @ prec_obs @ a_mat)
    mean_exact = cov_exact @ (prec0 @ mu0 + a_mat.T @ prec_obs @ y_obs)

    def linear_surrogate(theta: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        return a_mat @ theta, surr_std

    prob = CalibrationProblem(
        space=space,
        forward_model=linear_surrogate,
        likelihood=GaussianLikelihood(y_obs=y_obs, obs_cov=obs_var),
        include_surrogate_variance=True,
    )

    lap = laplace_posterior(prob, n_starts=3, seed=42, n_samples=2000)
    assert np.allclose(lap.mean, mean_exact, atol=1e-4)
    assert np.allclose(lap.cov, cov_exact, atol=1e-4)

    mh = mcmc_posterior(
        prob,
        n_samples=2500,
        n_chains=4,
        burn_in=500,
        method="adaptive_mh",
        seed=42,
    )
    assert np.all(mh.diagnostics.r_hat < 1.05)
    assert np.all(mh.diagnostics.ess > 400.0)
    assert 0.15 < mh.acceptance_rate < 0.75
    assert np.allclose(mh.mean, mean_exact, atol=0.02)
    assert np.allclose(mh.cov, cov_exact, atol=0.015)

    ens = mcmc_posterior(
        prob,
        n_samples=1200,
        n_chains=6,
        burn_in=300,
        method="ensemble",
        seed=43,
    )
    assert np.all(ens.diagnostics.r_hat < 1.05)
    assert np.allclose(ens.mean, mean_exact, atol=0.025)

    summary = summarize_posterior(mh.samples, names=prob.names)
    assert np.allclose(summary.mean, mh.mean)
    cov_check = check_empirical_coverage(mh.samples, mean_exact, level=0.95)
    assert cov_check.all_covered


def test_surrogate_uncertainty_inflates_posterior_variance() -> None:
    space = ParameterSpace([Parameter("theta", "uniform", (-2.0, 2.0))])

    # Sparse GP training set so predictive std is non-trivial away from training points
    x_train = np.array([[-1.5], [0.0], [1.5]], dtype=np.float64)
    y_train = 2.0 * x_train[:, 0] + 0.3 * (x_train[:, 0] ** 2)
    gp = GaussianProcessSurrogate(kernel="matern52", noise_variance=1e-6, seed=42).fit(
        x_train, y_train
    )

    # Observe at theta_true = 0.75 (between training points -> nonzero GP predictive std)
    y_obs = np.array([2.0 * 0.75 + 0.3 * (0.75 ** 2)], dtype=np.float64)
    lik = GaussianLikelihood(y_obs=y_obs, obs_cov=0.01)

    prob_no_surr = CalibrationProblem(
        space=space,
        forward_model=gp,
        likelihood=lik,
        include_surrogate_variance=False,
    )
    prob_with_surr = CalibrationProblem(
        space=space,
        forward_model=gp,
        likelihood=lik,
        include_surrogate_variance=True,
    )

    lap_no = laplace_posterior(prob_no_surr, n_starts=3, seed=42, n_samples=500)
    lap_with = laplace_posterior(prob_with_surr, n_starts=3, seed=42, n_samples=500)
    assert lap_with.std[0] > lap_no.std[0]

    mcmc_no = mcmc_posterior(
        prob_no_surr, n_samples=1500, n_chains=4, burn_in=400, seed=42
    )
    mcmc_with = mcmc_posterior(
        prob_with_surr, n_samples=1500, n_chains=4, burn_in=400, seed=42
    )
    assert mcmc_with.std[0] > mcmc_no.std[0]
    assert np.all(mcmc_with.diagnostics.r_hat < 1.05)
