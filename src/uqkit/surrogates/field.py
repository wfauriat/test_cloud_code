"""Field surrogate combining WeightedPOD with per-mode GP or PCE surrogates."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any, Literal

import numpy as np
from scipy import sparse

from uqkit.pod import WeightedPOD
from uqkit.surrogates.gp import GaussianProcessSurrogate
from uqkit.surrogates.pce import PCESurrogate

SurrogateKind = Literal["gp", "pce"]


class FieldSurrogate:
    """Surrogate model for high-dimensional spatial/mesh fields.

    Decomposes training fields via :class:`WeightedPOD` and fits an independent
    scalar surrogate (GP or PCE) for each retained POD mode, propagating modal
    predictive variance to per-node predictive std.
    """

    def __init__(
        self,
        surrogate_type: SurrogateKind = "gp",
        surrogate_kwargs: dict[str, Any] | None = None,
        surrogate_factory: Callable[[], Any] | None = None,
        n_components: int | None = None,
        energy_threshold: float | None = 0.999,
        weight_matrix: np.ndarray | sparse.spmatrix | None = None,
        include_truncation_variance: bool = True,
    ) -> None:
        if surrogate_type not in ("gp", "pce"):
            raise ValueError(f"Unsupported surrogate_type: {surrogate_type!r}")

        self.surrogate_type: SurrogateKind = surrogate_type
        self.surrogate_kwargs = dict(surrogate_kwargs or {})
        self.surrogate_factory = surrogate_factory
        self.n_components = n_components
        self.energy_threshold = energy_threshold
        self.weight_matrix = weight_matrix
        self.include_truncation_variance = include_truncation_variance

        self.pod_: WeightedPOD | None = None
        self.mode_surrogates_: list[Any] = []
        self.truncation_var_: np.ndarray | None = None

    def _make_mode_surrogate(self) -> Any:
        if self.surrogate_factory is not None:
            return self.surrogate_factory()
        if self.surrogate_type == "gp":
            return GaussianProcessSurrogate(**self.surrogate_kwargs)
        return PCESurrogate(**self.surrogate_kwargs)

    def fit(
        self,
        x: np.ndarray,
        fields: np.ndarray,
        weight_matrix: np.ndarray | sparse.spmatrix | None = None,
    ) -> FieldSurrogate:
        """Fit WeightedPOD and per-mode surrogates on ``(x, fields)``."""
        x_arr = np.asarray(x, dtype=np.float64)
        f_arr = np.asarray(fields, dtype=np.float64)
        if x_arr.ndim != 2 or f_arr.ndim != 2:
            raise ValueError("x and fields must be 2D arrays.")
        if x_arr.shape[0] != f_arr.shape[0]:
            raise ValueError("x and fields must have the same number of samples.")

        w_mat = weight_matrix if weight_matrix is not None else self.weight_matrix
        self.pod_ = WeightedPOD(
            n_components=self.n_components,
            energy_threshold=self.energy_threshold,
            weight_matrix=w_mat,
        ).fit(f_arr)

        coeffs = self.pod_.transform(f_arr)
        rec = self.pod_.inverse_transform(coeffs)
        self.truncation_var_ = np.mean((f_arr - rec) ** 2, axis=0)

        self.mode_surrogates_ = []
        for k in range(self.pod_.n_components_):
            surr = self._make_mode_surrogate()
            surr.fit(x_arr, coeffs[:, k])
            self.mode_surrogates_.append(surr)

        return self

    def predict(
        self,
        x_test: np.ndarray,
        return_std: bool = True,
    ) -> np.ndarray | tuple[np.ndarray, np.ndarray]:
        """Predict field mean (and per-node predictive std) at ``x_test``."""
        if self.pod_ is None or self.pod_.components_ is None or self.pod_.mean_ is None:
            raise RuntimeError("FieldSurrogate has not been fitted.")

        x_arr = np.asarray(x_test, dtype=np.float64)
        is_1d = x_arr.ndim == 1
        if is_1d:
            x_arr = x_arr[None, :]

        n_test = x_arr.shape[0]
        r = self.pod_.n_components_
        n_dof = self.pod_.mean_.shape[0]

        if r == 0:
            mean = np.broadcast_to(self.pod_.mean_, (n_test, n_dof)).copy()
            if not return_std:
                return mean[0] if is_1d else mean
            std = np.broadcast_to(
                np.sqrt(np.maximum(self.truncation_var_, 0.0)), (n_test, n_dof)
            ).copy()
            return (mean[0], std[0]) if is_1d else (mean, std)

        m_pred = np.empty((n_test, r), dtype=np.float64)
        s_pred = np.empty((n_test, r), dtype=np.float64)

        for k, surr in enumerate(self.mode_surrogates_):
            if return_std:
                mk, sk = surr.predict(x_arr, return_std=True)
                m_pred[:, k] = mk
                s_pred[:, k] = sk
            else:
                m_pred[:, k] = surr.predict(x_arr, return_std=False)

        mean = m_pred @ self.pod_.components_ + self.pod_.mean_
        if not return_std:
            return mean[0] if is_1d else mean

        var_node = (s_pred ** 2) @ (self.pod_.components_ ** 2)
        if self.include_truncation_variance and self.truncation_var_ is not None:
            var_node = var_node + self.truncation_var_[None, :]
        std = np.sqrt(np.maximum(var_node, 0.0))
        return (mean[0], std[0]) if is_1d else (mean, std)
