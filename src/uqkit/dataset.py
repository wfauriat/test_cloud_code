"""Dataset container, evaluation results, and resumable parallel study runner."""

from __future__ import annotations

import concurrent.futures
import hashlib
import json
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path
from typing import Any

import numpy as np

from uqkit.space import ParameterSpace


class RunStatus(StrEnum):
    """Execution status of a single solver/model evaluation."""

    OK = "OK"
    FAILED = "FAILED"
    DIVERGED = "DIVERGED"
    NON_CONVERGED = "NON_CONVERGED"
    MESH_ERROR = "MESH_ERROR"
    TIMEOUT = "TIMEOUT"


def compute_config_hash(
    params: dict[str, float],
    extra: dict[str, Any] | None = None,
) -> str:
    """Compute a deterministic SHA-256 hash for a parameter configuration."""
    canonical = {
        "params": {str(k): float(v) for k, v in sorted(params.items())},
        "extra": extra or {},
    }
    payload = json.dumps(canonical, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


@dataclass
class EvalResult:
    """Result of a single model or solver evaluation."""

    params: dict[str, float]
    config_hash: str = ""
    status: RunStatus = RunStatus.OK
    scalars: dict[str, float] = field(default_factory=dict)
    fields: dict[str, np.ndarray] = field(default_factory=dict)
    runtime_s: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)
    error_message: str = ""

    def __post_init__(self) -> None:
        if not self.config_hash:
            self.config_hash = compute_config_hash(self.params)
        if not isinstance(self.status, RunStatus):
            self.status = RunStatus(self.status)
        self.scalars = {str(k): float(v) for k, v in self.scalars.items()}
        self.fields = {
            str(k): np.asarray(v, dtype=np.float64) for k, v in self.fields.items()
        }


