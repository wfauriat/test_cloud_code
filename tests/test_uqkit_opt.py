"""Tests for uqkit.optimization (risk measures, SAA robust optimization, Bayesian optimization)."""

from __future__ import annotations

import numpy as np
import pytest
from scipy import stats
from scipy.stats import qmc

from uqkit.doe import sample_lhs
from uqkit.optimization import (
    bayesian_optimize,
    empirical_cvar,
    empirical_var,
    mean_std_risk,
    robust_bayesian_optimize,
    robust_saa_optimize,
)
from uqkit.space import Parameter, ParameterSpace
from uqkit.surrogates.gp import GaussianProcessSurrogate


def test_risk_measures_match_analytic_normal() -> None:
    mu = 2.5
    sigma = 1.75
    alpha = 0.95
    kappa = 2.0

    # QMC normal samples give tight, deterministic convergence to analytic Gaussian VaR/CVaR
    sobol = qmc.Sobol(d=1, scramble=True, seed=123)
    u = np.clip(sobol.random(n=4096)[:, 0], 1e-6, 1.0 - 1e-6)
    samples = mu + sigma * stats.norm.ppf(u)

    z_alpha = stats.norm.ppf(alpha)
    exact_var = mu + sigma * z_alpha
    exact_cvar = mu + sigma * stats.norm.pdf(z_alpha) / (1.0 - alpha)
    exact_mean_std = mu + kappa * sigma

    assert np.isclose(mean_std_risk(samples, kappa=kappa), exact_mean_std, rtol=1e-2)
    assert np.isclose(empirical_var(samples, alpha=alpha), exact_var, rtol=1e-2)
    assert np.isclose(empirical_cvar(samples, alpha=alpha), exact_cvar, rtol=1e-2)


def test_discrete_weighted_cvar_and_nan_policy() -> None:
    # Discrete distribution: values [1, 2, 10] with weights [0.5, 0.4, 0.1]
    # At alpha=0.85, tail mass 0.15 splits as 0.05 on value 2 and 0.10 on value 10.
    vals = np.array([1.0, 2.0, np.nan, 10.0])
    weights = np.array([0.5, 0.4, 0.9, 0.1])

    with pytest.raises(ValueError, match="NaN"):
        empirical_cvar(vals, alpha=0.85, weights=weights, nan_policy="raise")

    cvar_val = empirical_cvar(vals, alpha=0.85, weights=weights, nan_policy="omit")
    expected = (0.05 * 2.0 + 0.10 * 10.0) / 0.15
    assert np.isclose(cvar_val, expected, atol=1e-12)

    assert np.isclose(mean_std_risk([1.0, np.nan, 3.0], kappa=1.0, nan_policy="omit"), 2.0 + np.sqrt(2.0))
    assert np.isclose(empirical_var([1.0, 2.0, np.nan, 3.0], alpha=0.5, nan_policy="omit"), 2.0)


def _robust_benchmark(x_mat: np.ndarray) -> np.ndarray:
    """Analytical robust-design benchmark: f(x, u) = (x - 1)^2 + 0.5 * (x + 1)^2 * u^2.

    For u ~ N(0, 1):
      - E[f(x, u)] = (x - 1)^2 + 0.5 * (x + 1)^2 -> minimized at x* = 1/3 (~0.333)
      - Std[f(x, u)] = (sqrt(2)/2) * (x + 1)^2 -> minimized at x = -1.0
    Risk-averse optima (CVaR / mean+2*std) shift strongly toward x < 0.
    """
    x = x_mat[:, 0]
    u = x_mat[:, 1]
    return (x - 1.0) ** 2 + 0.5 * ((x + 1.0) ** 2) * (u**2)


def test_robust_saa_risk_averse_differs_from_mean() -> None:
    space = ParameterSpace(
        [
            Parameter("x", "uniform", (-2.0, 2.0), role="design"),
            Parameter("u", "normal", (0.0, 1.0), role="uncertain"),
        ]
    )

    res_mean = robust_saa_optimize(
        _robust_benchmark,
        space,
        risk="mean",
        n_scenarios=256,
        n_restarts=4,
        seed=7,
    )
    res_cvar = robust_saa_optimize(
        _robust_benchmark,
        space,
        risk="cvar",
        alpha=0.95,
        n_scenarios=256,
        n_restarts=4,
        seed=7,
    )
    res_ms = robust_saa_optimize(
        _robust_benchmark,
        space,
        risk="mean_std",
        kappa=2.0,
        n_scenarios=256,
        n_restarts=4,
        method="Powell",
        seed=7,
    )

    assert np.isclose(res_mean.x_opt[0], 1.0 / 3.0, atol=0.05)
    assert res_cvar.x_opt[0] < res_mean.x_opt[0] - 0.35
    assert res_ms.x_opt[0] < res_mean.x_opt[0] - 0.35
    assert res_cvar.cvar_opt < res_mean.cvar_opt
    assert res_cvar.n_evals > 0
    assert len(res_cvar.history) == res_cvar.n_evals


