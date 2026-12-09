"""Robust optimization under uncertainty and Bayesian optimization for uqkit."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from typing import Any, Literal

import numpy as np
from scipy import optimize, stats
from scipy.stats import qmc

from uqkit.doe import sample_lhs
from uqkit.space import Parameter, ParameterSpace
from uqkit.surrogates.gp import GaussianProcessSurrogate

NanPolicy = Literal["raise", "omit"]
RiskMeasure = Literal["mean", "mean_std", "var", "cvar"]
AcquisitionName = Literal["ei", "lcb", "ucb", "pi"]
SAAOptMethod = Literal["L-BFGS-B", "Powell"]


@dataclass
class RobustOptResult:
    """Result of Sample-Average Approximation (SAA) robust optimization."""

    x_opt: np.ndarray
    risk_opt: float
    mean_opt: float
    std_opt: float
    var_opt: float
    cvar_opt: float
    n_evals: int
    history: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class BayesOptResult:
    """Result of sequential Bayesian optimization."""

    x_best: np.ndarray
    y_best: float
    X_hist: np.ndarray
    y_hist: np.ndarray
    gp: GaussianProcessSurrogate
    n_evals: int = 0


def _filter_samples(
    samples: np.ndarray | Sequence[float],
    nan_policy: NanPolicy = "omit",
    weights: np.ndarray | Sequence[float] | None = None,
) -> tuple[np.ndarray, np.ndarray | None]:
    """Validate and filter 1D sample array (and optional weights) for non-finite values."""
    if nan_policy not in ("raise", "omit"):
        raise ValueError(f"Unsupported nan_policy: {nan_policy!r}")

    arr = np.asarray(samples, dtype=np.float64).ravel()
    if arr.size == 0:
        raise ValueError("samples must not be empty.")

    w_arr: np.ndarray | None = None
    if weights is not None:
        w_arr = np.asarray(weights, dtype=np.float64).ravel()
        if w_arr.shape != arr.shape:
            raise ValueError(f"weights shape {w_arr.shape} must match samples shape {arr.shape}.")
        if np.any(~np.isfinite(w_arr)) or np.any(w_arr < 0.0):
            raise ValueError("weights must be finite and non-negative.")

    finite_mask = np.isfinite(arr)
    if not np.all(finite_mask):
        if nan_policy == "raise":
            raise ValueError("samples contain NaN or infinite values.")
        arr = arr[finite_mask]
        if w_arr is not None:
            w_arr = w_arr[finite_mask]

    if arr.size == 0:
        raise ValueError("No finite samples remaining after filtering.")

    if w_arr is not None:
        total_w = float(np.sum(w_arr))
        if total_w <= 0.0:
            raise ValueError("Sum of remaining weights must be positive.")
        w_arr = w_arr / total_w

    return arr, w_arr


def mean_std_risk(
    samples: np.ndarray | Sequence[float],
    kappa: float = 1.0,
    *,
    nan_policy: NanPolicy = "omit",
    ddof: int = 1,
) -> float:
    """Compute mean + kappa * std risk measure."""
    if not np.isfinite(kappa):
        raise ValueError("kappa must be finite.")
    arr, _ = _filter_samples(samples, nan_policy=nan_policy)
    mu = float(np.mean(arr))
    effective_ddof = ddof if arr.size > ddof else 0
    sigma = float(np.std(arr, ddof=effective_ddof))
    return mu + float(kappa) * sigma


def empirical_var(
    samples: np.ndarray | Sequence[float],
    alpha: float = 0.95,
    *,
    nan_policy: NanPolicy = "omit",
) -> float:
    """Compute empirical Value-at-Risk (upper alpha-quantile) for minimization."""
    if not (0.0 < alpha < 1.0):
        raise ValueError(f"alpha must lie in (0, 1), got {alpha}.")
    arr, _ = _filter_samples(samples, nan_policy=nan_policy)
    return float(np.quantile(arr, alpha))


def empirical_cvar(
    samples: np.ndarray | Sequence[float],
    alpha: float = 0.95,
    *,
    weights: np.ndarray | Sequence[float] | None = None,
    nan_policy: NanPolicy = "omit",
) -> float:
    """Compute exact discrete/empirical Conditional Value-at-Risk (Expected Shortfall).

    Uses the exact tail-integral representation (equivalent to Rockafellar-Uryasev)
    over sorted samples and normalized weights, handling both continuous-sample
    approximations and discrete/weighted distributions accurately.
    """
    if not (0.0 < alpha < 1.0):
        raise ValueError(f"alpha must lie in (0, 1), got {alpha}.")
    arr, w_arr = _filter_samples(samples, nan_policy=nan_policy, weights=weights)
    n = arr.size
    if w_arr is None:
        w_arr = np.full(n, 1.0 / n, dtype=np.float64)

    order = np.argsort(arr, kind="mergesort")
    y_sorted = arr[order]
    w_sorted = w_arr[order]

    cum_w = np.cumsum(w_sorted)
    cum_w[-1] = 1.0
    prev_w = np.empty_like(cum_w)
    prev_w[0] = 0.0
    prev_w[1:] = cum_w[:-1]

    # Overlap of each weight interval [prev_w_i, cum_w_i] with [alpha, 1.0]
    tail_weights = np.maximum(0.0, cum_w - np.maximum(prev_w, alpha))
    return float(np.sum(tail_weights * y_sorted) / (1.0 - alpha))


def compute_risk(
    samples: np.ndarray | Sequence[float],
    risk: RiskMeasure = "cvar",
    *,
    kappa: float = 1.0,
    alpha: float = 0.95,
    nan_policy: NanPolicy = "omit",
) -> float:
    """Dispatch risk measure evaluation on 1D samples."""
    if risk == "mean":
        arr, _ = _filter_samples(samples, nan_policy=nan_policy)
        return float(np.mean(arr))
    if risk == "mean_std":
        return mean_std_risk(samples, kappa=kappa, nan_policy=nan_policy)
    if risk == "var":
        return empirical_var(samples, alpha=alpha, nan_policy=nan_policy)
    if risk == "cvar":
        return empirical_cvar(samples, alpha=alpha, nan_policy=nan_policy)
    raise ValueError(f"Unsupported risk measure: {risk!r}")


def _evaluate_batch(
    objective: Callable[[np.ndarray], np.ndarray | float] | Any,
    x_batch: np.ndarray,
) -> np.ndarray:
    """Evaluate a vectorized callable or surrogate model on ``(n, d)`` inputs."""
    n = x_batch.shape[0]
    if hasattr(objective, "predict"):
        try:
            out = objective.predict(x_batch, return_std=False)
        except TypeError:
            out = objective.predict(x_batch)
        if isinstance(out, tuple):
            out = out[0]
        arr = np.asarray(out, dtype=np.float64).reshape(-1)
        if arr.shape != (n,):
            raise ValueError(f"Surrogate predict returned shape {arr.shape}, expected ({n},).")
        return arr

    out = objective(x_batch)
    arr = np.asarray(out, dtype=np.float64)
    if arr.ndim == 0 and n == 1:
        return np.array([float(arr)], dtype=np.float64)
    arr = arr.reshape(-1)
    if arr.shape == (n,):
        return arr
    raise ValueError(f"Objective returned shape {arr.shape}, expected ({n},).")


def _sample_sobol_box(
    bounds: Sequence[tuple[float, float]],
    n: int,
    seed: int | None = None,
) -> np.ndarray:
    """Draw ``n`` Sobol QMC points scaled to box ``bounds``."""
    d = len(bounds)
    lows = np.array([b[0] for b in bounds], dtype=np.float64)
    highs = np.array([b[1] for b in bounds], dtype=np.float64)
    sampler = qmc.Sobol(d=d, scramble=True, seed=seed)
    m = int(np.ceil(np.log2(max(n, 1))))
    u = sampler.random_base2(m=m)[:n]
    return lows[None, :] + u * (highs - lows)[None, :]


def _sample_uncertain_qmc(
    uncertain_params: Sequence[Parameter],
    n_scenarios: int,
    seed: int | None = None,
) -> np.ndarray:
    """Draw Common Random Numbers (CRN) Sobol scenarios for uncertain parameters."""
    d_u = len(uncertain_params)
    if d_u == 0:
        return np.empty((n_scenarios, 0), dtype=np.float64)
    sampler = qmc.Sobol(d=d_u, scramble=True, seed=seed)
    u = sampler.random(n=n_scenarios)
    out = np.empty((n_scenarios, d_u), dtype=np.float64)
    for j, param in enumerate(uncertain_params):
        out[:, j] = param.from_unit(u[:, j])
    return out


def robust_saa_optimize(
    objective: Callable[[np.ndarray], np.ndarray | float] | Any,
    space: ParameterSpace | None = None,
    *,
    design_bounds: Sequence[tuple[float, float]] | None = None,
    uncertain_samples: np.ndarray | None = None,
    risk: RiskMeasure = "cvar",
    kappa: float = 1.0,
    alpha: float = 0.95,
    n_scenarios: int = 128,
    n_restarts: int = 8,
    method: SAAOptMethod = "L-BFGS-B",
    nan_policy: NanPolicy = "omit",
    seed: int | None = 42,
) -> RobustOptResult:
    """Minimize a risk measure over design variables via Sample-Average Approximation (SAA).

    Uses Common Random Numbers (CRN) across all design evaluations so the
    empirical risk objective is deterministic and smooth/consistent across
    optimizer steps. Supports both direct vectorized callables and surrogate
    models exposing ``.predict(X)``.
    """
    if n_scenarios <= 0:
        raise ValueError("n_scenarios must be positive.")
    if n_restarts <= 0:
        raise ValueError("n_restarts must be positive.")
    if method not in ("L-BFGS-B", "Powell"):
        raise ValueError(f"Unsupported optimization method: {method!r}")

    design_indices: list[int] = []
    uncertain_indices: list[int] = []
    other_defaults: list[tuple[int, float]] = []
    total_dim: int

    if space is not None:
        active = space.active_parameters
        total_dim = space.dim
        design_params: list[Parameter] = []
        uncertain_params: list[Parameter] = []
        for idx, p in enumerate(active):
            if p.role == "design":
                design_indices.append(idx)
                design_params.append(p)
            elif p.role == "uncertain":
                uncertain_indices.append(idx)
                uncertain_params.append(p)
            else:
                assert p.default is not None
                other_defaults.append((idx, float(p.default)))

        if not design_params:
            raise ValueError("ParameterSpace must contain at least one 'design' parameter.")

        if design_bounds is None:
            resolved_bounds: list[tuple[float, float]] = []
            for p in design_params:
                lo, hi = p.bounds
                if not np.isfinite(lo) or not np.isfinite(hi):
                    raise ValueError(
                        f"Design parameter {p.name!r} has unbounded support {p.bounds}; "
                        "provide finite bounds (e.g. uniform/truncnormal) or explicit design_bounds."
                    )
                resolved_bounds.append((float(lo), float(hi)))
        else:
            if len(design_bounds) != len(design_params):
                raise ValueError(
                    f"design_bounds length {len(design_bounds)} does not match "
                    f"number of design parameters {len(design_params)}."
                )
            resolved_bounds = [(float(lo), float(hi)) for lo, hi in design_bounds]

        if uncertain_samples is not None:
            u_scen = np.asarray(uncertain_samples, dtype=np.float64)
            if u_scen.ndim != 2 or u_scen.shape[1] != len(uncertain_params):
                raise ValueError(
                    f"uncertain_samples must have shape (n, {len(uncertain_params)}), "
                    f"got {u_scen.shape}."
                )
        else:
            u_scen = _sample_uncertain_qmc(uncertain_params, n_scenarios=n_scenarios, seed=seed)
    else:
        if design_bounds is None or len(design_bounds) == 0:
            raise ValueError("Either space or non-empty design_bounds must be provided.")
        resolved_bounds = [(float(lo), float(hi)) for lo, hi in design_bounds]
        d_design = len(resolved_bounds)
        design_indices = list(range(d_design))
        if uncertain_samples is not None:
            u_scen = np.asarray(uncertain_samples, dtype=np.float64)
            if u_scen.ndim != 2:
                raise ValueError(f"uncertain_samples must be 2D, got shape {u_scen.shape}.")
            d_u = u_scen.shape[1]
        else:
            d_u = 0
            u_scen = np.empty((1, 0), dtype=np.float64)
        uncertain_indices = list(range(d_design, d_design + d_u))
        total_dim = d_design + d_u

    for lo, hi in resolved_bounds:
        if not np.isfinite(lo) or not np.isfinite(hi) or lo >= hi:
            raise ValueError(f"Invalid design bounds: ({lo}, {hi}).")

    n_scen = u_scen.shape[0]
    d_design = len(resolved_bounds)
    lows = np.array([b[0] for b in resolved_bounds], dtype=np.float64)
    highs = np.array([b[1] for b in resolved_bounds], dtype=np.float64)

    # Pre-allocate reusable CRN evaluation matrix
    x_template = np.empty((n_scen, total_dim), dtype=np.float64)
    if uncertain_indices:
        x_template[:, uncertain_indices] = u_scen
    for idx, default_val in other_defaults:
        x_template[:, idx] = default_val

    history: list[dict[str, Any]] = []
    n_evals = 0

    def _eval_design(x_d: np.ndarray) -> tuple[float, np.ndarray]:
        nonlocal n_evals
        x_clipped = np.clip(np.asarray(x_d, dtype=np.float64), lows, highs)
        x_eval = x_template.copy()
        x_eval[:, design_indices] = x_clipped[None, :]
        y_scen = _evaluate_batch(objective, x_eval)
        n_evals += 1

        try:
            risk_val = compute_risk(
                y_scen,
                risk=risk,
                kappa=kappa,
                alpha=alpha,
                nan_policy=nan_policy,
            )
        except ValueError:
            if nan_policy == "raise":
                raise
            risk_val = 1e12

        history.append({"x": x_clipped.copy(), "risk": float(risk_val)})
        return float(risk_val), y_scen

    def _obj_fn(x_d: np.ndarray) -> float:
        val, _ = _eval_design(x_d)
        return val

    # Multi-start initial guesses: center + Sobol points in design box
    starts: list[np.ndarray] = [0.5 * (lows + highs)]
    if n_restarts > 1:
        sobol_starts = _sample_sobol_box(resolved_bounds, n=n_restarts - 1, seed=seed)
        starts.extend(sobol_starts[i] for i in range(n_restarts - 1))

    best_x = starts[0].copy()
    best_fun = float("inf")

    for x0 in starts:
        res = optimize.minimize(
            _obj_fn,
            x0,
            method=method,
            bounds=resolved_bounds,
        )
        if float(res.fun) < best_fun:
            best_fun = float(res.fun)
            best_x = np.clip(np.asarray(res.x, dtype=np.float64), lows, highs)

    # Final evaluation at best_x to compute full summary statistics
    final_risk, y_final = _eval_design(best_x)
    valid_y, _ = _filter_samples(y_final, nan_policy="omit")
    mean_opt = float(np.mean(valid_y))
    std_opt = float(np.std(valid_y, ddof=1 if valid_y.size > 1 else 0))
    var_opt = empirical_var(valid_y, alpha=alpha, nan_policy="omit")
    cvar_opt = empirical_cvar(valid_y, alpha=alpha, nan_policy="omit")

    return RobustOptResult(
        x_opt=best_x,
        risk_opt=final_risk,
        mean_opt=mean_opt,
        std_opt=std_opt,
        var_opt=var_opt,
        cvar_opt=cvar_opt,
        n_evals=n_evals,
        history=history,
    )


def expected_improvement(
    mu: np.ndarray,
    std: np.ndarray,
    y_best: float,
    xi: float = 0.01,
    maximize: bool = False,
) -> np.ndarray:
    """Compute Expected Improvement (EI) acquisition values."""
    mu_arr = np.asarray(mu, dtype=np.float64)
    std_arr = np.asarray(std, dtype=np.float64)
    improvement = (mu_arr - y_best - xi) if maximize else (y_best - mu_arr - xi)
    ei = np.zeros_like(mu_arr, dtype=np.float64)
    mask = std_arr > 1e-12
    z = np.zeros_like(mu_arr, dtype=np.float64)
    z[mask] = improvement[mask] / std_arr[mask]
    ei[mask] = improvement[mask] * stats.norm.cdf(z[mask]) + std_arr[mask] * stats.norm.pdf(z[mask])
    return np.maximum(ei, 0.0)


def probability_of_improvement(
    mu: np.ndarray,
    std: np.ndarray,
    y_best: float,
    xi: float = 0.01,
    maximize: bool = False,
) -> np.ndarray:
    """Compute Probability of Improvement (PI) acquisition values."""
    mu_arr = np.asarray(mu, dtype=np.float64)
    std_arr = np.asarray(std, dtype=np.float64)
    improvement = (mu_arr - y_best - xi) if maximize else (y_best - mu_arr - xi)
    pi = np.zeros_like(mu_arr, dtype=np.float64)
    mask = std_arr > 1e-12
    pi[mask] = stats.norm.cdf(improvement[mask] / std_arr[mask])
    if np.any(~mask):
        pi[~mask] = np.where(improvement[~mask] > 0.0, 1.0, 0.0)
    return pi


def confidence_bound(
    mu: np.ndarray,
    std: np.ndarray,
    kappa: float = 2.0,
    maximize: bool = False,
) -> np.ndarray:
    """Compute Confidence Bound utility to MAXIMIZE: ``mu + kappa*std`` (UCB) or ``-(mu - kappa*std)`` (LCB)."""
    mu_arr = np.asarray(mu, dtype=np.float64)
    std_arr = np.asarray(std, dtype=np.float64)
    if maximize:
        return mu_arr + kappa * std_arr
    return -(mu_arr - kappa * std_arr)


def _resolve_box_bounds(
    bounds: Sequence[tuple[float, float]] | ParameterSpace,
) -> tuple[list[tuple[float, float]], ParameterSpace]:
    """Resolve bounds and a uniform ParameterSpace for DoE / BO."""
    if isinstance(bounds, ParameterSpace):
        design_params = [p for p in bounds.active_parameters if p.role == "design"]
        params = design_params if design_params else bounds.active_parameters
        resolved: list[tuple[float, float]] = []
        uniform_params: list[Parameter] = []
        for p in params:
            lo, hi = p.bounds
            if not np.isfinite(lo) or not np.isfinite(hi) or lo >= hi:
                raise ValueError(f"Parameter {p.name!r} must have finite bounds, got {p.bounds}.")
            resolved.append((float(lo), float(hi)))
            uniform_params.append(Parameter(p.name, "uniform", (float(lo), float(hi)), role="design"))
        return resolved, ParameterSpace(uniform_params)

    resolved = [(float(lo), float(hi)) for lo, hi in bounds]
    if not resolved:
        raise ValueError("bounds must not be empty.")
    uniform_params = []
    for i, (lo, hi) in enumerate(resolved):
        if not np.isfinite(lo) or not np.isfinite(hi) or lo >= hi:
            raise ValueError(f"Invalid bounds at dim {i}: ({lo}, {hi}).")
        uniform_params.append(Parameter(f"x{i}", "uniform", (lo, hi), role="design"))
    return resolved, ParameterSpace(uniform_params)


def _evaluate_scalar_point(
    objective: Callable[[np.ndarray], np.ndarray | float],
    x: np.ndarray,
) -> float:
    """Evaluate objective at a single 1D point ``x`` of shape ``(d,)`` -> float."""
    try:
        out = objective(x[None, :])
        arr = np.asarray(out, dtype=np.float64).ravel()
        if arr.size == 1:
            return float(arr[0])
    except Exception:
        pass
    out_1d = objective(x)
    return float(np.asarray(out_1d, dtype=np.float64).ravel()[0])


def bayesian_optimize(
    objective: Callable[[np.ndarray], np.ndarray | float],
    bounds: Sequence[tuple[float, float]] | ParameterSpace,
    *,
    n_init: int | None = None,
    n_iter: int = 15,
    acq: AcquisitionName = "ei",
    xi: float = 0.01,
    kappa: float = 2.0,
    maximize: bool = False,
    n_restarts: int = 8,
    n_candidates: int = 256,
    gp_kwargs: dict[str, Any] | None = None,
    nan_policy: NanPolicy = "omit",
    seed: int | None = 42,
) -> BayesOptResult:
    """Sequential Bayesian Optimization using owned ``GaussianProcessSurrogate``.

    Supports Expected Improvement (``"ei"``), Lower/Upper Confidence Bound
    (``"lcb"`` / ``"ucb"``), and Probability of Improvement (``"pi"``) with
    Sobol/LHS initial DoE and multi-start L-BFGS-B acquisition optimization.
    """
    if acq not in ("ei", "lcb", "ucb", "pi"):
        raise ValueError(f"Unsupported acquisition function: {acq!r}")
    if n_iter < 0:
        raise ValueError("n_iter must be non-negative.")

    box_bounds, unit_box_space = _resolve_box_bounds(bounds)
    d = len(box_bounds)
    lows = np.array([b[0] for b in box_bounds], dtype=np.float64)
    highs = np.array([b[1] for b in box_bounds], dtype=np.float64)

    init_n = max(4, 2 * d + 2) if n_init is None else int(n_init)
    if init_n < 2:
        raise ValueError("n_init must be at least 2 to fit a GP.")

    # Initial Space-Filling DoE (LHS)
    x_init = sample_lhs(unit_box_space, n=init_n, seed=seed)
    y_init = np.array([_evaluate_scalar_point(objective, x_init[i]) for i in range(init_n)], dtype=np.float64)

    x_hist = x_init.copy()
    y_hist = y_init.copy()

    if nan_policy == "raise" and np.any(~np.isfinite(y_hist)):
        raise ValueError("Initial evaluations produced non-finite objective values.")

    gp_cfg: dict[str, Any] = {
        "kernel": "matern52",
        "mean": "constant",
        "noise_variance": 1e-8,
        "n_restarts": 3,
        "seed": seed,
    }
    if gp_kwargs:
        gp_cfg.update(gp_kwargs)

    def _fit_gp(x_all: np.ndarray, y_all: np.ndarray) -> tuple[GaussianProcessSurrogate, float]:
        mask = np.isfinite(y_all)
        if np.sum(mask) < 2:
            raise ValueError("Fewer than 2 finite evaluations available to fit GP.")
        x_valid = x_all[mask]
        y_valid = y_all[mask]
        gp = GaussianProcessSurrogate(**gp_cfg)
        gp.fit(x_valid, y_valid)
        best_val = float(np.max(y_valid) if maximize else np.min(y_valid))
        return gp, best_val

    def _acq_utility(gp: GaussianProcessSurrogate, x_pts: np.ndarray, y_best_val: float) -> np.ndarray:
        mu, std = gp.predict(x_pts, return_std=True)
        if acq == "ei":
            return expected_improvement(mu, std, y_best_val, xi=xi, maximize=maximize)
        if acq == "pi":
            return probability_of_improvement(mu, std, y_best_val, xi=xi, maximize=maximize)
        if acq == "lcb":
            return confidence_bound(mu, std, kappa=kappa, maximize=False)
        # ucb
        return confidence_bound(mu, std, kappa=kappa, maximize=True if maximize else False)

    gp, y_best_curr = _fit_gp(x_hist, y_hist)

    for it in range(n_iter):
        iter_seed = None if seed is None else int(seed) + 1000 + it
        pool = _sample_sobol_box(box_bounds, n=max(n_candidates, n_restarts * 8), seed=iter_seed)
        pool_vals = _acq_utility(gp, pool, y_best_curr)

        top_idx = np.argsort(pool_vals)[::-1][:n_restarts]
        best_next_x = pool[top_idx[0]].copy()
        best_next_acq = float(pool_vals[top_idx[0]])

        def _neg_acq(
            x_1d: np.ndarray,
            gp_model: GaussianProcessSurrogate = gp,
            best_val: float = y_best_curr,
        ) -> float:
            x_c = np.clip(x_1d, lows, highs)
            val = _acq_utility(gp_model, x_c[None, :], best_val)
            return -float(val[0])

        for idx in top_idx:
            res = optimize.minimize(
                _neg_acq,
                pool[idx],
                method="L-BFGS-B",
                bounds=box_bounds,
            )
            cand_val = -float(res.fun)
            if cand_val > best_next_acq:
                best_next_acq = cand_val
                best_next_x = np.clip(np.asarray(res.x, dtype=np.float64), lows, highs)

        # Guard against exact duplicate evaluation when converged
        dists = np.linalg.norm((x_hist - best_next_x[None, :]) / (highs - lows)[None, :], axis=1)
        if np.min(dists) < 1e-9:
            rng = np.random.default_rng(iter_seed)
            best_next_x = lows + rng.uniform(0.0, 1.0, size=d) * (highs - lows)

        y_next = _evaluate_scalar_point(objective, best_next_x)
        if nan_policy == "raise" and not np.isfinite(y_next):
            raise ValueError("Objective evaluation produced non-finite value.")

        x_hist = np.vstack([x_hist, best_next_x[None, :]])
        y_hist = np.append(y_hist, y_next)
        gp, y_best_curr = _fit_gp(x_hist, y_hist)

    finite_mask = np.isfinite(y_hist)
    valid_indices = np.where(finite_mask)[0]
    best_rel = int(np.argmax(y_hist[valid_indices]) if maximize else np.argmin(y_hist[valid_indices]))
    best_idx = int(valid_indices[best_rel])

    return BayesOptResult(
        x_best=x_hist[best_idx].copy(),
        y_best=float(y_hist[best_idx]),
        X_hist=x_hist,
        y_hist=y_hist,
        gp=gp,
        n_evals=int(y_hist.size),
    )


def robust_bayesian_optimize(
    objective: Callable[[np.ndarray], np.ndarray | float] | Any,
    space: ParameterSpace,
    *,
    risk: RiskMeasure = "cvar",
    kappa_risk: float = 1.0,
    alpha: float = 0.95,
    n_scenarios: int = 64,
    n_init: int | None = None,
    n_iter: int = 15,
    acq: AcquisitionName = "ei",
    xi: float = 0.01,
    kappa_acq: float = 2.0,
    nan_policy: NanPolicy = "omit",
    seed: int | None = 42,
) -> BayesOptResult:
    """Bayesian optimization of a robust risk measure over uncertain parameters using CRN."""
    active = space.active_parameters
    design_indices: list[int] = []
    uncertain_indices: list[int] = []
    other_defaults: list[tuple[int, float]] = []
    design_params: list[Parameter] = []
    uncertain_params: list[Parameter] = []

    for idx, p in enumerate(active):
        if p.role == "design":
            design_indices.append(idx)
            design_params.append(p)
        elif p.role == "uncertain":
            uncertain_indices.append(idx)
            uncertain_params.append(p)
        else:
            assert p.default is not None
            other_defaults.append((idx, float(p.default)))

    if not design_params:
        raise ValueError("ParameterSpace must contain at least one 'design' parameter.")

    design_bounds = [(float(p.bounds[0]), float(p.bounds[1])) for p in design_params]
    u_scen = _sample_uncertain_qmc(uncertain_params, n_scenarios=n_scenarios, seed=seed)
    x_template = np.empty((n_scenarios, space.dim), dtype=np.float64)
    if uncertain_indices:
        x_template[:, uncertain_indices] = u_scen
    for idx, val in other_defaults:
        x_template[:, idx] = val

    def _risk_objective(x_d: np.ndarray) -> float:
        x_d_1d = np.asarray(x_d, dtype=np.float64).ravel()
        x_eval = x_template.copy()
        x_eval[:, design_indices] = x_d_1d[None, :]
        y_scen = _evaluate_batch(objective, x_eval)
        return compute_risk(
            y_scen,
            risk=risk,
            kappa=kappa_risk,
            alpha=alpha,
            nan_policy=nan_policy,
        )

    return bayesian_optimize(
        _risk_objective,
        design_bounds,
        n_init=n_init,
        n_iter=n_iter,
        acq=acq,
        xi=xi,
        kappa=kappa_acq,
        maximize=False,
        nan_policy=nan_policy,
        seed=seed,
    )