class StudyDataset:
    """Container for UQ study inputs, scalar/field outputs, statuses, and hashes."""

    def __init__(self, param_names: Sequence[str] | None = None) -> None:
        self.param_names: list[str] = list(param_names) if param_names is not None else []
        self._inputs: list[np.ndarray] = []
        self._scalar_rows: list[dict[str, float]] = []
        self._field_rows: list[dict[str, np.ndarray]] = []
        self._scalar_keys: list[str] = []
        self._field_shapes: dict[str, tuple[int, ...]] = {}
        self.statuses: list[RunStatus] = []
        self.config_hashes: list[str] = []
        self.runtimes_s: list[float] = []
        self.error_messages: list[str] = []
        self.metadata: list[dict[str, Any]] = []

    def __len__(self) -> int:
        return len(self.statuses)

    @property
    def X(self) -> np.ndarray:
        """Input parameter matrix of shape ``(n_samples, n_params)``."""
        if not self._inputs:
            return np.empty((0, len(self.param_names)), dtype=np.float64)
        return np.vstack(self._inputs)

    @property
    def inputs(self) -> np.ndarray:
        """Alias for ``X``."""
        return self.X

    @property
    def scalars(self) -> dict[str, np.ndarray]:
        """Dictionary mapping scalar names to ``(n_samples,)`` arrays."""
        n = len(self)
        out: dict[str, np.ndarray] = {}
        for key in self._scalar_keys:
            arr = np.full(n, np.nan, dtype=np.float64)
            for i, row in enumerate(self._scalar_rows):
                if key in row:
                    arr[i] = row[key]
            out[key] = arr
        return out

    @property
    def fields(self) -> dict[str, np.ndarray]:
        """Dictionary mapping field names to ``(n_samples, ...)`` arrays."""
        n = len(self)
        out: dict[str, np.ndarray] = {}
        for key, shape in self._field_shapes.items():
            arr = np.full((n, *shape), np.nan, dtype=np.float64)
            for i, row in enumerate(self._field_rows):
                if key in row:
                    arr[i] = row[key]
            out[key] = arr
        return out

    def ok_mask(self) -> np.ndarray:
        """Boolean mask of rows with ``RunStatus.OK``."""
        return np.array([s == RunStatus.OK for s in self.statuses], dtype=bool)

    def has_hash(self, config_hash: str) -> bool:
        """Return True if ``config_hash`` is already recorded."""
        return config_hash in self.config_hashes

    def completed_hashes(self, include_failed: bool = True) -> set[str]:
        """Return set of recorded config hashes."""
        if include_failed:
            return set(self.config_hashes)
        return {
            h for h, s in zip(self.config_hashes, self.statuses, strict=True) if s == RunStatus.OK
        }

    def add(self, result: EvalResult) -> None:
        """Append an ``EvalResult`` to the dataset, enforcing non-NaN OK invariant."""
        if not self.param_names:
            self.param_names = list(result.params.keys())

        x_row = np.array([float(result.params[k]) for k in self.param_names], dtype=np.float64)
        status = result.status
        err_msg = result.error_message

        # Enforce: never mark non-finite outputs as OK
        if status == RunStatus.OK:
            bad_scalar = any(not np.isfinite(v) for v in result.scalars.values())
            bad_field = any(not np.all(np.isfinite(v)) for v in result.fields.values())
            if bad_scalar or bad_field:
                status = RunStatus.FAILED
                msg = "Non-finite output detected in OK result."
                err_msg = f"{err_msg}; {msg}" if err_msg else msg

        for k in result.scalars:
            if k not in self._scalar_keys:
                self._scalar_keys.append(k)

        for k, arr in result.fields.items():
            if k not in self._field_shapes:
                self._field_shapes[k] = arr.shape
            elif self._field_shapes[k] != arr.shape:
                raise ValueError(
                    f"Field {k!r} shape mismatch: expected {self._field_shapes[k]}, got {arr.shape}"
                )

        self._inputs.append(x_row)
        self._scalar_rows.append(dict(result.scalars))
        self._field_rows.append({k: v.copy() for k, v in result.fields.items()})
        self.statuses.append(status)
        self.config_hashes.append(result.config_hash)
        self.runtimes_s.append(float(result.runtime_s))
        self.error_messages.append(err_msg)
        self.metadata.append(dict(result.metadata))

    @classmethod
    def from_results(
        cls,
        results: Sequence[EvalResult],
        param_names: Sequence[str] | None = None,
    ) -> StudyDataset:
        """Build a ``StudyDataset`` from a sequence of ``EvalResult`` objects."""
        ds = cls(param_names=param_names)
        for res in results:
            ds.add(res)
        return ds

    def get_valid_scalars(self, name: str) -> tuple[np.ndarray, np.ndarray]:
        """Return ``(X_ok, y_ok)`` for scalar ``name``, filtering to OK & finite rows."""
        mask = self.ok_mask()
        y = self.scalars[name]
        mask = mask & np.isfinite(y)
        return self.X[mask], y[mask]

    def get_valid_fields(self, name: str) -> tuple[np.ndarray, np.ndarray]:
        """Return ``(X_ok, F_ok)`` for field ``name``, filtering to OK & finite rows."""
        mask = self.ok_mask()
        f = self.fields[name]
        axes = tuple(range(1, f.ndim))
        finite_mask = np.all(np.isfinite(f), axis=axes) if axes else np.isfinite(f)
        mask = mask & finite_mask
        return self.X[mask], f[mask]

    @staticmethod
    def _resolve_paths(path: str | Path) -> tuple[Path, Path]:
        p = Path(path)
        if p.suffix in (".json", ".npz"):
            stem = p.with_suffix("")
        else:
            stem = p
        return stem.with_suffix(".json"), stem.with_suffix(".npz")

    def save(self, path: str | Path) -> tuple[Path, Path]:
        """Save dataset to paired ``.json`` (metadata) and ``.npz`` (arrays) files."""
        json_path, npz_path = self._resolve_paths(path)
        json_path.parent.mkdir(parents=True, exist_ok=True)

        meta = {
            "param_names": self.param_names,
            "scalar_keys": self._scalar_keys,
            "field_keys": list(self._field_shapes.keys()),
            "field_shapes": {k: list(v) for k, v in self._field_shapes.items()},
            "statuses": [s.value for s in self.statuses],
            "config_hashes": self.config_hashes,
            "runtimes_s": self.runtimes_s,
            "error_messages": self.error_messages,
            "metadata": self.metadata,
        }
        json_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")

        arrays: dict[str, np.ndarray] = {"X": self.X}
        for k, arr in self.scalars.items():
            arrays[f"scalar__{k}"] = arr
        for k, arr in self.fields.items():
            arrays[f"field__{k}"] = arr
        np.savez_compressed(npz_path, **arrays)
        return json_path, npz_path

    @classmethod
    def load(cls, path: str | Path) -> StudyDataset:
        """Load dataset from paired ``.json`` and ``.npz`` files."""
        json_path, npz_path = cls._resolve_paths(path)
        meta = json.loads(json_path.read_text(encoding="utf-8"))
        ds = cls(param_names=meta["param_names"])

        with np.load(npz_path, allow_pickle=False) as data:
            x_mat = data["X"]
            n = x_mat.shape[0]
            scalar_keys: list[str] = meta["scalar_keys"]
            field_keys: list[str] = meta["field_keys"]
            scalars = {k: data[f"scalar__{k}"] for k in scalar_keys}
            fields = {k: data[f"field__{k}"] for k in field_keys}

        for i in range(n):
            params = {
                name: float(x_mat[i, j]) for j, name in enumerate(ds.param_names)
            }
            row_scalars = {
                k: float(scalars[k][i])
                for k in scalar_keys
                if np.isfinite(scalars[k][i]) or RunStatus(meta["statuses"][i]) == RunStatus.OK
            }
            row_fields = {
                k: fields[k][i]
                for k in field_keys
                if np.all(np.isfinite(fields[k][i]))
                or RunStatus(meta["statuses"][i]) == RunStatus.OK
            }
            res = EvalResult(
                params=params,
                config_hash=meta["config_hashes"][i],
                status=RunStatus(meta["statuses"][i]),
                scalars=row_scalars,
                fields=row_fields,
                runtime_s=float(meta["runtimes_s"][i]),
                metadata=meta["metadata"][i],
                error_message=meta["error_messages"][i],
            )
            ds.add(res)
        return ds


