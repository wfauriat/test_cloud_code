"""Surrogate validation metrics and K-fold / LOO cross-validation."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any, Literal

import numpy as np
from scipy import stats

from uqkit.dataset import RunStatus


@dataclass
class CVMetrics:
    """Cross-validation summary metrics."""

    q2: float
    rmse: float
    nrmse: float
    coverage: dict[float, float]
    y_pred: np.ndarray
    y_std: np.ndarray | None
    n_total: int
    n_valid: int
    n_skipped: int


def q2_score(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Compute coefficient of determination :math:`Q^2` (or :math:`R^2`)."""
    yt = np.asarray(y_true, dtype=np.float64).ravel()
    yp = np.asarray(y_pred, dtype=np.float64).ravel()
    ss_res = float(np.sum((yt - yp) ** 2))
    ss_tot = float(np.sum((yt - np.mean(yt)) ** 2))
    if ss_tot <= 0.0:
        return 1.0 if ss_res <= 1e-24 else 0.0
    return 1.0 - ss_res / ss_tot


def rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Root-mean-square error."""
    yt = np.asarray(y_true, dtype=np.float64).ravel()
    yp = np.asarray(y_pred, dtype=np.float64).ravel()
    return float(np.sqrt(np.mean((yt - yp) ** 2)))


def nrmse(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    normalization: Literal["std", "range"] = "std",
) -> float:
    """Normalized root-mean-square error."""
    err = rmse(y_true, y_pred)
    yt = np.asarray(y_true, dtype=np.float64).ravel()
    if normalization == "std":
        denom = float(np.std(yt))
    elif normalization == "range":
        denom = float(np.max(yt) - np.min(yt))
    else:
        raise ValueError(f"Unsupported normalization: {normalization!r}")
    if denom <= 0.0:
        return 0.0 if err <= 1e-12 else float("inf")
    return err / denom


def predictive_coverage(
    y_true: np.ndarray,
    y_mean: np.ndarray,
    y_std: np.ndarray,
    levels: Sequence[float] = (0.90, 0.95),
) -> dict[float, float]:
    """Empirical coverage of Gaussian predictive intervals at nominal ``levels``."""
    yt = np.asarray(y_true, dtype=np.float64).ravel()
    ym = np.asarray(y_mean, dtype=np.float64).ravel()
    ys = np.asarray(y_std, dtype=np.float64).ravel()

    out: dict[float, float] = {}
    for lvl in levels:
        z = float(stats.norm.ppf(0.5 + 0.5 * float(lvl)))
        inside = np.abs(yt - ym) <= z * ys
        out[float(lvl)] = float(np.mean(inside))
    return out


def filter_valid_rows(
    x: np.ndarray,
    y: np.ndarray,
    statuses: Sequence[RunStatus] | None = None,
) -> tuple[np.ndarray, np.ndarray, int]:
    """Skip non-OK rows and rows with non-finite values.

    Returns ``(x_valid, y_valid, n_skipped)``.
    """
    x_arr = np.asarray(x, dtype=np.float64)
    y_arr = np.asarray(y, dtype=np.float64)
    n = x_arr.shape[0]
    if y_arr.shape[0] != n:
        raise ValueError("x and y must have the same number of rows.")

    mask = np.all(np.isfinite(x_arr), axis=1)
    if y_arr.ndim == 1:
        mask &= np.isfinite(y_arr)
    else:
        axes = tuple(range(1, y_arr.ndim))
        mask &= np.all(np.isfinite(y_arr), axis=axes)

    if statuses is not None:
        if len(statuses) != n:
            raise ValueError("statuses length must match x rows.")
        status_mask = np.array([s == RunStatus.OK for s in statuses], dtype=bool)
        mask &= status_mask

    n_valid = int(np.sum(mask))
    return x_arr[mask], y_arr[mask], n - n_valid


def cross_validate_surrogate(
    surrogate_factory: Callable[[], Any],
    x: np.ndarray,
    y: np.ndarray,
    n_splits: int | Literal["loo"] = 5,
    seed: int | None = 42,
    statuses: Sequence[RunStatus] | None = None,
    levels: Sequence[float] = (0.90, 0.95),
    nrmse_norm: Literal["std", "range"] = "std",
) -> CVMetrics:
    """Run K-fold or LOO cross-validation, explicitly skipping non-OK rows."""
    n_total = np.asarray(x).shape[0]
    x_valid, y_valid, n_skipped = filter_valid_rows(x, y, statuses=statuses)
    n_valid = x_valid.shape[0]
    if n_valid < 2:
        raise ValueError(f"Need at least 2 valid rows for CV, got {n_valid}.")

    k_folds = n_valid if n_splits == "loo" else int(n_splits)
    if k_folds < 2 or k_folds > n_valid:
        raise ValueError(f"n_splits must be in [2, {n_valid}], got {k_folds}.")

    rng = np.random.default_rng(seed)
    perm = np.arange(n_valid) if k_folds == n_valid else rng.permutation(n_valid)
    folds = np.array_split(perm, k_folds)

    y_pred = np.empty_like(y_valid, dtype=np.float64)
    y_std = np.empty_like(y_valid, dtype=np.float64)
    has_std = True

    for test_idx in folds:
        train_mask = np.ones(n_valid, dtype=bool)
        train_mask[test_idx] = False
        x_tr, y_tr = x_valid[train_mask], y_valid[train_mask]
        x_te = x_valid[test_idx]

        model = surrogate_factory()
        model.fit(x_tr, y_tr)
        try:
            pred = model.predict(x_te, return_std=True)
            if isinstance(pred, tuple) and len(pred) == 2:
                y_pred[test_idx] = pred[0]
                y_std[test_idx] = pred[1]
            else:
                y_pred[test_idx] = pred
                has_std = False
        except TypeError:
            y_pred[test_idx] = model.predict(x_te)
            has_std = False

    cov = predictive_coverage(y_valid, y_pred, y_std, levels=levels) if has_std else {}
    return CVMetrics(
        q2=q2_score(y_valid, y_pred),
        rmse=rmse(y_valid, y_pred),
        nrmse=nrmse(y_valid, y_pred, normalization=nrmse_norm),
        coverage=cov,
        y_pred=y_pred,
        y_std=y_std if has_std else None,
        n_total=n_total,
        n_valid=n_valid,
        n_skipped=n_skipped,
    )
