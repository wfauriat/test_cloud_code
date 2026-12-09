"""Deterministic configuration hashing, run status constants, and checkpoint I/O."""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field, is_dataclass
from enum import StrEnum
from pathlib import Path
from typing import Any

import numpy as np


class RunStatus(StrEnum):
    """Standardized solver termination status codes."""

    OK = "OK"
    DIVERGED = "DIVERGED"
    NON_CONVERGED = "NON_CONVERGED"
    MESH_ERROR = "MESH_ERROR"
    FAILED = "FAILED"


def _canonicalize(obj: Any) -> Any:
    """Recursively convert Python/NumPy/dataclass objects into canonical JSON-safe types."""
    if is_dataclass(obj) and not isinstance(obj, type):
        return _canonicalize(asdict(obj))
    if isinstance(obj, StrEnum):
        return str(obj)
    if isinstance(obj, Path):
        return str(obj)
    if isinstance(obj, dict):
        return {str(k): _canonicalize(v) for k, v in sorted(obj.items(), key=lambda kv: str(kv[0]))}
    if isinstance(obj, (list, tuple)):
        return [_canonicalize(v) for v in obj]
    if isinstance(obj, set):
        return sorted(_canonicalize(v) for v in obj)
    if isinstance(obj, np.ndarray):
        return {
            "__ndarray__": True,
            "dtype": str(obj.dtype),
            "shape": list(obj.shape),
            "data": obj.tolist(),
        }
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        val = float(obj)
        return 0.0 if val == 0.0 else val
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, float):
        return 0.0 if obj == 0.0 else obj
    if isinstance(obj, (str, int, bool)) or obj is None:
        return obj
    if hasattr(obj, "to_dict") and callable(obj.to_dict):
        return _canonicalize(obj.to_dict())
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON-canonicalizable.")


def config_hash(config: Any) -> str:
    """Compute a deterministic SHA-256 hex digest for a config dict or dataclass."""
    canonical = _canonicalize(config)
    payload = json.dumps(canonical, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


@dataclass
class CheckpointData:
    """In-memory representation of an unsteady solver checkpoint."""

    t: float
    step: int
    u: np.ndarray
    v: np.ndarray
    p: np.ndarray
    u_prev: np.ndarray | None
    v_prev: np.ndarray | None
    history: dict[str, list[float]] = field(default_factory=dict)
    config_hash: str = ""
    dt: float | None = None
    status: str = RunStatus.OK
    metadata: dict[str, Any] = field(default_factory=dict)


def _resolve_checkpoint_paths(path: str | Path) -> tuple[Path, Path]:
    """Return (npz_path, json_meta_path) for a given checkpoint path."""
    p = Path(path)
    if p.suffix == ".npz":
        npz_path = p
        json_path = p.with_suffix(".json")
    else:
        npz_path = Path(f"{p}.npz")
        json_path = Path(f"{p}.json")
    return npz_path, json_path


def save_checkpoint(
    path: str | Path,
    checkpoint: CheckpointData | None = None,
    *,
    t: float | None = None,
    step: int | None = None,
    u: np.ndarray | None = None,
    v: np.ndarray | None = None,
    p: np.ndarray | None = None,
    u_prev: np.ndarray | None = None,
    v_prev: np.ndarray | None = None,
    history: dict[str, list[float]] | None = None,
    cfg_hash: str | None = None,
    dt: float | None = None,
    status: str = RunStatus.OK,
    metadata: dict[str, Any] | None = None,
) -> tuple[Path, Path]:
    """Save unsteady solver state to an ``.npz`` archive and companion ``.json`` metadata file."""
    if checkpoint is None:
        if t is None or step is None or u is None or v is None or p is None:
            raise ValueError("Provide either `checkpoint` or all of `t, step, u, v, p`.")
        checkpoint = CheckpointData(
            t=float(t),
            step=int(step),
            u=np.asarray(u, dtype=np.float64),
            v=np.asarray(v, dtype=np.float64),
            p=np.asarray(p, dtype=np.float64),
            u_prev=None if u_prev is None else np.asarray(u_prev, dtype=np.float64),
            v_prev=None if v_prev is None else np.asarray(v_prev, dtype=np.float64),
            history={} if history is None else history,
            config_hash="" if cfg_hash is None else str(cfg_hash),
            dt=dt,
            status=str(status),
            metadata={} if metadata is None else dict(metadata),
        )

    npz_path, json_path = _resolve_checkpoint_paths(path)
    npz_path.parent.mkdir(parents=True, exist_ok=True)

    meta_payload = {
        "t": float(checkpoint.t),
        "step": int(checkpoint.step),
        "config_hash": str(checkpoint.config_hash),
        "dt": None if checkpoint.dt is None else float(checkpoint.dt),
        "status": str(checkpoint.status),
        "has_prev": checkpoint.u_prev is not None and checkpoint.v_prev is not None,
        "history": {
            str(k): [float(x) for x in vals] for k, vals in checkpoint.history.items()
        },
        "metadata": _canonicalize(checkpoint.metadata),
    }
    meta_json = json.dumps(meta_payload, sort_keys=True, indent=2)
    json_path.write_text(meta_json + "\n", encoding="utf-8")

    arrays: dict[str, np.ndarray] = {
        "u": np.asarray(checkpoint.u, dtype=np.float64),
        "v": np.asarray(checkpoint.v, dtype=np.float64),
        "p": np.asarray(checkpoint.p, dtype=np.float64),
        "metadata_json": np.array(meta_json),
    }
    if checkpoint.u_prev is not None and checkpoint.v_prev is not None:
        arrays["u_prev"] = np.asarray(checkpoint.u_prev, dtype=np.float64)
        arrays["v_prev"] = np.asarray(checkpoint.v_prev, dtype=np.float64)

    np.savez(npz_path, **arrays)
    return npz_path, json_path


def load_checkpoint(path: str | Path) -> CheckpointData:
    """Load an unsteady solver checkpoint from ``.npz`` and companion ``.json`` metadata."""
    npz_path, json_path = _resolve_checkpoint_paths(path)
    if not npz_path.exists():
        raise FileNotFoundError(f"Checkpoint archive not found: {npz_path}")

    with np.load(npz_path, allow_pickle=False) as data:
        u = np.array(data["u"], dtype=np.float64)
        v = np.array(data["v"], dtype=np.float64)
        p = np.array(data["p"], dtype=np.float64)
        u_prev = np.array(data["u_prev"], dtype=np.float64) if "u_prev" in data else None
        v_prev = np.array(data["v_prev"], dtype=np.float64) if "v_prev" in data else None
        embedded_meta = str(data["metadata_json"].item()) if "metadata_json" in data else None

    if json_path.exists():
        meta_payload = json.loads(json_path.read_text(encoding="utf-8"))
    elif embedded_meta is not None:
        meta_payload = json.loads(embedded_meta)
    else:
        raise FileNotFoundError(f"Checkpoint metadata not found: {json_path}")

    return CheckpointData(
        t=float(meta_payload["t"]),
        step=int(meta_payload["step"]),
        u=u,
        v=v,
        p=p,
        u_prev=u_prev,
        v_prev=v_prev,
        history={
            str(k): [float(x) for x in vals]
            for k, vals in meta_payload.get("history", {}).items()
        },
        config_hash=str(meta_payload.get("config_hash", "")),
        dt=meta_payload.get("dt"),
        status=str(meta_payload.get("status", RunStatus.OK)),
        metadata=dict(meta_payload.get("metadata", {})),
    )
