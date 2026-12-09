"""Weighted Proper Orthogonal Decomposition (POD) / PCA in arbitrary SPD inner products."""

from __future__ import annotations

import numpy as np
from scipy import linalg, sparse


class WeightedPOD:
    """Weighted POD / PCA minimizing reconstruction error in the W-norm.

    Modes satisfy ``Phi^T W Phi = I`` where ``<u, v>_W = u^T W v``.
    Uses the snapshot-matrix Gram eigendecomposition ``S^T W S`` (for snapshots
    stored as rows ``X_c`` of shape ``(n_snapshots, n_dof)``, ``G = X_c W X_c^T``)
    so complexity scales with ``n_snapshots`` rather than ``n_dof``.
    """

    def __init__(
        self,
        n_components: int | None = None,
        energy_threshold: float | None = 0.999,
        weight_matrix: np.ndarray | sparse.spmatrix | None = None,
        center: bool = True,
    ) -> None:
        if n_components is not None and n_components <= 0:
            raise ValueError("n_components must be positive.")
        if energy_threshold is not None and not (0.0 < energy_threshold <= 1.0):
            raise ValueError("energy_threshold must be in (0, 1].")

        self.n_components = n_components
        self.energy_threshold = energy_threshold
        self.weight_matrix = weight_matrix
        self.center = center

        self.mean_: np.ndarray | None = None
        self.components_: np.ndarray | None = None
        self.singular_values_: np.ndarray | None = None
        self.explained_variance_: np.ndarray | None = None
        self.explained_variance_ratio_: np.ndarray | None = None
        self.n_components_: int = 0
        self._weight: np.ndarray | sparse.spmatrix | None = None

    @staticmethod
    def _normalize_weight(
        w: np.ndarray | sparse.spmatrix | None,
        n_dof: int,
    ) -> np.ndarray | sparse.spmatrix | None:
        if w is None:
            return None
        if sparse.issparse(w):
            if w.shape != (n_dof, n_dof):
                raise ValueError(f"Weight matrix shape {w.shape} != ({n_dof}, {n_dof})")
            return w
        arr = np.asarray(w, dtype=np.float64)
        if arr.ndim == 1:
            if arr.shape != (n_dof,):
                raise ValueError(f"Diagonal weight length {arr.shape} != ({n_dof},)")
            return sparse.diags(arr, offsets=0, format="csr")
        if arr.shape != (n_dof, n_dof):
            raise ValueError(f"Weight matrix shape {arr.shape} != ({n_dof}, {n_dof})")
        return arr

    def _apply_weight(self, mat: np.ndarray) -> np.ndarray:
        """Compute ``W @ mat`` for ``mat`` of shape ``(n_dof, k)``."""
        if self._weight is None:
            return mat
        return self._weight @ mat

    def fit(
        self,
        snapshots: np.ndarray,
        weight_matrix: np.ndarray | sparse.spmatrix | None = None,
    ) -> WeightedPOD:
        """Fit W-orthogonal POD modes from ``snapshots`` of shape ``(n_snapshots, n_dof)``."""
        x = np.asarray(snapshots, dtype=np.float64)
        if x.ndim != 2:
            raise ValueError(f"Expected 2D snapshots array, got shape {x.shape}")
        n_snap, n_dof = x.shape
        if n_snap == 0:
            raise ValueError("snapshots must contain at least one row.")

        w_input = weight_matrix if weight_matrix is not None else self.weight_matrix
        self._weight = self._normalize_weight(w_input, n_dof)

        if self.center:
            self.mean_ = np.mean(x, axis=0)
            x_c = x - self.mean_
        else:
            self.mean_ = np.zeros(n_dof, dtype=np.float64)
            x_c = x

        # Snapshot Gram matrix: G = X_c @ W @ X_c^T, shape (n_snap, n_snap)
        wx_t = self._apply_weight(x_c.T)
        gram = x_c @ wx_t
        gram = 0.5 * (gram + gram.T)

        eigvals, eigvecs = linalg.eigh(gram)
        # Sort descending
        idx = np.argsort(eigvals)[::-1]
        eigvals = eigvals[idx]
        eigvecs = eigvecs[:, idx]

        max_eig = max(float(eigvals[0]), 0.0)
        tol = 1e-14 * max(max_eig, 1.0)
        valid = eigvals > tol
        eigvals_pos = eigvals[valid]
        eigvecs_pos = eigvecs[:, valid]

        if len(eigvals_pos) == 0:
            self.components_ = np.zeros((0, n_dof), dtype=np.float64)
            self.singular_values_ = np.zeros(0, dtype=np.float64)
            self.explained_variance_ = np.zeros(0, dtype=np.float64)
            self.explained_variance_ratio_ = np.zeros(0, dtype=np.float64)
            self.n_components_ = 0
            return self

        total_energy = float(np.sum(eigvals_pos))
        ratios = eigvals_pos / total_energy

        if self.n_components is not None:
            r = min(self.n_components, len(eigvals_pos))
        elif self.energy_threshold is not None:
            cum = np.cumsum(ratios)
            r = int(np.searchsorted(cum, self.energy_threshold, side="left")) + 1
            r = min(r, len(eigvals_pos))
        else:
            r = len(eigvals_pos)

        lam_r = eigvals_pos[:r]
        v_r = eigvecs_pos[:, :r]
        s_r = np.sqrt(lam_r)

        # Modes: Phi = X_c^T @ V_r / sqrt(lam_r) -> shape (n_dof, r)
        phi = (x_c.T @ v_r) / s_r[None, :]
        # Re-orthogonalize in W-inner product for numerical precision if needed
        self.components_ = phi.T.copy()  # (r, n_dof)
        self.singular_values_ = s_r
        denom = max(n_snap - 1, 1) if self.center else n_snap
        self.explained_variance_ = lam_r / denom
        self.explained_variance_ratio_ = ratios[:r]
        self.n_components_ = r
        return self

    @property
    def modes(self) -> np.ndarray:
        """POD basis modes of shape ``(n_dof, n_components_)``."""
        if self.components_ is None:
            raise RuntimeError("WeightedPOD has not been fitted.")
        return self.components_.T

    def transform(self, x: np.ndarray) -> np.ndarray:
        """Project snapshots ``(n_samples, n_dof)`` onto W-orthogonal modes."""
        if self.components_ is None or self.mean_ is None:
            raise RuntimeError("WeightedPOD has not been fitted.")
        arr = np.asarray(x, dtype=np.float64)
        is_1d = arr.ndim == 1
        if is_1d:
            arr = arr[None, :]
        x_c = arr - self.mean_
        w_phi = self._apply_weight(self.components_.T)
        coeffs = x_c @ w_phi
        return coeffs[0] if is_1d else coeffs

    def inverse_transform(self, coeffs: np.ndarray) -> np.ndarray:
        """Reconstruct fields from modal coefficients ``(n_samples, n_components_)``."""
        if self.components_ is None or self.mean_ is None:
            raise RuntimeError("WeightedPOD has not been fitted.")
        c = np.asarray(coeffs, dtype=np.float64)
        is_1d = c.ndim == 1
        if is_1d:
            c = c[None, :]
        rec = c @ self.components_ + self.mean_
        return rec[0] if is_1d else rec

    def w_norm_sq(self, x: np.ndarray) -> np.ndarray:
        """Compute squared W-norm ``u^T W u`` for each row of ``x``."""
        arr = np.asarray(x, dtype=np.float64)
        if arr.ndim == 1:
            arr = arr[None, :]
        wx_t = self._apply_weight(arr.T)
        return np.sum(arr * wx_t.T, axis=1)

    def reconstruction_error(self, x: np.ndarray, relative: bool = True) -> float:
        """Compute W-norm root-mean-square reconstruction error on ``x``."""
        if self.mean_ is None:
            raise RuntimeError("WeightedPOD has not been fitted.")
        arr = np.asarray(x, dtype=np.float64)
        if arr.ndim == 1:
            arr = arr[None, :]
        rec = self.inverse_transform(self.transform(arr))
        err_sq = float(np.sum(self.w_norm_sq(arr - rec)))
        if not relative:
            return float(np.sqrt(err_sq / arr.shape[0]))
        ref = arr - self.mean_ if self.center else arr
        ref_sq = float(np.sum(self.w_norm_sq(ref)))
        if ref_sq <= 0.0:
            return 0.0
        return float(np.sqrt(err_sq / ref_sq))
