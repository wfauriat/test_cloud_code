"""Shared reactive session state for the UQ-FE Qt Workbench."""

from __future__ import annotations

from dataclasses import dataclass, field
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