def test_robust_saa_with_gp_surrogate_and_nans() -> None:
    space = ParameterSpace(
        [
            Parameter("x", "uniform", (-2.0, 2.0), role="design"),
            Parameter("u", "truncnormal", (0.0, 1.0, -3.0, 3.0), role="uncertain"),
        ]
    )
    x_train = sample_lhs(space, n=36, seed=11)
    y_train = _robust_benchmark(x_train)
    gp = GaussianProcessSurrogate(kernel="matern52", n_restarts=2, seed=11).fit(x_train, y_train)

    res_gp = robust_saa_optimize(
        gp,
        space,
        risk="cvar",
        alpha=0.90,
        n_scenarios=128,
        n_restarts=3,
        seed=11,
    )
    assert -1.2 <= res_gp.x_opt[0] <= 0.1

    # Verify nan_policy="omit" handles occasional failed scenarios gracefully
    def _flaky_obj(x_mat: np.ndarray) -> np.ndarray:
        y = _robust_benchmark(x_mat)
        y[0] = np.nan
        return y

    res_nan = robust_saa_optimize(
        _flaky_obj,
        space,
        risk="cvar",
        alpha=0.90,
        n_scenarios=64,
        n_restarts=2,
        nan_policy="omit",
        seed=11,
    )
    assert np.isfinite(res_nan.risk_opt)


def _forrester_1d(x: np.ndarray) -> float:
    val = float(np.asarray(x, dtype=np.float64).ravel()[0])
    return float(((6.0 * val - 2.0) ** 2) * np.sin(12.0 * val - 4.0))


def _branin_2d(x: np.ndarray) -> float:
    arr = np.asarray(x, dtype=np.float64).ravel()
    x1, x2 = float(arr[0]), float(arr[1])
    a = 1.0
    b = 5.1 / (4.0 * np.pi**2)
    c = 5.0 / np.pi
    r = 6.0
    s = 10.0
    t = 1.0 / (8.0 * np.pi)
    return float(a * (x2 - b * x1**2 + c * x1 - r) ** 2 + s * (1.0 - t) * np.cos(x1) + s)


@pytest.mark.parametrize("acq", ["ei", "lcb", "pi"])
def test_bayesian_optimize_forrester_1d(acq: str) -> None:
    res = bayesian_optimize(
        _forrester_1d,
        bounds=[(0.0, 1.0)],
        n_init=6,
        n_iter=12,
        acq=acq,  # type: ignore[arg-type]
        n_restarts=4,
        n_candidates=128,
        gp_kwargs={"n_restarts": 2, "seed": 42},
        seed=42,
    )
    assert res.n_evals == 18
    assert res.y_best < -5.90
    assert abs(res.x_best[0] - 0.757249) < 0.05


def test_bayesian_optimize_branin_2d() -> None:
    res = bayesian_optimize(
        _branin_2d,
        bounds=[(-5.0, 10.0), (0.0, 15.0)],
        n_init=8,
        n_iter=16,
        acq="ei",
        n_restarts=5,
        n_candidates=192,
        gp_kwargs={"n_restarts": 2, "seed": 42},
        seed=42,
    )
    assert res.n_evals <= 25
    # Global minimum of Branin is ~0.397887
    assert res.y_best < 0.55


def test_robust_bayesian_optimize() -> None:
    space = ParameterSpace(
        [
            Parameter("x", "uniform", (-2.0, 2.0), role="design"),
            Parameter("u", "normal", (0.0, 1.0), role="uncertain"),
        ]
    )
    res = robust_bayesian_optimize(
        _robust_benchmark,
        space,
        risk="cvar",
        alpha=0.95,
        n_scenarios=128,
        n_init=5,
        n_iter=10,
        acq="lcb",
        seed=42,
    )
    assert res.n_evals == 15
    assert res.x_best[0] < 0.0
