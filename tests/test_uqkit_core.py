"""Unit and verification tests for uqkit core modules."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest
from scipy import sparse, stats

from uqkit.dataset import EvalResult, RunStatus, StudyDataset, StudyRunner
from uqkit.doe import (
    sample_lhs,
    sample_mc,
    sample_morris,
    sample_saltelli,
    sample_sobol,
    sobol_indices_saltelli,
)
from uqkit.pod import WeightedPOD
from uqkit.space import Parameter, ParameterSpace
from uqkit.surrogates import (
    FieldSurrogate,
    GaussianProcessSurrogate,
    PCESurrogate,
    cross_validate_surrogate,
    predictive_coverage,
    q2_score,
)


def _parallel_test_eval(params: dict[str, float]) -> EvalResult:
    """Picklable top-level evaluator for ProcessPoolExecutor tests."""
    x = params["x"]
    y = params["y"]
    log_file = params.get("log_path_id", 0.0)
    _ = log_file
    if x < 0.0:
        return EvalResult(
            params=params,
            status=RunStatus.DIVERGED,
            error_message="Negative x diverged",
        )
    if abs(x - 0.5) < 1e-9:
        # Intentionally return NaN marked OK to test dataset invariant
        return EvalResult(
            params=params,
            status=RunStatus.OK,
            scalars={"obj": float("nan")},
        )
    return EvalResult(
        params=params,
        status=RunStatus.OK,
        scalars={"obj": x**2 + 2.0 * y},
        fields={"u": np.array([x, y, x + y], dtype=np.float64)},
    )


def test_parameter_space_transforms_and_logpdf() -> None:
    space = ParameterSpace(
        [
            Parameter("u", "uniform", (1.0, 3.0)),
            Parameter("n", "normal", (2.0, 0.5)),
            Parameter("ln", "lognormal", (0.0, 0.25)),
            Parameter("tn", "truncnormal", (0.0, 1.0, -1.5, 2.0)),
            Parameter("c", "uniform", (0.0, 1.0), role="fixed", default=0.42),
        ]
    )
    assert space.dim == 4
    assert space.names == ["u", "n", "ln", "tn"]

    x1 = space.sample(32, seed=123)
    x2 = space.sample(32, seed=123)
    np.testing.assert_allclose(x1, x2)
    assert x1.shape == (32, 4)
    assert np.all((x1[:, 0] >= 1.0) & (x1[:, 0] <= 3.0))
    assert np.all(x1[:, 2] > 0.0)
    assert np.all((x1[:, 3] >= -1.5) & (x1[:, 3] <= 2.0))

    u_coords = space.to_unit(x1)
    assert np.all((u_coords >= 0.0) & (u_coords <= 1.0))
    x_rec = space.from_unit(u_coords)
    np.testing.assert_allclose(x_rec, x1, rtol=1e-10, atol=1e-10)

    z_coords = space.to_reference(x1)
    assert np.all((z_coords[:, 0] >= -1.0) & (z_coords[:, 0] <= 1.0))
    assert np.all((z_coords[:, 3] >= -1.0) & (z_coords[:, 3] <= 1.0))
    x_rec_ref = space.from_reference(z_coords)
    np.testing.assert_allclose(x_rec_ref, x1, rtol=1e-10, atol=1e-10)

    # Check joint log_pdf matches scipy marginals
    expected_lp = (
        stats.uniform(1.0, 2.0).logpdf(x1[:, 0])
        + stats.norm(2.0, 0.5).logpdf(x1[:, 1])
        + stats.lognorm(s=0.25, scale=1.0).logpdf(x1[:, 2])
        + stats.truncnorm(-1.5, 2.0, loc=0.0, scale=1.0).logpdf(x1[:, 3])
    )
    np.testing.assert_allclose(space.log_pdf(x1), expected_lp, rtol=1e-12)

    d0 = space.to_dict(x1[0])
    assert d0["c"] == pytest.approx(0.42)
    np.testing.assert_allclose(space.from_dict(d0), x1[0])


def test_study_dataset_and_resumable_runner(tmp_path: Path) -> None:
    ckpt = tmp_path / "study_ckpt"
    samples = [
        {"x": 1.0, "y": 2.0},
        {"x": 2.0, "y": 3.0},
        {"x": -1.0, "y": 1.0},  # DIVERGED
        {"x": 0.5, "y": 1.0},  # NaN -> downgraded to FAILED
    ]

    runner = StudyRunner(_parallel_test_eval, checkpoint_path=ckpt, max_workers=2)
    ds = runner.run(samples)

    assert len(ds) == 4
    assert ds.statuses[0] == RunStatus.OK
    assert ds.statuses[1] == RunStatus.OK
    assert ds.statuses[2] == RunStatus.DIVERGED
    assert ds.statuses[3] == RunStatus.FAILED  # NaN never marked OK

    x_ok, y_ok = ds.get_valid_scalars("obj")
    assert x_ok.shape == (2, 2)
    np.testing.assert_allclose(y_ok, [5.0, 10.0])

    # Load from disk and verify roundtrip
    ds_loaded = StudyDataset.load(ckpt)
    assert len(ds_loaded) == 4
    assert ds_loaded.statuses == ds.statuses
    np.testing.assert_allclose(ds_loaded.X, ds.X)

    # Resume with same 4 samples + 2 new samples; completed hashes must be skipped
    new_samples = samples + [{"x": 3.0, "y": 1.0}, {"x": 4.0, "y": 0.5}]
    ds_resumed = runner.run(new_samples)
    assert len(ds_resumed) == 6
    x_ok2, y_ok2 = ds_resumed.get_valid_scalars("obj")
    assert x_ok2.shape == (4, 2)
    np.testing.assert_allclose(sorted(y_ok2), [5.0, 10.0, 11.0, 17.0])


def test_doe_designs_and_saltelli_morris() -> None:
    space = ParameterSpace(
        [
            Parameter("x1", "uniform", (0.0, 1.0)),
            Parameter("x2", "uniform", (-2.0, 2.0)),
            Parameter("x3", "normal", (0.0, 1.0)),
        ]
    )

    mc = sample_mc(space, 20, seed=7)
    lhs = sample_lhs(space, 20, seed=7)
    sob = sample_sobol(space, 16, seed=7)
    assert mc.shape == (20, 3)
    assert lhs.shape == (20, 3)
    assert sob.shape == (16, 3)
    np.testing.assert_allclose(lhs, sample_lhs(space, 20, seed=7))
    np.testing.assert_allclose(sob, sample_sobol(space, 16, seed=7))
    assert np.all((lhs[:, 0] >= 0.0) & (lhs[:, 0] <= 1.0))
    assert np.all((lhs[:, 1] >= -2.0) & (lhs[:, 1] <= 2.0))

    # Saltelli structure and Sobol indices on linear additive model: Y = 3*x1 + 1*x2 + 0*x3
    u_space = ParameterSpace(
        [
            Parameter("x1", "uniform", (0.0, 1.0)),
            Parameter("x2", "uniform", (0.0, 1.0)),
            Parameter("x3", "uniform", (0.0, 1.0)),
        ]
    )
    n_base = 256
    sal = sample_saltelli(u_space, n_base, seed=11)
    assert sal.shape == (n_base * 5, 3)
    y_sal = 3.0 * sal[:, 0] + 1.0 * sal[:, 1]
    idx = sobol_indices_saltelli(y_sal, n_base, 3)
    # Exact S1 = ST = [9/10, 1/10, 0]
    np.testing.assert_allclose(idx["S1"], [0.9, 0.1, 0.0], atol=0.05)
    np.testing.assert_allclose(idx["ST"], [0.9, 0.1, 0.0], atol=0.05)

    # Morris trajectory structure: each step changes exactly 1 coordinate
    mor = sample_morris(u_space, n_trajectories=5, num_levels=4, seed=5)
    assert mor.shape == (5 * 4, 3)
    for t in range(5):
        traj = mor[t * 4 : (t + 1) * 4]
        diffs = np.abs(np.diff(traj, axis=0)) > 1e-12
        assert np.all(np.sum(diffs, axis=1) == 1)


def test_weighted_pod_orthonormality_and_optimality() -> None:
    rng = np.random.default_rng(123)
    n_snap, n_dof = 30, 80
    # Construct snapshots with small amplitude on first 40 DOFs and large on last 40
    t = np.linspace(0.0, 2.0 * np.pi, n_snap)[:, None]
    x_grid = np.linspace(0.0, 1.0, n_dof)[None, :]
    snapshots = (
        np.sin(t) * np.cos(2.0 * np.pi * x_grid)
        + 0.4 * np.cos(2.0 * t) * np.sin(3.0 * np.pi * x_grid)
        + 0.02 * rng.standard_normal((n_snap, n_dof))
    )

    # Non-uniform SPD weight matrix emphasizing first 40 DOFs strongly
    w_diag = np.concatenate([np.full(40, 100.0), np.full(40, 0.01)])
    w_sparse = sparse.diags(w_diag, format="csr")

    wpod = WeightedPOD(n_components=2, weight_matrix=w_sparse).fit(snapshots)
    epod = WeightedPOD(n_components=2, weight_matrix=None).fit(snapshots)

    # Check W-orthonormality: Phi^T W Phi = I
    phi = wpod.modes
    gram_w = phi.T @ (w_sparse @ phi)
    np.testing.assert_allclose(gram_w, np.eye(2), atol=1e-11)

    # Check optimality in W-norm vs Euclidean PCA
    rec_w = wpod.inverse_transform(wpod.transform(snapshots))
    rec_e = epod.inverse_transform(epod.transform(snapshots))
    err_w = float(np.sum(wpod.w_norm_sq(snapshots - rec_w)))
    err_e_in_w = float(np.sum(wpod.w_norm_sq(snapshots - rec_e)))
    assert err_w < err_e_in_w


def test_gp_surrogate_interpolation_accuracy_and_calibration() -> None:
    # 2D Branin-like smooth function on [0, 1]^2
    def branin_unit(x: np.ndarray) -> np.ndarray:
        x1 = 15.0 * x[:, 0] - 5.0
        x2 = 15.0 * x[:, 1]
        a, b, c = 1.0, 5.1 / (4.0 * np.pi**2), 5.0 / np.pi
        r, s, t = 6.0, 10.0, 1.0 / (8.0 * np.pi)
        return a * (x2 - b * x1**2 + c * x1 - r) ** 2 + s * (1.0 - t) * np.cos(x1) + s

    space = ParameterSpace(
        [
            Parameter("x1", "uniform", (0.0, 1.0)),
            Parameter("x2", "uniform", (0.0, 1.0)),
        ]
    )
    x_train = sample_sobol(space, 32, seed=42)
    y_train = branin_unit(x_train)

    gp = GaussianProcessSurrogate(
        kernel="matern52",
        mean="constant",
        noise_variance=1e-8,
        n_restarts=3,
        seed=42,
    ).fit(x_train, y_train)

    # Exact interpolation on noise-free training points
    pred_tr, std_tr = gp.predict(x_train, return_std=True)
    assert np.max(np.abs(pred_tr - y_train)) < 1e-2
    assert np.all(std_tr >= 0.0)

    # Held-out Q2 > 0.95
    x_test = sample_mc(space, 100, seed=99)
    y_test = branin_unit(x_test)
    pred_te, std_te = gp.predict(x_test, return_std=True)
    assert q2_score(y_test, pred_te) > 0.95

    # Full covariance check
    _, cov_te = gp.predict(x_test[:10], return_cov=True)
    assert cov_te.shape == (10, 10)
    np.testing.assert_allclose(cov_te, cov_te.T, atol=1e-10)
    assert np.min(np.linalg.eigvalsh(cov_te)) >= -1e-10

    # Calibrated predictive interval coverage on noisy observations
    rng = np.random.default_rng(7)
    x_noisy = sample_sobol(space, 64, seed=7)
    y_noisy = np.sin(2.0 * np.pi * x_noisy[:, 0]) + np.cos(2.0 * np.pi * x_noisy[:, 1]) + 0.1 * rng.standard_normal(64)
    gp_noisy = GaussianProcessSurrogate(
        kernel="matern52",
        optimize_noise=True,
        n_restarts=2,
        seed=7,
    ).fit(x_noisy, y_noisy)
    x_val = sample_mc(space, 200, seed=17)
    y_val = np.sin(2.0 * np.pi * x_val[:, 0]) + np.cos(2.0 * np.pi * x_val[:, 1]) + 0.1 * rng.standard_normal(200)
    m_val, s_val = gp_noisy.predict(x_val, return_std=True)
    # Add estimated observation noise std for predictive interval of noisy y_val
    total_std = np.sqrt(s_val**2 + gp_noisy.noise_variance_ * (gp_noisy._y_std**2))
    cov = predictive_coverage(y_val, m_val, total_std, levels=(0.90, 0.95))
    assert 0.80 <= cov[0.90] <= 0.99
    assert 0.85 <= cov[0.95] <= 1.00


def test_pce_exact_recovery_and_sobol_indices() -> None:
    # 1. Exact recovery of degree-3 polynomial on uniform space (Legendre)
    space_u = ParameterSpace(
        [
            Parameter("x1", "uniform", (-1.0, 1.0)),
            Parameter("x2", "uniform", (0.0, 2.0)),
        ]
    )

    def poly_u(x: np.ndarray) -> np.ndarray:
        z1 = x[:, 0]
        z2 = x[:, 1] - 1.0
        return 2.0 + 3.0 * z1 - 1.5 * z2 + 4.0 * z1 * z2 + 0.5 * (3.0 * z1**2 - 1.0) - 2.0 * z2**3

    x_tr = sample_sobol(space_u, 32, seed=1)
    y_tr = poly_u(x_tr)
    pce = PCESurrogate(degree=3, space=space_u, method="ols").fit(x_tr, y_tr)

    x_te = sample_mc(space_u, 50, seed=2)
    y_te = poly_u(x_te)
    y_pred = pce.predict(x_te)
    assert np.max(np.abs(y_pred - y_te)) < 1e-12

    # 2. Exact analytical mean, variance, and Sobol indices on known Legendre polynomial
    # f(z1, z2) = 1 + sqrt(3)*z1 + 2*sqrt(3)*z2 + 3*z1*z2
    # In orthonormal Legendre basis: c0 = 1, c_{1,0} = 1, c_{0,1} = 2, c_{1,1} = 1 (since psi_1(z) = sqrt(3)*z)
    # Var = 1^2 + 2^2 + 1^2 = 6; S1 = [1/6, 4/6], ST = [2/6, 5/6]
    space_std = ParameterSpace(
        [
            Parameter("z1", "uniform", (-1.0, 1.0)),
            Parameter("z2", "uniform", (-1.0, 1.0)),
        ]
    )
    x_s = sample_sobol(space_std, 32, seed=3)
    y_s = 1.0 + np.sqrt(3.0) * x_s[:, 0] + 2.0 * np.sqrt(3.0) * x_s[:, 1] + 3.0 * x_s[:, 0] * x_s[:, 1]
    pce_s = PCESurrogate(degree=2, space=space_std, method="ols").fit(x_s, y_s)
    assert pce_s.mean_ == pytest.approx(1.0, abs=1e-12)
    assert pce_s.variance_ == pytest.approx(6.0, abs=1e-11)
    np.testing.assert_allclose(pce_s.sobol_first_order(), [1.0 / 6.0, 4.0 / 6.0], atol=1e-11)
    np.testing.assert_allclose(pce_s.sobol_total(), [2.0 / 6.0, 5.0 / 6.0], atol=1e-11)

    # 3. Hermite PCE on normal space + sparse OMP
    space_n = ParameterSpace(
        [
            Parameter("n1", "normal", (0.0, 1.0)),
            Parameter("n2", "normal", (1.0, 2.0)),
        ]
    )
    x_n = sample_sobol(space_n, 64, seed=10)
    z2 = (x_n[:, 1] - 1.0) / 2.0
    y_n = 5.0 + 2.0 * x_n[:, 0] + 3.0 * (z2**2 - 1.0)
    pce_n = PCESurrogate(degree=3, space=space_n, method="omp").fit(x_n, y_n)
    x_n_te = sample_mc(space_n, 40, seed=11)
    z2_te = (x_n_te[:, 1] - 1.0) / 2.0
    y_n_te = 5.0 + 2.0 * x_n_te[:, 0] + 3.0 * (z2_te**2 - 1.0)
    assert np.max(np.abs(pce_n.predict(x_n_te) - y_n_te)) < 1e-11


def test_field_surrogate_and_cv_metrics() -> None:
    space = ParameterSpace(
        [
            Parameter("mu1", "uniform", (0.5, 2.0)),
            Parameter("mu2", "uniform", (-1.0, 1.0)),
        ]
    )
    gx, gy = np.meshgrid(np.linspace(0.0, 1.0, 8), np.linspace(0.0, 1.0, 8))
    pts_x = gx.ravel()[None, :]
    pts_y = gy.ravel()[None, :]

    def eval_field(x: np.ndarray) -> np.ndarray:
        m1 = x[:, 0:1]
        m2 = x[:, 1:2]
        return (
            np.sin(np.pi * m1 * pts_x) * np.cos(np.pi * pts_y)
            + m2 * (pts_x**2 + pts_y)
        )

    # Non-uniform weight matrix
    w_diag = np.linspace(0.5, 2.5, 64)
    w_mat = sparse.diags(w_diag, format="csr")

    x_tr = sample_sobol(space, 32, seed=21)
    f_tr = eval_field(x_tr)

    fs = FieldSurrogate(
        surrogate_type="gp",
        surrogate_kwargs={"kernel": "matern52", "n_restarts": 2, "seed": 21},
        energy_threshold=0.9999,
        weight_matrix=w_mat,
    ).fit(x_tr, f_tr)

    x_te = sample_mc(space, 30, seed=22)
    f_te = eval_field(x_te)
    f_mean, f_std = fs.predict(x_te, return_std=True)

    assert f_mean.shape == f_te.shape
    assert f_std.shape == f_te.shape
    assert q2_score(f_te, f_mean) > 0.95
    cov = predictive_coverage(f_te, f_mean, f_std, levels=(0.90, 0.95))
    assert cov[0.90] >= 0.75
    assert cov[0.95] >= 0.80

    # Test cross_validate_surrogate skipping non-OK rows
    y_scalar = np.mean(f_tr, axis=1)
    x_aug = np.vstack([x_tr, np.array([[1.0, 0.0], [1.2, 0.2]])])
    y_aug = np.concatenate([y_scalar, np.array([np.nan, 999.0])])
    statuses = [RunStatus.OK] * len(x_tr) + [RunStatus.FAILED, RunStatus.DIVERGED]

    cv = cross_validate_surrogate(
        lambda: GaussianProcessSurrogate(kernel="matern52", n_restarts=1, seed=0),
        x_aug,
        y_aug,
        n_splits=4,
        statuses=statuses,
    )
    assert cv.n_total == len(x_tr) + 2
    assert cv.n_valid == len(x_tr)
    assert cv.n_skipped == 2
    assert cv.q2 > 0.95
