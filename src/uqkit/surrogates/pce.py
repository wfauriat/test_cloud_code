"""Owned Polynomial Chaos Expansion (PCE) surrogate with analytical Sobol indices."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Literal

import numpy as np
from scipy import linalg

from uqkit.space import ParameterSpace, ReferenceFamily

PCEMethod = Literal["ols", "ridge", "omp", "lars"]


def _eval_orthonormal_legendre_1d(z: np.ndarray, max_deg: int) -> np.ndarray:
    """Evaluate orthonormal Legendre polynomials ``0..max_deg`` on ``[-1, 1]``."""
    n = z.shape[0]
    out = np.empty((n, max_deg + 1), dtype=np.float64)
    out[:, 0] = 1.0
    if max_deg >= 1:
        p_prev = np.ones(n, dtype=np.float64)
        p_curr = z.copy()
        out[:, 1] = np.sqrt(3.0) * p_curr
        for k in range(1, max_deg):
            p_next = ((2 * k + 1) * z * p_curr - k * p_prev) / (k + 1)
            out[:, k + 1] = np.sqrt(2 * (k + 1) + 1) * p_next
            p_prev, p_curr = p_curr, p_next
    return out


def _eval_orthonormal_hermite_1d(z: np.ndarray, max_deg: int) -> np.ndarray:
    """Evaluate orthonormal probabilists' Hermite polynomials ``0..max_deg``."""
    n = z.shape[0]
    out = np.empty((n, max_deg + 1), dtype=np.float64)
    out[:, 0] = 1.0
    if max_deg >= 1:
        out[:, 1] = z
        for k in range(1, max_deg):
            out[:, k + 1] = (z * out[:, k] - np.sqrt(k) * out[:, k - 1]) / np.sqrt(k + 1)
    return out


def generate_multi_indices(
    dim: int,
    degree: int,
    q_norm: float = 1.0,
) -> np.ndarray:
    """Generate multi-indices ``alpha`` of shape ``(P, dim)`` with ``||alpha||_q <= degree``."""
    if dim <= 0:
        raise ValueError("dim must be positive.")
    if degree < 0:
        raise ValueError("degree must be non-negative.")
    if not (0.0 < q_norm <= 1.0):
        raise ValueError("q_norm must be in (0, 1].")

    indices: list[tuple[int, ...]] = []

    def _recurse(pos: int, current: list[int], q_sum: float) -> None:
        if pos == dim:
            indices.append(tuple(current))
            return
        for k in range(degree + 1):
            new_q_sum = q_sum + (k ** q_norm if k > 0 else 0.0)
            if new_q_sum <= (degree ** q_norm) + 1e-12:
                current.append(k)
                _recurse(pos + 1, current, new_q_sum)
                current.pop()
            else:
                break

    _recurse(0, [], 0.0)
    arr = np.array(indices, dtype=np.int64)
    # Sort by total degree, then lexicographically so (0,...,0) is always row 0
    order = np.lexsort([arr[:, j] for j in range(dim - 1, -1, -1)] + [np.sum(arr, axis=1)])
    return arr[order]


