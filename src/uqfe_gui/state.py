"""Shared reactive session state for the UQ-FE Qt Workbench."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
from PySide6.QtCore import QObject, Signal

from ufe.mesh import Mesh
from uqkit.dataset import StudyDataset
from uqkit.space import ParameterSpace


@dataclass
class FlowSnapshotBundle:
    """Container for a single steady or unsteady simulation result for visualization."""

    regime: str  # "steady" | "unsteady"
    level: str
    params: dict[str, Any]
    mesh: Mesh
    scalars: dict[str, float] = field(default_factory=dict)
    fields: dict[str, np.ndarray] = field(default_factory=dict)
    history: dict[str, np.ndarray] = field(default_factory=dict)
    snapshots_t: np.ndarray | None = None
    snapshots_u: np.ndarray | None = None  # shape (n_snap, n_p2)
    snapshots_v: np.ndarray | None = None  # shape (n_snap, n_p2)
    snapshots_p: np.ndarray | None = None  # shape (n_snap, n_p1)
    status: str = "OK"
    runtime_s: float = 0.0


class WorkbenchState(QObject):
    """Central session store connecting all 6 workbench tabs via Qt signals."""

    flow_updated = Signal(object)  # FlowSnapshotBundle
    dataset_updated = Signal(object)  # StudyDataset
    space_updated = Signal(object)  # ParameterSpace
    surrogate_updated = Signal(str, object)  # (output_name, fitted_surrogate)
    log_message = Signal(str)
    status_message = Signal(str)

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self.current_flow: FlowSnapshotBundle | None = None
        self.parameter_space: ParameterSpace | None = None
        self.dataset: StudyDataset | None = None
        self.dataset_level: str = "campaign"
        self.dataset_regime: str = "steady"
        self.scalar_surrogates: dict[str, Any] = {}
        self.field_surrogates: dict[str, Any] = {}
        self.sensitivity_results: dict[str, Any] = {}
        self.calibration_result: Any = None
        self.optimization_result: Any = None

    def set_flow(self, bundle: FlowSnapshotBundle) -> None:
        self.current_flow = bundle
        self.flow_updated.emit(bundle)

    def set_space(self, space: ParameterSpace) -> None:
        self.parameter_space = space
        self.space_updated.emit(space)

    def set_dataset(
        self,
        dataset: StudyDataset,
        *,
        level: str | None = None,
        regime: str | None = None,
    ) -> None:
        self.dataset = dataset
        if level is not None:
            self.dataset_level = level
        if regime is not None:
            self.dataset_regime = regime
        self.dataset_updated.emit(dataset)

    def register_scalar_surrogate(self, name: str, surrogate: Any) -> None:
        self.scalar_surrogates[name] = surrogate
        self.surrogate_updated.emit(name, surrogate)

    def register_field_surrogate(self, name: str, surrogate: Any) -> None:
        self.field_surrogates[name] = surrogate
        self.surrogate_updated.emit(f"field:{name}", surrogate)

    def emit_log(self, msg: str) -> None:
        self.log_message.emit(msg)

    def emit_status(self, msg: str) -> None:
        self.status_message.emit(msg)


DEFAULT_SINGLE_RUNS_DIR = Path("runs") / "single_runs"


def save_flow_bundle(path: str | Path, bundle: FlowSnapshotBundle) -> Path:
    """Save a single steady or unsteady ``FlowSnapshotBundle`` to a portable ``.npz`` archive.

    Preserves regime, mesh level, parameters (including geometry), scalars, all 1D fields,
    time histories (``t, cd, cl, dp``), and unsteady snapshot arrays for animation playback.
    """
    out_path = Path(path)
    if out_path.suffix != ".npz":
        out_path = out_path.with_suffix(".npz")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    meta = {
        "regime": bundle.regime,
        "level": bundle.level,
        "params": {k: float(v) if isinstance(v, (int, float, np.floating, np.integer)) else v for k, v in bundle.params.items()},
        "scalars": {k: float(v) for k, v in bundle.scalars.items()},
        "status": bundle.status,
        "runtime_s": float(bundle.runtime_s),
        "geometry": bundle.mesh.metadata.get("geometry", {}) if bundle.mesh.metadata else {},
    }

    arrays: dict[str, Any] = {
        "meta_json": np.array(json.dumps(meta)),
    }
    for k, arr in bundle.fields.items():
        arrays[f"field__{k}"] = np.asarray(arr)
    for k, arr in bundle.history.items():
        arrays[f"hist__{k}"] = np.asarray(arr)
    if bundle.snapshots_t is not None:
        arrays["snapshots_t"] = np.asarray(bundle.snapshots_t)
    if bundle.snapshots_u is not None:
        arrays["snapshots_u"] = np.asarray(bundle.snapshots_u)
    if bundle.snapshots_v is not None:
        arrays["snapshots_v"] = np.asarray(bundle.snapshots_v)
    if bundle.snapshots_p is not None:
        arrays["snapshots_p"] = np.asarray(bundle.snapshots_p)

    np.savez_compressed(out_path, **arrays)
    return out_path


def load_flow_bundle(path: str | Path) -> FlowSnapshotBundle:
    """Load a ``FlowSnapshotBundle`` from a saved ``.npz`` archive."""
    from ufe.geometry import DFGGeometry
    from ufe.mesh import generate_dfg_mesh

    in_path = Path(path)
    with np.load(in_path, allow_pickle=True) as data:
        if "meta_json" in data.files:
            meta = json.loads(str(data["meta_json"].item()))
            regime = str(meta.get("regime", "steady"))
            level = str(meta.get("level", "campaign"))
            params = dict(meta.get("params", {}))
            scalars = {k: float(v) for k, v in meta.get("scalars", {}).items()}
            status = str(meta.get("status", "OK"))
            runtime_s = float(meta.get("runtime_s", 0.0))
            geom_dict = meta.get("geometry") or None
            geom = DFGGeometry(**geom_dict) if geom_dict else None
            mesh = generate_dfg_mesh(level=level, geometry=geom)

            fields = {
                k[len("field__") :]: np.asarray(data[k])
                for k in data.files
                if k.startswith("field__")
            }
            history = {
                k[len("hist__") :]: np.asarray(data[k])
                for k in data.files
                if k.startswith("hist__")
            }
            snaps_t = np.asarray(data["snapshots_t"]) if "snapshots_t" in data.files else None
            snaps_u = np.asarray(data["snapshots_u"]) if "snapshots_u" in data.files else None
            snaps_v = np.asarray(data["snapshots_v"]) if "snapshots_v" in data.files else None
            snaps_p = np.asarray(data["snapshots_p"]) if "snapshots_p" in data.files else None
        else:
            # Backward-compatible loader for plain .npz archives
            level = str(data["level"]) if "level" in data.files else "campaign"
            regime = str(data["regime"]) if "regime" in data.files else "steady"
            params = (
                data["params"].item()
                if "params" in data.files
                else {"U_max": 0.3, "nu": 1e-3}
            )
            scalars = {}
            status = "OK"
            runtime_s = 0.0
            mesh = generate_dfg_mesh(level=level)
            fields = {
                k: np.asarray(data[k])
                for k in data.files
                if k not in ("level", "regime", "params", "scalars", "snapshots_t")
                and isinstance(data[k], np.ndarray)
                and data[k].ndim == 1
            }
            history = {}
            snaps_t = snaps_u = snaps_v = snaps_p = None

    if "speed" not in fields and "u" in fields and "v" in fields:
        fields["speed"] = np.hypot(fields["u"], fields["v"])

    return FlowSnapshotBundle(
        regime=regime,
        level=level,
        params=params,
        mesh=mesh,
        scalars=scalars,
        fields=fields,
        history=history,
        snapshots_t=snaps_t,
        snapshots_u=snaps_u,
        snapshots_v=snaps_v,
        snapshots_p=snaps_p,
        status=status,
        runtime_s=runtime_s,
    )
