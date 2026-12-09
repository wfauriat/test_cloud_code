"""Tab 2: Parameter Space, DoE Campaign Runner, and Dataset Explorer."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QComboBox,
    QFileDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QSpinBox,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from uqfe_adapter.model import SteadyCylinderModel, UnsteadyCylinderModel
from uqfe_gui.state import WorkbenchState
from uqfe_gui.workers import FunctionWorker, TaskManager
from uqkit.dataset import RunStatus, StudyDataset, StudyRunner, compute_config_hash
from uqkit.doe import sample_lhs, sample_mc, sample_morris, sample_sobol
from uqkit.space import DistributionName, Parameter, ParameterRole, ParameterSpace

_DEFAULT_DFG_PRESET: list[tuple[str, DistributionName, float, float, ParameterRole, float]] = [
    ("U_max", "uniform", 0.20, 0.40, "uncertain", 0.30),
    ("nu", "uniform", 8.0e-4, 1.3e-3, "uncertain", 1.0e-3),
    ("cy", "uniform", 0.185, 0.215, "uncertain", 0.20),
    ("rx", "uniform", 0.045, 0.055, "uncertain", 0.05),
]

_DISTRIBUTIONS: tuple[DistributionName, ...] = ("uniform", "normal", "lognormal")
_ROLES: tuple[ParameterRole, ...] = ("uncertain", "design", "calibrated", "fixed")

_STATUS_COLORS: dict[RunStatus, str] = {
    RunStatus.OK: "#d9f2e4",
    RunStatus.FAILED: "#fadbd8",
    RunStatus.DIVERGED: "#fdebd0",
    RunStatus.NON_CONVERGED: "#fcf3cf",
    RunStatus.MESH_ERROR: "#f5cba7",
    RunStatus.TIMEOUT: "#ebdef0",
}


class DoEDatasetTab(QWidget):
    """Parameter Space Editor, DoE & Campaign Runner, and Dataset Import/Export."""

    def __init__(
        self,
        state: WorkbenchState,
        tasks: TaskManager,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.state = state
        self.tasks = tasks
        self._active_worker: FunctionWorker | None = None

        self._build_ui()
        self._load_dfg_preset(apply_to_state=self.state.parameter_space is None)
        self._scan_existing_datasets()

        self.state.dataset_updated.connect(self._on_dataset_updated)
        self.state.space_updated.connect(self._on_space_updated)

        if self.state.dataset is not None:
            self._populate_results_table(self.state.dataset)

    # ------------------------------------------------------------------
    # UI Construction
    # ------------------------------------------------------------------
    def _build_ui(self) -> None:
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(8, 8, 8, 8)
        root_layout.setSpacing(8)

        main_splitter = QSplitter(Qt.Orientation.Vertical, self)
        root_layout.addWidget(main_splitter, stretch=1)

        # Top area: Parameter Space Editor (left) + Campaign Runner & Import/Export (right)
        top_splitter = QSplitter(Qt.Orientation.Horizontal, self)
        main_splitter.addWidget(top_splitter)

        top_splitter.addWidget(self._build_space_group())
        top_splitter.addWidget(self._build_campaign_and_io_widget())
        top_splitter.setStretchFactor(0, 3)
        top_splitter.setStretchFactor(1, 2)

        # Bottom area: Results Table
        main_splitter.addWidget(self._build_results_group())
        main_splitter.setStretchFactor(0, 2)
        main_splitter.setStretchFactor(1, 3)

    def _build_space_group(self) -> QGroupBox:
        box = QGroupBox("Parameter Space Editor", self)
        layout = QVBoxLayout(box)

        self.space_table = QTableWidget(0, 6, box)
        self.space_table.setHorizontalHeaderLabels(
            [
                "Name",
                "Distribution",
                "Param 1 (low/mean/mu)",
                "Param 2 (high/std/sigma)",
                "Role",
                "Default",
            ]
        )
        header = self.space_table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.space_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        layout.addWidget(self.space_table, stretch=1)

        btn_row = QHBoxLayout()
        self.btn_add_param = QPushButton("Add Parameter", box)
        self.btn_remove_param = QPushButton("Remove Selected", box)
        self.btn_reset_dfg = QPushButton("DFG 4-Param Preset", box)
        self.btn_apply_space = QPushButton("Apply Parameter Space", box)
        self.btn_apply_space.setStyleSheet("font-weight: bold;")

        self.btn_add_param.clicked.connect(self._add_empty_param_row)
        self.btn_remove_param.clicked.connect(self._remove_selected_param_row)
        self.btn_reset_dfg.clicked.connect(lambda: self._load_dfg_preset(apply_to_state=True))
        self.btn_apply_space.clicked.connect(self._apply_space_from_table)

        btn_row.addWidget(self.btn_add_param)
        btn_row.addWidget(self.btn_remove_param)
        btn_row.addWidget(self.btn_reset_dfg)
        btn_row.addStretch(1)
        btn_row.addWidget(self.btn_apply_space)
        layout.addLayout(btn_row)

        self.space_info_label = QLabel("Active dimensions: 0", box)
        layout.addWidget(self.space_info_label)
        return box

    def _build_campaign_and_io_widget(self) -> QWidget:
        container = QWidget(self)
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        # --- DoE & Campaign Runner ---
        run_box = QGroupBox("DoE && Campaign Runner", container)
        run_layout = QVBoxLayout(run_box)
        form = QFormLayout()

        self.combo_doe = QComboBox(run_box)
        self.combo_doe.addItems(["Sobol", "LHS", "Monte Carlo", "Morris"])
        form.addRow("Design Method:", self.combo_doe)

        self.spin_n_samples = QSpinBox(run_box)
        self.spin_n_samples.setRange(2, 10000)
        self.spin_n_samples.setValue(32)
        form.addRow("Samples / Traj (N):", self.spin_n_samples)

        self.spin_seed = QSpinBox(run_box)
        self.spin_seed.setRange(0, 999999)
        self.spin_seed.setValue(42)
        form.addRow("Random Seed:", self.spin_seed)

        self.combo_regime = QComboBox(run_box)
        self.combo_regime.addItems(["steady", "unsteady"])
        form.addRow("Regime:", self.combo_regime)

        self.combo_level = QComboBox(run_box)
        self.combo_level.addItems(["coarse", "campaign", "fine"])
        self.combo_level.setCurrentText("campaign")
        form.addRow("Mesh Level:", self.combo_level)

        self.spin_workers = QSpinBox(run_box)
        self.spin_workers.setRange(1, 14)
        self.spin_workers.setValue(4)
        form.addRow("Workers (1..14):", self.spin_workers)

        dir_row = QHBoxLayout()
        self.edit_output_dir = QLineEdit("runs/gui_study", run_box)
        self.btn_browse_dir = QPushButton("Browse...", run_box)
        self.btn_browse_dir.clicked.connect(self._browse_output_dir)
        dir_row.addWidget(self.edit_output_dir, stretch=1)
        dir_row.addWidget(self.btn_browse_dir)
        form.addRow("Output Directory:", dir_row)

        run_layout.addLayout(form)

        ctrl_row = QHBoxLayout()
        self.btn_launch = QPushButton("Launch / Resume Campaign", run_box)
        self.btn_launch.setStyleSheet("font-weight: bold;")
        self.btn_cancel = QPushButton("Cancel", run_box)
        self.btn_cancel.setEnabled(False)
        self.btn_launch.clicked.connect(self._launch_campaign)
        self.btn_cancel.clicked.connect(self._cancel_campaign)
        ctrl_row.addWidget(self.btn_launch, stretch=1)
        ctrl_row.addWidget(self.btn_cancel)
        run_layout.addLayout(ctrl_row)

        self.progress_bar = QProgressBar(run_box)
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_label = QLabel("Idle", run_box)
        run_layout.addWidget(self.progress_bar)
        run_layout.addWidget(self.progress_label)

        layout.addWidget(run_box)

        # --- Import / Export Existing Computations ---
        io_box = QGroupBox("Import / Export Existing Computations", container)
        io_layout = QVBoxLayout(io_box)

        quick_row = QHBoxLayout()
        self.combo_existing = QComboBox(io_box)
        self.btn_refresh_runs = QPushButton("Scan runs/", io_box)
        self.btn_quick_load = QPushButton("Quick Load", io_box)
        self.btn_refresh_runs.clicked.connect(self._scan_existing_datasets)
        self.btn_quick_load.clicked.connect(self._quick_load_selected)
        quick_row.addWidget(self.combo_existing, stretch=1)
        quick_row.addWidget(self.btn_refresh_runs)
        quick_row.addWidget(self.btn_quick_load)
        io_layout.addLayout(quick_row)

        btn_io_row = QHBoxLayout()
        self.btn_import = QPushButton("Import Dataset (.json / .npz)...", io_box)
        self.btn_export = QPushButton("Export CSV / JSON...", io_box)
        self.btn_import.clicked.connect(self._import_dataset_dialog)
        self.btn_export.clicked.connect(self._export_dataset_dialog)
        btn_io_row.addWidget(self.btn_import)
        btn_io_row.addWidget(self.btn_export)
        io_layout.addLayout(btn_io_row)

        layout.addWidget(io_box)
        return container

    def _build_results_group(self) -> QGroupBox:
        box = QGroupBox("Dataset Results", self)
        layout = QVBoxLayout(box)

        self.dataset_summary_label = QLabel("No dataset loaded.", box)
        layout.addWidget(self.dataset_summary_label)

        self.results_table = QTableWidget(0, 0, box)
        self.results_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.results_table.setAlternatingRowColors(True)
        layout.addWidget(self.results_table, stretch=1)
        return box

    # ------------------------------------------------------------------
    # Parameter Space Helpers
    # ------------------------------------------------------------------
    def _insert_param_row(
        self,
        name: str,
        dist: DistributionName,
        p1: float,
        p2: float,
        role: ParameterRole,
        default: float | None = None,
    ) -> None:
        row = self.space_table.rowCount()
        self.space_table.insertRow(row)

        self.space_table.setItem(row, 0, QTableWidgetItem(name))

        combo_dist = QComboBox(self.space_table)
        combo_dist.addItems(list(_DISTRIBUTIONS))
        if dist in _DISTRIBUTIONS:
            combo_dist.setCurrentText(dist)
        self.space_table.setCellWidget(row, 1, combo_dist)

        self.space_table.setItem(row, 2, QTableWidgetItem(f"{p1:g}"))
        self.space_table.setItem(row, 3, QTableWidgetItem(f"{p2:g}"))

        combo_role = QComboBox(self.space_table)
        combo_role.addItems(list(_ROLES))
        if role in _ROLES:
            combo_role.setCurrentText(role)
        self.space_table.setCellWidget(row, 4, combo_role)

        def_val = 0.5 * (p1 + p2) if default is None else default
        self.space_table.setItem(row, 5, QTableWidgetItem(f"{def_val:g}"))

    def _add_empty_param_row(self) -> None:
        idx = self.space_table.rowCount() + 1
        self._insert_param_row(f"p{idx}", "uniform", 0.0, 1.0, "uncertain", 0.5)

    def _remove_selected_param_row(self) -> None:
        rows = sorted({idx.row() for idx in self.space_table.selectedIndexes()}, reverse=True)
        for r in rows:
            self.space_table.removeRow(r)

    def _load_dfg_preset(self, *, apply_to_state: bool = True) -> None:
        self.space_table.setRowCount(0)
        for name, dist, p1, p2, role, default in _DEFAULT_DFG_PRESET:
            self._insert_param_row(name, dist, p1, p2, role, default)
        if apply_to_state:
            self._apply_space_from_table(silent=True)

    def _build_space_from_table(self) -> ParameterSpace:
        params: list[Parameter] = []
        for row in range(self.space_table.rowCount()):
            name_item = self.space_table.item(row, 0)
            p1_item = self.space_table.item(row, 2)
            p2_item = self.space_table.item(row, 3)
            def_item = self.space_table.item(row, 5)
            dist_widget = self.space_table.cellWidget(row, 1)
            role_widget = self.space_table.cellWidget(row, 4)

            name = name_item.text().strip() if name_item else ""
            if not name:
                raise ValueError(f"Row {row + 1}: parameter name cannot be empty.")

            dist: DistributionName = (
                dist_widget.currentText()  # type: ignore[assignment]
                if isinstance(dist_widget, QComboBox)
                else "uniform"
            )
            role: ParameterRole = (
                role_widget.currentText()  # type: ignore[assignment]
                if isinstance(role_widget, QComboBox)
                else "uncertain"
            )
            p1 = float(p1_item.text()) if p1_item and p1_item.text().strip() else 0.0
            p2 = float(p2_item.text()) if p2_item and p2_item.text().strip() else 1.0
            default = (
                float(def_item.text()) if def_item and def_item.text().strip() else None
            )

            params.append(
                Parameter(
                    name=name,
                    distribution=dist,
                    params=(p1, p2),
                    role=role,
                    default=default,
                )
            )
        if not params:
            raise ValueError("Parameter space must contain at least one parameter.")
        return ParameterSpace(params)

    def _apply_space_from_table(self, *, silent: bool = False) -> ParameterSpace | None:
        try:
            space = self._build_space_from_table()
        except Exception as exc:  # noqa: BLE001
            if not silent:
                QMessageBox.warning(self, "Invalid Parameter Space", str(exc))
            return None

        self.state.set_space(space)
        self.space_info_label.setText(
            f"Active dimensions: {space.dim} ({', '.join(space.names)})"
        )
        self.state.emit_log(f"[DoE] Applied parameter space: {space.names}")
        return space

    def _on_space_updated(self, space: ParameterSpace) -> None:
        self.space_info_label.setText(
            f"Active dimensions: {space.dim} ({', '.join(space.names)})"
        )

    def _sync_table_from_space(self, space: ParameterSpace) -> None:
        self.space_table.setRowCount(0)
        for p in space.parameters:
            dp = p._dist_params
            if p.distribution == "uniform":
                p1, p2 = dp["low"], dp["high"]
            elif p.distribution == "normal":
                p1, p2 = dp["mean"], dp["std"]
            elif p.distribution == "lognormal":
                p1, p2 = dp["mu"], dp["sigma"]
            else:
                p1, p2 = dp.get("low", 0.0), dp.get("high", 1.0)
            self._insert_param_row(
                p.name,
                p.distribution if p.distribution in _DISTRIBUTIONS else "uniform",
                p1,
                p2,
                p.role,
                p.default,
            )

    # ------------------------------------------------------------------
    # Campaign Runner
    # ------------------------------------------------------------------
    def _browse_output_dir(self) -> None:
        chosen = QFileDialog.getExistingDirectory(
            self, "Select Campaign Output Directory", self.edit_output_dir.text()
        )
        if chosen:
            self.edit_output_dir.setText(chosen)

    def _launch_campaign(self) -> None:
        if self._active_worker is not None:
            return
        space = self._apply_space_from_table()
        if space is None or space.dim == 0:
            QMessageBox.warning(
                self, "Parameter Space", "At least one non-fixed parameter is required."
            )
            return

        method = self.combo_doe.currentText()
        n_samples = int(self.spin_n_samples.value())
        seed = int(self.spin_seed.value())
        regime = self.combo_regime.currentText()
        level = self.combo_level.currentText()
        max_workers = int(self.spin_workers.value())
        out_dir = Path(self.edit_output_dir.text().strip() or "runs/gui_study")
        checkpoint_path = out_dir / "campaign"

        self.btn_launch.setEnabled(False)
        self.btn_cancel.setEnabled(True)
        self.progress_bar.setValue(0)
        self.progress_label.setText("Generating DoE samples...")

        def _run_task(
            progress_cb: Any = None,
            cancel_check: Any = None,
        ) -> tuple[StudyDataset, str, str]:
            if method == "Sobol":
                x_design = sample_sobol(space, n=n_samples, seed=seed)
            elif method == "LHS":
                x_design = sample_lhs(space, n=n_samples, seed=seed)
            elif method == "Monte Carlo":
                x_design = sample_mc(space, n=n_samples, seed=seed)
            else:
                x_design = sample_morris(space, n_trajectories=n_samples, seed=seed)

            fixed_defaults = {
                p.name: float(p.default)
                for p in space.parameters
                if p.role == "fixed" and p.default is not None
            }
            if regime == "steady":
                evaluator: Any = SteadyCylinderModel(
                    level=level,
                    include_fields=True,
                    fixed_params=fixed_defaults,
                )
            else:
                evaluator = UnsteadyCylinderModel(
                    level=level,
                    include_fields=True,
                    fixed_params=fixed_defaults,
                )

            json_path, npz_path = StudyDataset._resolve_paths(checkpoint_path)
            if json_path.exists() and npz_path.exists():
                ds = StudyDataset.load(checkpoint_path)
            else:
                ds = StudyDataset(param_names=space.all_names)

            param_dicts = [space.to_dict(row) for row in x_design]
            done_hashes = ds.completed_hashes(include_failed=True)
            pending_dicts = [
                p for p in param_dicts if compute_config_hash(p) not in done_hashes
            ]
            total = len(param_dicts)
            already_done = total - len(pending_dicts)

            if progress_cb is not None:
                pct = int(100 * already_done / max(total, 1))
                progress_cb(pct, f"Resuming: {already_done}/{total} cached")

            runner = StudyRunner(
                evaluator=evaluator,
                checkpoint_path=checkpoint_path,
                max_workers=max_workers,
                retry_failed=False,
            )

            batch_size = max(1, max_workers)
            completed = already_done
            for start in range(0, len(pending_dicts), batch_size):
                if cancel_check is not None and cancel_check():
                    break
                batch = pending_dicts[start : start + batch_size]
                ds = runner.run(batch, space=space, dataset=ds)
                completed += len(batch)
                if progress_cb is not None:
                    pct = int(100 * completed / max(total, 1))
                    progress_cb(pct, f"Completed {completed}/{total} simulations")

            return ds, level, regime

        def _on_progress(pct: int, msg: str) -> None:
            self.progress_bar.setValue(pct)
            self.progress_label.setText(msg)

        def _on_result(res: tuple[StudyDataset, str, str]) -> None:
            ds, lvl, reg = res
            self.state.set_dataset(ds, level=lvl, regime=reg)
            self.progress_bar.setValue(100)
            self.progress_label.setText(f"Done ({len(ds)} runs)")
            self.state.emit_log(
                f"[DoE] Campaign finished: {len(ds)} total runs in {checkpoint_path}"
            )
            self._scan_existing_datasets()

        def _on_error(err: str) -> None:
            self.progress_label.setText("Error")
            self.state.emit_log(f"[DoE] Campaign error:\n{err}")
            QMessageBox.critical(self, "Campaign Error", err)

        def _on_finished() -> None:
            self._active_worker = None
            self.btn_launch.setEnabled(True)
            self.btn_cancel.setEnabled(False)

        self._active_worker = self.tasks.submit(
            _run_task,
            name="doe_campaign",
            pass_progress=True,
            on_progress=_on_progress,
            on_result=_on_result,
            on_error=_on_error,
            on_finished=_on_finished,
        )

    def _cancel_campaign(self) -> None:
        if self._active_worker is not None:
            self._active_worker.cancel()
            self.progress_label.setText("Cancelling after current batch...")
            self.btn_cancel.setEnabled(False)

    # ------------------------------------------------------------------
    # Import / Export
    # ------------------------------------------------------------------
    def _scan_existing_datasets(self) -> None:
        current = self.combo_existing.currentText()
        self.combo_existing.clear()
        runs_root = Path("runs")
        if not runs_root.exists():
            return
        candidates: list[str] = []
        for json_file in sorted(runs_root.rglob("*.json")):
            npz_file = json_file.with_suffix(".npz")
            if npz_file.exists():
                candidates.append(str(json_file))
        self.combo_existing.addItems(candidates)
        if current and current in candidates:
            self.combo_existing.setCurrentText(current)

    def _quick_load_selected(self) -> None:
        path = self.combo_existing.currentText().strip()
        if path:
            self._load_dataset_from_path(Path(path))

    def _import_dataset_dialog(self) -> None:
        path_str, _ = QFileDialog.getOpenFileName(
            self,
            "Import StudyDataset",
            "runs",
            "Dataset Files (*.json *.npz);;All Files (*)",
        )
        if path_str:
            self._load_dataset_from_path(Path(path_str))

    def _load_dataset_from_path(self, path: Path) -> None:
        try:
            ds = StudyDataset.load(path)
        except Exception as exc:  # noqa: BLE001
            QMessageBox.critical(self, "Import Error", f"Failed to load {path}:\n{exc}")
            return

        # Infer regime and mesh level
        scalar_keys = set(ds.scalars.keys())
        if "strouhal" in scalar_keys or "cd_mean" in scalar_keys or "unsteady" in str(path):
            regime = "unsteady"
        else:
            regime = "steady"

        level = "campaign"
        if ds.metadata and isinstance(ds.metadata[0], dict) and "level" in ds.metadata[0]:
            level = str(ds.metadata[0]["level"])

        # Keep ParameterSpace aligned if names differ
        if ds.param_names:
            cur_space = self.state.parameter_space
            if cur_space is None or cur_space.all_names != ds.param_names:
                x_mat = ds.X
                params: list[Parameter] = []
                for j, pname in enumerate(ds.param_names):
                    col = x_mat[:, j] if x_mat.shape[0] > 0 else np.array([0.0, 1.0])
                    finite = col[np.isfinite(col)]
                    lo = float(np.min(finite)) if finite.size > 0 else 0.0
                    hi = float(np.max(finite)) if finite.size > 0 else 1.0
                    if hi <= lo:
                        margin = max(abs(lo) * 0.1, 1e-4)
                        lo -= margin
                        hi += margin
                    params.append(
                        Parameter(
                            name=pname,
                            distribution="uniform",
                            params=(lo, hi),
                            role="uncertain",
                            default=0.5 * (lo + hi),
                        )
                    )
                inferred_space = ParameterSpace(params)
                self._sync_table_from_space(inferred_space)
                self.state.set_space(inferred_space)

        self.state.set_dataset(ds, level=level, regime=regime)
        self.state.emit_log(
            f"[DoE] Loaded dataset {path} ({len(ds)} runs, regime={regime}, level={level})"
        )

    def _export_dataset_dialog(self) -> None:
        ds = self.state.dataset
        if ds is None or len(ds) == 0:
            QMessageBox.information(self, "Export Dataset", "No dataset loaded to export.")
            return

        path_str, selected_filter = QFileDialog.getSaveFileName(
            self,
            "Export Dataset",
            "runs/exported_study.csv",
            "CSV Files (*.csv);;StudyDataset JSON+NPZ (*.json)",
        )
        if not path_str:
            return

        out_path = Path(path_str)
        try:
            if out_path.suffix.lower() == ".json" or "JSON" in selected_filter:
                ds.save(out_path)
            else:
                if out_path.suffix.lower() != ".csv":
                    out_path = out_path.with_suffix(".csv")
                out_path.parent.mkdir(parents=True, exist_ok=True)
                scalars = ds.scalars
                scalar_keys = list(scalars.keys())
                headers = [*ds.param_names, "status", "runtime_s", *scalar_keys]
                x_mat = ds.X
                with out_path.open("w", newline="", encoding="utf-8") as fh:
                    writer = csv.writer(fh)
                    writer.writerow(headers)
                    for i in range(len(ds)):
                        row_vals: list[Any] = [float(x_mat[i, j]) for j in range(len(ds.param_names))]
                        row_vals.append(ds.statuses[i].value)
                        row_vals.append(f"{ds.runtimes_s[i]:.4f}")
                        for sk in scalar_keys:
                            v = float(scalars[sk][i])
                            row_vals.append(f"{v:.6g}" if np.isfinite(v) else "nan")
                        writer.writerow(row_vals)
            self.state.emit_log(f"[DoE] Exported dataset to {out_path}")
        except Exception as exc:  # noqa: BLE001
            QMessageBox.critical(self, "Export Error", str(exc))

    # ------------------------------------------------------------------
    # Results Table
    # ------------------------------------------------------------------
    def _on_dataset_updated(self, ds: StudyDataset) -> None:
        self._populate_results_table(ds)

    def _populate_results_table(self, ds: StudyDataset) -> None:
        n = len(ds)
        n_ok = int(np.sum(ds.ok_mask())) if n > 0 else 0
        scalars = ds.scalars
        scalar_keys = list(scalars.keys())
        field_keys = list(ds.fields.keys())
        self.dataset_summary_label.setText(
            f"Runs: {n} ({n_ok} OK, {n - n_ok} non-OK) | "
            f"Regime: {self.state.dataset_regime} | Level: {self.state.dataset_level} | "
            f"Scalars: {len(scalar_keys)} | Fields: {len(field_keys)}"
        )

        headers = ["#", *ds.param_names, "Status", "Runtime (s)", *scalar_keys]
        self.results_table.setRowCount(n)
        self.results_table.setColumnCount(len(headers))
        self.results_table.setHorizontalHeaderLabels(headers)

        x_mat = ds.X
        for i in range(n):
            col_idx = 0
            self.results_table.setItem(i, col_idx, QTableWidgetItem(str(i)))
            col_idx += 1

            for j in range(len(ds.param_names)):
                self.results_table.setItem(
                    i, col_idx, QTableWidgetItem(f"{x_mat[i, j]:.5g}")
                )
                col_idx += 1

            status = ds.statuses[i]
            status_item = QTableWidgetItem(status.value)
            bg_hex = _STATUS_COLORS.get(status)
            if bg_hex:
                status_item.setBackground(QColor(bg_hex))
                status_item.setForeground(QColor("#0f172a"))
            self.results_table.setItem(i, col_idx, status_item)
            col_idx += 1

            self.results_table.setItem(
                i, col_idx, QTableWidgetItem(f"{ds.runtimes_s[i]:.2f}")
            )
            col_idx += 1

            for sk in scalar_keys:
                val = float(scalars[sk][i])
                txt = f"{val:.5g}" if np.isfinite(val) else "NaN"
                self.results_table.setItem(i, col_idx, QTableWidgetItem(txt))
                col_idx += 1

        self.results_table.resizeColumnsToContents()