def _invoke_evaluator(
    evaluator: Callable[[dict[str, float]], EvalResult],
    params: dict[str, float],
    config_hash: str,
) -> EvalResult:
    """Top-level helper for ProcessPoolExecutor so exceptions are caught cleanly."""
    t0 = time.perf_counter()
    try:
        res = evaluator(params)
        if not res.config_hash:
            res.config_hash = config_hash
        if res.runtime_s == 0.0:
            res.runtime_s = time.perf_counter() - t0
        return res
    except Exception as exc:  # noqa: BLE001
        return EvalResult(
            params=params,
            config_hash=config_hash,
            status=RunStatus.FAILED,
            runtime_s=time.perf_counter() - t0,
            error_message=f"{type(exc).__name__}: {exc}",
        )


class StudyRunner:
    """Resumable parallel runner for UQ parameter studies."""

    def __init__(
        self,
        evaluator: Callable[[dict[str, float]], EvalResult],
        checkpoint_path: str | Path | None = None,
        max_workers: int | None = None,
        retry_failed: bool = False,
    ) -> None:
        self.evaluator = evaluator
        self.checkpoint_path = Path(checkpoint_path) if checkpoint_path is not None else None
        self.max_workers = max_workers
        self.retry_failed = retry_failed

    def run(
        self,
        samples: np.ndarray | Sequence[dict[str, float]],
        space: ParameterSpace | None = None,
        dataset: StudyDataset | None = None,
    ) -> StudyDataset:
        """Evaluate samples in parallel, resuming from checkpoint if available."""
        if dataset is None:
            if self.checkpoint_path is not None:
                json_path, npz_path = StudyDataset._resolve_paths(self.checkpoint_path)
                if json_path.exists() and npz_path.exists():
                    dataset = StudyDataset.load(self.checkpoint_path)
                else:
                    dataset = StudyDataset(
                        param_names=space.all_names if space is not None else None
                    )
            else:
                dataset = StudyDataset(
                    param_names=space.all_names if space is not None else None
                )

        param_dicts: list[dict[str, float]] = []
        if isinstance(samples, np.ndarray):
            if space is None:
                raise ValueError("ParameterSpace is required when samples is an ndarray.")
            for row in samples:
                param_dicts.append(space.to_dict(row))
        else:
            for item in samples:
                if isinstance(item, dict):
                    param_dicts.append({str(k): float(v) for k, v in item.items()})
                else:
                    if space is None:
                        raise ValueError("ParameterSpace is required for array-like rows.")
                    param_dicts.append(space.to_dict(item))

        done_hashes = dataset.completed_hashes(include_failed=not self.retry_failed)
        pending: list[tuple[dict[str, float], str]] = []
        seen_in_batch: set[str] = set()
        for p in param_dicts:
            h = compute_config_hash(p)
            if h in done_hashes or h in seen_in_batch:
                continue
            seen_in_batch.add(h)
            pending.append((p, h))

        if pending:
            if self.max_workers == 1:
                for p, h in pending:
                    dataset.add(_invoke_evaluator(self.evaluator, p, h))
            else:
                with concurrent.futures.ProcessPoolExecutor(
                    max_workers=self.max_workers
                ) as executor:
                    futures = [
                        executor.submit(_invoke_evaluator, self.evaluator, p, h)
                        for p, h in pending
                    ]
                    for fut in futures:
                        dataset.add(fut.result())

        if self.checkpoint_path is not None:
            dataset.save(self.checkpoint_path)

        return dataset