class PCESurrogate:
    """Polynomial Chaos Expansion surrogate with orthonormal Legendre/Hermite bases."""

    def __init__(
        self,
        degree: int = 3,
        space: ParameterSpace | None = None,
        families: Sequence[ReferenceFamily] | ReferenceFamily = "legendre",
        q_norm: float = 1.0,
        method: PCEMethod = "ols",
        alpha: float = 1e-6,
        max_nonzero: int | None = None,
    ) -> None:
        if degree < 0:
            raise ValueError("degree must be non-negative.")
        if method not in ("ols", "ridge", "omp", "lars"):
            raise ValueError(f"Unsupported PCE regression method: {method!r}")

        self.degree = int(degree)
        self.space = space
        self.families = families
        self.q_norm = float(q_norm)
        self.method: PCEMethod = method
        self.alpha = float(alpha)
        self.max_nonzero = max_nonzero

        self.dim_: int = 0
        self.families_: list[ReferenceFamily] = []
        self.multi_indices_: np.ndarray | None = None
        self.coeffs_: np.ndarray | None = None
        self.residual_std_: float = 0.0
        self._gram_inv: np.ndarray | None = None

    def _resolve_families(self, dim: int) -> list[ReferenceFamily]:
        if self.space is not None:
            if self.space.dim != dim:
                raise ValueError(f"Input dim {dim} != ParameterSpace.dim {self.space.dim}")
            return self.space.reference_families
        if isinstance(self.families, str):
            return [self.families] * dim
        fams = list(self.families)
        if len(fams) != dim:
            raise ValueError(f"Expected {dim} families, got {len(fams)}")
        return fams

    def _to_reference(self, x: np.ndarray) -> np.ndarray:
        if self.space is not None:
            return self.space.to_reference(x)
        return x

    def _design_matrix(self, x_phys: np.ndarray) -> np.ndarray:
        assert self.multi_indices_ is not None
        z = self._to_reference(x_phys)
        n, d = z.shape
        p_basis = self.multi_indices_.shape[0]

        poly_1d: list[np.ndarray] = []
        for j in range(d):
            max_deg_j = int(np.max(self.multi_indices_[:, j]))
            if self.families_[j] == "legendre":
                poly_1d.append(_eval_orthonormal_legendre_1d(z[:, j], max_deg_j))
            elif self.families_[j] == "hermite":
                poly_1d.append(_eval_orthonormal_hermite_1d(z[:, j], max_deg_j))
            else:
                raise ValueError(f"Unsupported basis family: {self.families_[j]!r}")

        phi = np.ones((n, p_basis), dtype=np.float64)
        for j in range(d):
            phi *= poly_1d[j][:, self.multi_indices_[:, j]]
        return phi

    def _fit_omp(self, phi: np.ndarray, y: np.ndarray) -> np.ndarray:
        """Sparse Orthogonal Matching Pursuit with BIC stopping."""
        n, p = phi.shape
        max_k = min(p, n - 1) if self.max_nonzero is None else min(self.max_nonzero, p, n)
        max_k = max(1, max_k)

        active: list[int] = [0]
        remaining = set(range(1, p))

        def _solve_active(cols: list[int]) -> tuple[np.ndarray, float]:
            sub = phi[:, cols]
            c, _, _, _ = linalg.lstsq(sub, y)
            rss = float(np.sum((y - sub @ c) ** 2))
            return c, rss

        best_cols = list(active)
        best_c, rss0 = _solve_active(best_cols)
        best_bic = n * np.log(max(rss0 / n, 1e-30)) + len(best_cols) * np.log(max(n, 2))
        resid = y - phi[:, best_cols] @ best_c

        while len(active) < max_k and remaining:
            rem_list = sorted(remaining)
            sub_rem = phi[:, rem_list]
            norms = np.linalg.norm(sub_rem, axis=0)
            norms = np.where(norms > 1e-14, norms, 1.0)
            corrs = np.abs((sub_rem.T @ resid) / norms)
            next_idx = rem_list[int(np.argmax(corrs))]

            active.append(next_idx)
            remaining.remove(next_idx)

            c_curr, rss = _solve_active(active)
            resid = y - phi[:, active] @ c_curr
            bic = n * np.log(max(rss / n, 1e-30)) + len(active) * np.log(max(n, 2))
            if bic <= best_bic:
                best_bic = bic
                best_cols = list(active)
                best_c = c_curr
            if rss < 1e-26 * max(float(np.sum(y ** 2)), 1.0):
                best_cols = list(active)
                best_c = c_curr
                break

        coeffs = np.zeros(p, dtype=np.float64)
        coeffs[best_cols] = best_c
        return coeffs

    def fit(self, x: np.ndarray, y: np.ndarray) -> PCESurrogate:
        """Fit PCE coefficients on training data ``(x, y)``."""
        x_arr = np.asarray(x, dtype=np.float64)
        y_arr = np.asarray(y, dtype=np.float64).ravel()
        if x_arr.ndim != 2:
            raise ValueError(f"Expected 2D x array, got shape {x_arr.shape}")
        if x_arr.shape[0] != y_arr.shape[0]:
            raise ValueError("x and y must have the same number of samples.")

        n, d = x_arr.shape
        self.dim_ = d
        self.families_ = self._resolve_families(d)
        self.multi_indices_ = generate_multi_indices(d, self.degree, self.q_norm)

        phi = self._design_matrix(x_arr)
        p = phi.shape[1]

        if self.method == "ols":
            coeffs, _, _, _ = linalg.lstsq(phi, y_arr)
            gram = phi.T @ phi + 1e-12 * np.eye(p)
            self._gram_inv = linalg.inv(gram)
        elif self.method == "ridge":
            gram = phi.T @ phi + self.alpha * np.eye(p)
            coeffs = linalg.solve(gram, phi.T @ y_arr, assume_a="pos")
            self._gram_inv = linalg.inv(gram)
        else:
            coeffs = self._fit_omp(phi, y_arr)
            gram = phi.T @ phi + 1e-8 * np.eye(p)
            self._gram_inv = linalg.inv(gram)

        self.coeffs_ = coeffs
        resid = y_arr - phi @ coeffs
        dof = max(n - min(p, n), 1)
        self.residual_std_ = float(np.sqrt(np.sum(resid ** 2) / dof))
        return self

    @property
    def mean_(self) -> float:
        """Analytical PCE mean ``c_0``."""
        if self.coeffs_ is None:
            raise RuntimeError("PCESurrogate has not been fitted.")
        return float(self.coeffs_[0])

    @property
    def variance_(self) -> float:
        """Analytical PCE variance ``sum_{alpha != 0} c_alpha^2``."""
        if self.coeffs_ is None:
            raise RuntimeError("PCESurrogate has not been fitted.")
        return float(np.sum(self.coeffs_[1:] ** 2))

    def sobol_first_order(self) -> np.ndarray:
        """Analytical first-order Sobol indices ``S_i``."""
        if self.coeffs_ is None or self.multi_indices_ is None:
            raise RuntimeError("PCESurrogate has not been fitted.")
        var = self.variance_
        if var <= 0.0:
            return np.zeros(self.dim_, dtype=np.float64)
        s1 = np.zeros(self.dim_, dtype=np.float64)
        for j in range(self.dim_):
            mask = (self.multi_indices_[:, j] > 0) & (
                np.sum(self.multi_indices_ > 0, axis=1) == 1
            )
            s1[j] = float(np.sum(self.coeffs_[mask] ** 2)) / var
        return s1

    def sobol_total(self) -> np.ndarray:
        """Analytical total-effect Sobol indices ``S_{T_i}``."""
        if self.coeffs_ is None or self.multi_indices_ is None:
            raise RuntimeError("PCESurrogate has not been fitted.")
        var = self.variance_
        if var <= 0.0:
            return np.zeros(self.dim_, dtype=np.float64)
        st = np.zeros(self.dim_, dtype=np.float64)
        for j in range(self.dim_):
            mask = self.multi_indices_[:, j] > 0
            st[j] = float(np.sum(self.coeffs_[mask] ** 2)) / var
        return st

    def predict(
        self,
        x_test: np.ndarray,
        return_std: bool = False,
    ) -> np.ndarray | tuple[np.ndarray, np.ndarray]:
        """Evaluate PCE at ``x_test``, optionally returning predictive std."""
        if self.coeffs_ is None or self.multi_indices_ is None:
            raise RuntimeError("PCESurrogate has not been fitted.")
        x_arr = np.asarray(x_test, dtype=np.float64)
        is_1d = x_arr.ndim == 1
        if is_1d:
            x_arr = x_arr[None, :]

        phi = self._design_matrix(x_arr)
        mean = phi @ self.coeffs_
        if not return_std:
            return mean[0] if is_1d else mean

        if self._gram_inv is not None:
            lev = np.sum((phi @ self._gram_inv) * phi, axis=1)
            std = self.residual_std_ * np.sqrt(np.maximum(1.0 + lev, 0.0))
        else:
            std = np.full_like(mean, self.residual_std_)
        return (mean[0], std[0]) if is_1d else (mean, std)
