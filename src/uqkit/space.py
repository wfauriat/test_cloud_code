"""Parameter space definitions and canonical coordinate transformations."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Any, Literal

import numpy as np
from scipy import stats

DistributionName = Literal["uniform", "normal", "lognormal", "truncnormal"]
ParameterRole = Literal["uncertain", "design", "calibrated", "fixed"]
ReferenceFamily = Literal["legendre", "hermite"]

_EPS = 1e-12


@dataclass
class Parameter:
    """Single uncertain, design, calibrated, or fixed parameter.

    Supported distributions and ``params`` formats:
    - ``"uniform"``: ``(low, high)`` or ``{"low": ..., "high": ...}``
    - ``"normal"``: ``(mean, std)`` or ``{"mean": ..., "std": ...}``
    - ``"lognormal"``: ``(mu, sigma)`` or ``{"mu": ..., "sigma": ...}`` where
      ``log(X) ~ Normal(mu, sigma)``
    - ``"truncnormal"``: ``(mean, std, low, high)`` or
      ``{"mean": ..., "std": ..., "low": ..., "high": ...}``
    """

    name: str
    distribution: DistributionName
    params: dict[str, float] | tuple[float, ...] | list[float]
    role: ParameterRole = "uncertain"
    default: float | None = None
    _dist_params: dict[str, float] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("Parameter name must be non-empty.")
        if self.role not in ("uncertain", "design", "calibrated", "fixed"):
            raise ValueError(f"Unsupported parameter role: {self.role!r}")

        self._dist_params = self._normalize_params(self.distribution, self.params)

        if self.default is None:
            self.default = self._default_value()
        else:
            self.default = float(self.default)

    @staticmethod
    def _normalize_params(
        distribution: DistributionName,
        params: dict[str, float] | tuple[float, ...] | list[float],
    ) -> dict[str, float]:
        if distribution == "uniform":
            if isinstance(params, dict):
                low = float(params["low"])
                high = float(params["high"])
            else:
                low, high = float(params[0]), float(params[1])
            if not np.isfinite(low) or not np.isfinite(high) or low >= high:
                raise ValueError(f"Invalid uniform bounds: low={low}, high={high}")
            return {"low": low, "high": high}

        if distribution == "normal":
            if isinstance(params, dict):
                mean = float(params["mean"])
                std = float(params["std"])
            else:
                mean, std = float(params[0]), float(params[1])
            if not np.isfinite(mean) or not np.isfinite(std) or std <= 0.0:
                raise ValueError(f"Invalid normal params: mean={mean}, std={std}")
            return {"mean": mean, "std": std}

        if distribution == "lognormal":
            if isinstance(params, dict):
                mu = float(params["mu"])
                sigma = float(params["sigma"])
            else:
                mu, sigma = float(params[0]), float(params[1])
            if not np.isfinite(mu) or not np.isfinite(sigma) or sigma <= 0.0:
                raise ValueError(f"Invalid lognormal params: mu={mu}, sigma={sigma}")
            return {"mu": mu, "sigma": sigma}

        if distribution == "truncnormal":
            if isinstance(params, dict):
                mean = float(params["mean"])
                std = float(params["std"])
                low = float(params["low"])
                high = float(params["high"])
            else:
                mean, std, low, high = (
                    float(params[0]),
                    float(params[1]),
                    float(params[2]),
                    float(params[3]),
                )
            if not np.isfinite(mean) or not np.isfinite(std) or std <= 0.0:
                raise ValueError(f"Invalid truncnormal params: mean={mean}, std={std}")
            if not np.isfinite(low) or not np.isfinite(high) or low >= high:
                raise ValueError(f"Invalid truncnormal bounds: low={low}, high={high}")
            return {"mean": mean, "std": std, "low": low, "high": high}

        raise ValueError(f"Unsupported distribution: {distribution!r}")

    def _scipy_dist(self) -> stats.rv_continuous:
        p = self._dist_params
        if self.distribution == "uniform":
            return stats.uniform(loc=p["low"], scale=p["high"] - p["low"])
        if self.distribution == "normal":
            return stats.norm(loc=p["mean"], scale=p["std"])
        if self.distribution == "lognormal":
            return stats.lognorm(s=p["sigma"], scale=np.exp(p["mu"]))
        if self.distribution == "truncnormal":
            a = (p["low"] - p["mean"]) / p["std"]
            b = (p["high"] - p["mean"]) / p["std"]
            return stats.truncnorm(a=a, b=b, loc=p["mean"], scale=p["std"])
        raise ValueError(f"Unsupported distribution: {self.distribution!r}")

    def _default_value(self) -> float:
        p = self._dist_params
        if self.distribution == "uniform":
            return 0.5 * (p["low"] + p["high"])
        if self.distribution == "normal":
            return p["mean"]
        if self.distribution == "lognormal":
            return float(np.exp(p["mu"]))
        if self.distribution == "truncnormal":
            return float(self._scipy_dist().median())
        raise ValueError(f"Unsupported distribution: {self.distribution!r}")

    @property
    def bounds(self) -> tuple[float, float]:
        """Support ``(low, high)`` in physical space."""
        p = self._dist_params
        if self.distribution in ("uniform", "truncnormal"):
            return (p["low"], p["high"])
        if self.distribution == "lognormal":
            return (0.0, float("inf"))
        return (float("-inf"), float("inf"))

    @property
    def reference_family(self) -> ReferenceFamily:
        """Canonical polynomial family for reference coordinates."""
        if self.distribution in ("uniform", "truncnormal"):
            return "legendre"
        return "hermite"

    def to_unit(self, x: np.ndarray | float) -> np.ndarray:
        """Map physical coordinate(s) to unit hypercube ``[0, 1]`` via CDF."""
        arr = np.asarray(x, dtype=np.float64)
        return np.asarray(self._scipy_dist().cdf(arr), dtype=np.float64)

    def from_unit(self, u: np.ndarray | float) -> np.ndarray:
        """Map unit hypercube ``[0, 1]`` to physical coordinate(s) via PPF."""
        arr = np.asarray(u, dtype=np.float64)
        if np.any((arr < 0.0) | (arr > 1.0)):
            raise ValueError("Unit coordinates must lie in [0, 1].")
        if self.distribution in ("normal", "lognormal"):
            arr = np.clip(arr, _EPS, 1.0 - _EPS)
        return np.asarray(self._scipy_dist().ppf(arr), dtype=np.float64)

    def to_reference(self, x: np.ndarray | float) -> np.ndarray:
        """Map physical coordinate(s) to canonical reference space.

        - ``"uniform"``: ``[-1, 1]``
        - ``"truncnormal"``: ``[-1, 1]`` via probability integral transform
        - ``"normal"``: ``N(0, 1)``
        - ``"lognormal"``: ``N(0, 1)`` via ``(log(x) - mu) / sigma``
        """
        arr = np.asarray(x, dtype=np.float64)
        p = self._dist_params
        if self.distribution == "uniform":
            return 2.0 * (arr - p["low"]) / (p["high"] - p["low"]) - 1.0
        if self.distribution == "normal":
            return (arr - p["mean"]) / p["std"]
        if self.distribution == "lognormal":
            return (np.log(arr) - p["mu"]) / p["sigma"]
        if self.distribution == "truncnormal":
            return 2.0 * self.to_unit(arr) - 1.0
        raise ValueError(f"Unsupported distribution: {self.distribution!r}")

    def from_reference(self, z: np.ndarray | float) -> np.ndarray:
        """Map canonical reference coordinate(s) back to physical space."""
        arr = np.asarray(z, dtype=np.float64)
        p = self._dist_params
        if self.distribution == "uniform":
            return p["low"] + 0.5 * (arr + 1.0) * (p["high"] - p["low"])
        if self.distribution == "normal":
            return p["mean"] + p["std"] * arr
        if self.distribution == "lognormal":
            return np.exp(p["mu"] + p["sigma"] * arr)
        if self.distribution == "truncnormal":
            u = np.clip(0.5 * (arr + 1.0), 0.0, 1.0)
            return self.from_unit(u)
        raise ValueError(f"Unsupported distribution: {self.distribution!r}")

    def log_pdf(self, x: np.ndarray | float) -> np.ndarray:
        """Evaluate prior log-density in physical space."""
        arr = np.asarray(x, dtype=np.float64)
        return np.asarray(self._scipy_dist().logpdf(arr), dtype=np.float64)

    def pdf(self, x: np.ndarray | float) -> np.ndarray:
        """Evaluate prior density in physical space."""
        return np.exp(self.log_pdf(x))

    def sample(
        self,
        n: int,
        rng: np.random.Generator | int | None = None,
    ) -> np.ndarray:
        """Draw ``n`` independent samples in physical space."""
        if not isinstance(rng, np.random.Generator):
            rng = np.random.default_rng(rng)
        u = rng.uniform(0.0, 1.0, size=n)
        return self.from_unit(u)

    def to_json_dict(self) -> dict[str, Any]:
        """Serialize parameter definition to JSON-compatible dict."""
        return {
            "name": self.name,
            "distribution": self.distribution,
            "params": dict(self._dist_params),
            "role": self.role,
            "default": self.default,
        }

    @classmethod
    def from_json_dict(cls, data: dict[str, Any]) -> Parameter:
        """Deserialize parameter definition from JSON-compatible dict."""
        return cls(
            name=str(data["name"]),
            distribution=data["distribution"],
            params=data["params"],
            role=data.get("role", "uncertain"),
            default=data.get("default"),
        )


class ParameterSpace:
    """Collection of parameters with vectorized canonical coordinate mappings."""

    def __init__(self, parameters: Sequence[Parameter]) -> None:
        self._parameters = list(parameters)
        names = [p.name for p in self._parameters]
        if len(set(names)) != len(names):
            raise ValueError("Parameter names in ParameterSpace must be unique.")
        self._active = [p for p in self._parameters if p.role != "fixed"]
        self._fixed = [p for p in self._parameters if p.role == "fixed"]

    @property
    def parameters(self) -> list[Parameter]:
        """All parameters (including fixed)."""
        return list(self._parameters)

    @property
    def active_parameters(self) -> list[Parameter]:
        """Non-fixed parameters."""
        return list(self._active)

    @property
    def dim(self) -> int:
        """Number of active (non-fixed) parameters."""
        return len(self._active)

    @property
    def names(self) -> list[str]:
        """Names of active parameters."""
        return [p.name for p in self._active]

    @property
    def all_names(self) -> list[str]:
        """Names of all parameters (including fixed)."""
        return [p.name for p in self._parameters]

    @property
    def reference_families(self) -> list[ReferenceFamily]:
        """Canonical polynomial family per active dimension."""
        return [p.reference_family for p in self._active]

    def _validate_array(self, arr: np.ndarray | Sequence[float]) -> tuple[np.ndarray, bool]:
        x = np.asarray(arr, dtype=np.float64)
        is_1d = x.ndim == 1
        if is_1d:
            x = x[None, :]
        if x.ndim != 2 or x.shape[1] != self.dim:
            raise ValueError(f"Expected shape (n, {self.dim}) or ({self.dim},), got {x.shape}")
        return x, is_1d

    def to_unit(self, x: np.ndarray | Sequence[float]) -> np.ndarray:
        """Map physical coordinates ``(n, d)`` or ``(d,)`` to ``[0, 1]^d``."""
        arr, is_1d = self._validate_array(x)
        out = np.empty_like(arr)
        for j, p in enumerate(self._active):
            out[:, j] = p.to_unit(arr[:, j])
        return out[0] if is_1d else out

    def from_unit(self, u: np.ndarray | Sequence[float]) -> np.ndarray:
        """Map unit hypercube ``[0, 1]^d`` to physical coordinates."""
        arr, is_1d = self._validate_array(u)
        out = np.empty_like(arr)
        for j, p in enumerate(self._active):
            out[:, j] = p.from_unit(arr[:, j])
        return out[0] if is_1d else out

    def to_reference(self, x: np.ndarray | Sequence[float]) -> np.ndarray:
        """Map physical coordinates to canonical reference coordinates."""
        arr, is_1d = self._validate_array(x)
        out = np.empty_like(arr)
        for j, p in enumerate(self._active):
            out[:, j] = p.to_reference(arr[:, j])
        return out[0] if is_1d else out

    def from_reference(self, z: np.ndarray | Sequence[float]) -> np.ndarray:
        """Map canonical reference coordinates to physical coordinates."""
        arr, is_1d = self._validate_array(z)
        out = np.empty_like(arr)
        for j, p in enumerate(self._active):
            out[:, j] = p.from_reference(arr[:, j])
        return out[0] if is_1d else out

    def log_pdf(self, x: np.ndarray | Sequence[float]) -> np.ndarray | float:
        """Evaluate joint prior log-density across active parameters."""
        arr, is_1d = self._validate_array(x)
        total = np.zeros(arr.shape[0], dtype=np.float64)
        for j, p in enumerate(self._active):
            total += p.log_pdf(arr[:, j])
        return float(total[0]) if is_1d else total

    def pdf(self, x: np.ndarray | Sequence[float]) -> np.ndarray | float:
        """Evaluate joint prior density across active parameters."""
        lp = self.log_pdf(x)
        if isinstance(lp, float):
            return float(np.exp(lp))
        return np.exp(lp)

    def sample(self, n: int, seed: np.random.Generator | int | None = None) -> np.ndarray:
        """Draw ``n`` independent samples in physical space, shape ``(n, d)``."""
        rng = seed if isinstance(seed, np.random.Generator) else np.random.default_rng(seed)
        out = np.empty((n, self.dim), dtype=np.float64)
        for j, p in enumerate(self._active):
            out[:, j] = p.sample(n, rng=rng)
        return out

    def to_dict(self, x: np.ndarray | Sequence[float]) -> dict[str, float]:
        """Convert 1D active vector to full parameter dict (including fixed defaults)."""
        arr = np.asarray(x, dtype=np.float64)
        if arr.shape != (self.dim,):
            raise ValueError(f"Expected 1D vector of length {self.dim}, got {arr.shape}")
        result: dict[str, float] = {}
        active_idx = 0
        for p in self._parameters:
            if p.role == "fixed":
                assert p.default is not None
                result[p.name] = float(p.default)
            else:
                result[p.name] = float(arr[active_idx])
                active_idx += 1
        return result

    def from_dict(self, values: dict[str, float]) -> np.ndarray:
        """Extract 1D active parameter vector from a parameter dictionary."""
        return np.array([float(values[p.name]) for p in self._active], dtype=np.float64)

    def to_json_dict(self) -> dict[str, Any]:
        """Serialize space to JSON-compatible dict."""
        return {"parameters": [p.to_json_dict() for p in self._parameters]}

    @classmethod
    def from_json_dict(cls, data: dict[str, Any]) -> ParameterSpace:
        """Deserialize space from JSON-compatible dict."""
        return cls([Parameter.from_json_dict(p) for p in data["parameters"]])
