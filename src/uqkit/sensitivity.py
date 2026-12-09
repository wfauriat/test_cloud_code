"""Sensitivity analysis: Sobol indices (with bootstrap CIs, field maps) and Morris screening."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any, Literal

import numpy as np

from uqkit.doe import sample_morris, sample_saltelli
from uqkit.space import ParameterSpace

NanPolicy = Literal["raise", "omit"]


@dataclass
class SobolResult:
    """Result of Sobol variance-based sensitivity analysis."""

    names: list[str]
    S1: np.ndarray
    ST: np.ndarray
    S1_ci_low: np.ndarray
    S1_ci_high: np.ndarray
    ST_ci_low: np.ndarray
    ST_ci_high: np.ndarray
    S1_std: np.ndarray
    ST_std: np.ndarray
    ci_level: float
    n_samples: int
    n_valid: int
    variance: float

    def to_dict(self) -> dict[str, Any]:
        """Convert result to a JSON-serializable dictionary."""
        return {
            "names": list(self.names),
            "S1": self.S1.tolist(),
            "ST": self.ST.tolist(),
            "S1_ci_low": self.S1_ci_low.tolist(),
            "S1_ci_high": self.S1_ci_high.tolist(),
            "ST_ci_low": self.ST_ci_low.tolist(),
            "ST_ci_high": self.ST_ci_high.tolist(),
            "S1_std": self.S1_std.tolist(),
            "ST_std": self.ST_std.tolist(),
            "ci_level": self.ci_level,
            "n_samples": self.n_samples,
            "n_valid": self.n_valid,
            "variance": self.variance,
        }


@dataclass
class FieldSobolResult:
    """Result of per-node spatial/field Sobol sensitivity analysis."""

    names: list[str]
    S1: np.ndarray
    ST: np.ndarray
    variance: np.ndarray
    n_samples: int
    n_valid: int


@dataclass
class MorrisResult:
    """Result of Morris elementary-effects screening."""

    names: list[str]
    mu: np.ndarray
    mu_star: np.ndarray
    sigma: np.ndarray
    n_trajectories: int
    n_valid_effects: np.ndarray

    def ranking(self) -> list[str]:
        """Return parameter names sorted descending by ``mu_star``."""
        order = np.argsort(self.mu_star)[::-1]
        return [self.names[int(i)] for i in order]


def _evaluate_model_scalar(
    model: Callable[[np.ndarray], np.ndarray] | Any,
    x: np.ndarray,
) -> np.ndarray:
    """Evaluate a callable or surrogate on ``x`` of shape ``(n, d)`` -> ``(n,)``."""
    n = x.shape[0]
    if hasattr(model, "predict"):
        try:
            out = model.predict(x, return_std=False)
        except TypeError:
            out = model.predict(x)
        if isinstance(out, tuple):
            out = out[0]
        arr = np.asarray(out, dtype=np.float64).reshape(-1)
        if arr.shape != (n,):
            raise ValueError(f"Surrogate predict returned shape {arr.shape}, expected ({n},)")
        return arr

    try:
        out = model(x)
        arr = np.asarray(out, dtype=np.float64)
        if arr.ndim == 2 and arr.shape == (n, 1):
            return arr[:, 0]
        if arr.ndim == 1 and arr.shape == (n,):
            return arr
    except Exception:  # noqa: BLE001
        pass

    # Fallback: row-by-row evaluation for non-vectorized callables
    vals = np.empty(n, dtype=np.float64)
    for i in range(n):
        vals[i] = float(model(x[i]))
    return vals


def _evaluate_model_field(
    model: Callable[[np.ndarray], np.ndarray] | Any,
    x: np.ndarray,
) -> np.ndarray:
    """Evaluate a callable or field surrogate on ``x`` of shape ``(n, d)`` -> ``(n, n_dof)``."""
    n = x.shape[0]
    if hasattr(model, "predict"):
        try:
            out = model.predict(x, return_std=False)
        except TypeError:
            out = model.predict(x)
        if isinstance(out, tuple):
            out = out[0]
        arr = np.asarray(out, dtype=np.float64)
        if arr.ndim != 2 or arr.shape[0] != n:
            raise ValueError(f"Field surrogate predict returned shape {arr.shape}, expected ({n}, n_dof)")
        return arr

    try:
        out = model(x)
        arr = np.asarray(out, dtype=np.float64)
        if arr.ndim == 2 and arr.shape[0] == n:
            return arr
    except Exception:  # noqa: BLE001
        pass

    rows = [np.asarray(model(x[i]), dtype=np.float64).ravel() for i in range(n)]
    return np.vstack(rows)


def _compute_sobol_core(
    y_a: np.ndarray,
    y_b: np.ndarray,
    y_ab: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, float]:
    """Compute Saltelli (2010) S1 and Jansen (1999) ST from paired blocks.

    Parameters
    ----------
    y_a : ndarray of shape (n_valid,)
    y_b : ndarray of shape (n_valid,)
    y_ab : ndarray of shape (d, n_valid)
    """
    var_y = float(np.var(np.concatenate([y_a, y_b]), ddof=0))
    d = y_ab.shape[0]
    if var_y <= 0.0:
        return np.zeros(d, dtype=np.float64), np.zeros(d, dtype=np.float64), 0.0

    # Saltelli (2010) first-order & Jansen (1999) total-effect
    s1 = np.mean(y_b[None, :] * (y_ab - y_a[None, :]), axis=1) / var_y
    st = 0.5 * np.mean((y_a[None, :] - y_ab) ** 2, axis=1) / var_y
    return s1, st, var_y


def sobol_indices_from_samples(
    y: np.ndarray,
    n: int,
    d: int,
    names: Sequence[str] | None = None,
    calc_second_order: bool = False,
    n_bootstrap: int = 200,
    ci_level: float = 0.95,
    seed: int | None = 42,
    nan_policy: NanPolicy = "raise",
) -> SobolResult:
    """Compute Sobol S1 and ST indices with bootstrap CIs from Saltelli outputs.

    NaN / failed-row policy
    -----------------------
    - ``nan_policy="raise"`` (default): raises ``ValueError`` if any output in ``y``
      is non-finite (NaN or +/-inf).
    - ``nan_policy="omit"``: drops any Saltelli base index ``k in 0..n-1`` for
      which *any* of ``y_A[k]``, ``y_B[k]``, or ``y_AB_i[k]`` (across all ``i``)
      is non-finite, preserving exact Saltelli pairing across the remaining rows.
    """
    if nan_policy not in ("raise", "omit"):
        raise ValueError(f"Unsupported nan_policy: {nan_policy!r}")
    if not (0.0 < ci_level < 1.0):
        raise ValueError("ci_level must be in (0, 1).")
    if n_bootstrap < 0:
        raise ValueError("n_bootstrap must be non-negative.")

    y_arr = np.asarray(y, dtype=np.float64)
    expected = n * (2 * d + 2 if calc_second_order else d + 2)
    if y_arr.shape != (expected,):
        raise ValueError(f"Expected y shape ({expected},), got {y_arr.shape}")

    y_a = y_arr[0:n]
    y_b = y_arr[n : 2 * n]
    y_ab = np.stack([y_arr[(2 + i) * n : (3 + i) * n] for i in range(d)], axis=0)

    finite_mask = np.isfinite(y_a) & np.isfinite(y_b) & np.all(np.isfinite(y_ab), axis=0)
    if calc_second_order:
        y_ba = np.stack([y_arr[(2 + d + i) * n : (3 + d + i) * n] for i in range(d)], axis=0)
        finite_mask = finite_mask & np.all(np.isfinite(y_ba), axis=0)

    if not np.all(finite_mask):
        n_bad = int(np.sum(~finite_mask))
        if nan_policy == "raise":
            raise ValueError(
                f"Detected {n_bad} Saltelli sample block(s) with non-finite outputs; "
                "set nan_policy='omit' to filter failed rows cleanly."
            )
        y_a = y_a[finite_mask]
        y_b = y_b[finite_mask]
        y_ab = y_ab[:, finite_mask]

    n_valid = int(y_a.shape[0])
    if n_valid < 2:
        raise ValueError(
            f"At least 2 valid Saltelli sample blocks are required, got {n_valid}."
        )

    s1, st, var_y = _compute_sobol_core(y_a, y_b, y_ab)

    if n_bootstrap > 0:
        rng = np.random.default_rng(seed)
        s1_boot = np.empty((n_bootstrap, d), dtype=np.float64)
        st_boot = np.empty((n_bootstrap, d), dtype=np.float64)
        for b in range(n_bootstrap):
            idx = rng.integers(0, n_valid, size=n_valid)
            s1_b, st_b, _ = _compute_sobol_core(y_a[idx], y_b[idx], y_ab[:, idx])
            s1_boot[b] = s1_b
            st_boot[b] = st_b
        alpha = 1.0 - ci_level
        low_q = 100.0 * (0.5 * alpha)
        high_q = 100.0 * (1.0 - 0.5 * alpha)
        s1_ci_low = np.percentile(s1_boot, low_q, axis=0)
        s1_ci_high = np.percentile(s1_boot, high_q, axis=0)
        st_ci_low = np.percentile(st_boot, low_q, axis=0)
        st_ci_high = np.percentile(st_boot, high_q, axis=0)
        s1_std = np.std(s1_boot, axis=0, ddof=1) if n_bootstrap > 1 else np.zeros(d)
        st_std = np.std(st_boot, axis=0, ddof=1) if n_bootstrap > 1 else np.zeros(d)
    else:
        s1_ci_low = s1.copy()
        s1_ci_high = s1.copy()
        st_ci_low = st.copy()
        st_ci_high = st.copy()
        s1_std = np.zeros(d, dtype=np.float64)
        st_std = np.zeros(d, dtype=np.float64)

    param_names = list(names) if names is not None else [f"x{i}" for i in range(d)]
    return SobolResult(
        names=param_names,
        S1=s1,
        ST=st,
        S1_ci_low=s1_ci_low,
        S1_ci_high=s1_ci_high,
        ST_ci_low=st_ci_low,
        ST_ci_high=st_ci_high,
        S1_std=s1_std,
        ST_std=st_std,
        ci_level=ci_level,
        n_samples=n,
        n_valid=n_valid,
        variance=var_y,
    )


def sobol_indices(
    model: Callable[[np.ndarray], np.ndarray] | Any,
    space: ParameterSpace,
    n: int = 1024,
    seed: int | None = 42,
    calc_second_order: bool = False,
    scramble: bool = True,
    n_bootstrap: int = 200,
    ci_level: float = 0.95,
    nan_policy: NanPolicy = "raise",
) -> SobolResult:
    """Compute Saltelli/Jansen Sobol indices S1 and ST with bootstrap CIs.

    Supports any vectorized/scalar callable ``model(X)`` or surrogate with
    ``.predict(X, return_std=False)``.
    """
    x_design = sample_saltelli(
        space,
        n=n,
        seed=seed,
        calc_second_order=calc_second_order,
        scramble=scramble,
    )
    y = _evaluate_model_scalar(model, x_design)
    return sobol_indices_from_samples(
        y=y,
        n=n,
        d=space.dim,
        names=space.names,
        calc_second_order=calc_second_order,
        n_bootstrap=n_bootstrap,
        ci_level=ci_level,
        seed=seed,
        nan_policy=nan_policy,
    )


def field_sobol_maps(
    model: Callable[[np.ndarray], np.ndarray] | Any,
    space: ParameterSpace,
    n: int = 512,
    seed: int | None = 42,
    scramble: bool = True,
    nan_policy: NanPolicy = "raise",
) -> FieldSobolResult:
    """Compute per-node Sobol sensitivity maps ``S1`` and ``ST`` for field outputs.

    When ``model`` is a fitted ``FieldSurrogate`` (exposing ``pod_`` and
    ``mode_surrogates_``), Saltelli statistics are computed directly in POD
    modal space and projected onto the spatial nodes via ``Phi @ M @ Phi^T``,
    avoiding full-field materialization across all Saltelli samples.
    """
    if nan_policy not in ("raise", "omit"):
        raise ValueError(f"Unsupported nan_policy: {nan_policy!r}")

    d = space.dim
    x_design = sample_saltelli(
        space,
        n=n,
        seed=seed,
        calc_second_order=False,
        scramble=scramble,
    )

    # Fast POD modal path for FieldSurrogate
    if (
        hasattr(model, "pod_")
        and hasattr(model, "mode_surrogates_")
        and model.pod_ is not None
        and model.pod_.components_ is not None
        and model.pod_.mean_ is not None
    ):
        pod = model.pod_
        r = pod.n_components_
        n_dof = pod.mean_.shape[0]
        if r == 0:
            return FieldSobolResult(
                names=space.names,
                S1=np.zeros((d, n_dof), dtype=np.float64),
                ST=np.zeros((d, n_dof), dtype=np.float64),
                variance=np.zeros(n_dof, dtype=np.float64),
                n_samples=n,
                n_valid=n,
            )

        n_total = x_design.shape[0]
        coeffs = np.empty((n_total, r), dtype=np.float64)
        for k, surr in enumerate(model.mode_surrogates_):
            c_k = surr.predict(x_design, return_std=False)
            if isinstance(c_k, tuple):
                c_k = c_k[0]
            coeffs[:, k] = np.asarray(c_k, dtype=np.float64).ravel()

        c_a = coeffs[0:n]
        c_b = coeffs[n : 2 * n]
        c_ab = np.stack([coeffs[(2 + i) * n : (3 + i) * n] for i in range(d)], axis=0)

        finite_mask = (
            np.all(np.isfinite(c_a), axis=1)
            & np.all(np.isfinite(c_b), axis=1)
            & np.all(np.isfinite(c_ab), axis=(0, 2))
        )
        if not np.all(finite_mask):
            n_bad = int(np.sum(~finite_mask))
            if nan_policy == "raise":
                raise ValueError(
                    f"Detected {n_bad} Saltelli sample block(s) with non-finite modal outputs."
                )
            c_a = c_a[finite_mask]
            c_b = c_b[finite_mask]
            c_ab = c_ab[:, finite_mask, :]

        n_valid = int(c_a.shape[0])
        if n_valid < 2:
            raise ValueError(f"At least 2 valid Saltelli blocks required, got {n_valid}.")

        phi = pod.components_.T  # (n_dof, r)
        c_all = np.vstack([c_a, c_b])
        c_centered = c_all - np.mean(c_all, axis=0, keepdims=True)
        cov_c = (c_centered.T @ c_centered) / c_all.shape[0]
        var_node = np.maximum(np.sum((phi @ cov_c) * phi, axis=1), 0.0)

        s1_map = np.zeros((d, n_dof), dtype=np.float64)
        st_map = np.zeros((d, n_dof), dtype=np.float64)
        nz = var_node > 1e-30

        for i in range(d):
            m1 = (c_b.T @ (c_ab[i] - c_a)) / n_valid
            m1 = 0.5 * (m1 + m1.T)
            num_s1 = np.sum((phi @ m1) * phi, axis=1)

            diff = c_a - c_ab[i]
            mt = 0.5 * (diff.T @ diff) / n_valid
            num_st = np.sum((phi @ mt) * phi, axis=1)

            s1_map[i, nz] = num_s1[nz] / var_node[nz]
            st_map[i, nz] = num_st[nz] / var_node[nz]

        return FieldSobolResult(
            names=space.names,
            S1=s1_map,
            ST=st_map,
            variance=var_node,
            n_samples=n,
            n_valid=n_valid,
        )

    # Direct field evaluation path
    f_all = _evaluate_model_field(model, x_design)
    n_dof = f_all.shape[1]
    f_a = f_all[0:n]
    f_b = f_all[n : 2 * n]
    f_ab = np.stack([f_all[(2 + i) * n : (3 + i) * n] for i in range(d)], axis=0)

    finite_mask = (
        np.all(np.isfinite(f_a), axis=1)
        & np.all(np.isfinite(f_b), axis=1)
        & np.all(np.isfinite(f_ab), axis=(0, 2))
    )
    if not np.all(finite_mask):
        n_bad = int(np.sum(~finite_mask))
        if nan_policy == "raise":
            raise ValueError(
                f"Detected {n_bad} Saltelli sample block(s) with non-finite field outputs; "
                "set nan_policy='omit' to filter failed rows cleanly."
            )
        f_a = f_a[finite_mask]
        f_b = f_b[finite_mask]
        f_ab = f_ab[:, finite_mask, :]

    n_valid = int(f_a.shape[0])
    if n_valid < 2:
        raise ValueError(f"At least 2 valid Saltelli blocks required, got {n_valid}.")

    var_node = np.var(np.vstack([f_a, f_b]), axis=0, ddof=0)
    s1_map = np.zeros((d, n_dof), dtype=np.float64)
    st_map = np.zeros((d, n_dof), dtype=np.float64)
    nz = var_node > 1e-30

    for i in range(d):
        num_s1 = np.mean(f_b * (f_ab[i] - f_a), axis=0)
        num_st = 0.5 * np.mean((f_a - f_ab[i]) ** 2, axis=0)
        s1_map[i, nz] = num_s1[nz] / var_node[nz]
        st_map[i, nz] = num_st[nz] / var_node[nz]

    return FieldSobolResult(
        names=space.names,
        S1=s1_map,
        ST=st_map,
        variance=var_node,
        n_samples=n,
        n_valid=n_valid,
    )


def morris_analysis(
    model: Callable[[np.ndarray], np.ndarray] | Any,
    space: ParameterSpace,
    n_trajectories: int = 20,
    num_levels: int = 4,
    seed: int | None = 42,
    nan_policy: NanPolicy = "raise",
) -> MorrisResult:
    """Compute Morris elementary-effects statistics (``mu``, ``mu_star``, ``sigma``).

    Elementary effects are normalized by the step size in unit hypercube
    ``[0, 1]^d`` coordinates so parameters with different physical scales or
    distributions are directly comparable.

    NaN / failed-row policy
    -----------------------
    - ``nan_policy="raise"`` (default): raises ``ValueError`` if any trajectory
      evaluation is non-finite.
    - ``nan_policy="omit"``: omits any step whose start or end evaluation is
      non-finite while keeping valid steps from the same or other trajectories.
    """
    if nan_policy not in ("raise", "omit"):
        raise ValueError(f"Unsupported nan_policy: {nan_policy!r}")

    d = space.dim
    x_design = sample_morris(
        space,
        n_trajectories=n_trajectories,
        num_levels=num_levels,
        seed=seed,
    )
    y = _evaluate_model_scalar(model, x_design)

    if not np.all(np.isfinite(y)) and nan_policy == "raise":
        n_bad = int(np.sum(~np.isfinite(y)))
        raise ValueError(
            f"Detected {n_bad} non-finite Morris evaluation(s); "
            "set nan_policy='omit' to filter failed steps."
        )

    u_design = space.to_unit(x_design)
    effects: list[list[float]] = [[] for _ in range(d)]

    stride = d + 1
    for t in range(n_trajectories):
        base = t * stride
        for s in range(d):
            y0 = y[base + s]
            y1 = y[base + s + 1]
            if not (np.isfinite(y0) and np.isfinite(y1)):
                continue
            du_vec = u_design[base + s + 1] - u_design[base + s]
            dim_idx = int(np.argmax(np.abs(du_vec)))
            du = float(du_vec[dim_idx])
            if abs(du) < 1e-15:
                continue
            effects[dim_idx].append(float((y1 - y0) / du))

    mu = np.empty(d, dtype=np.float64)
    mu_star = np.empty(d, dtype=np.float64)
    sigma = np.empty(d, dtype=np.float64)
    n_valid = np.empty(d, dtype=np.int64)

    for j in range(d):
        arr = np.asarray(effects[j], dtype=np.float64)
        n_valid[j] = arr.size
        if arr.size == 0:
            raise ValueError(f"No valid Morris elementary effects for parameter {space.names[j]!r}.")
        mu[j] = float(np.mean(arr))
        mu_star[j] = float(np.mean(np.abs(arr)))
        sigma[j] = float(np.std(arr, ddof=1)) if arr.size > 1 else 0.0

    return MorrisResult(
        names=space.names,
        mu=mu,
        mu_star=mu_star,
        sigma=sigma,
        n_trajectories=n_trajectories,
        n_valid_effects=n_valid,
    )
