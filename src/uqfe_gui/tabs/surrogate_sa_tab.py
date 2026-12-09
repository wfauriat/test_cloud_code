"""Tab 3: Surrogate Modeling, Validation, Real-Time Explorer & Sensitivity Analysis."""

from __future__ import annotations

from typing import Any

import numpy as np
from matplotlib.patches import Circle
from matplotlib.tri import Triangulation
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QScrollArea,
    QSlider,
    QSpinBox,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from ufe.mesh import Mesh, generate_dfg_mesh
from uqfe_adapter.model import get_fe_mass_matrix, get_fe_uv_mass_matrix
from uqfe_gui.canvas import MplCanvas
from uqfe_gui.state import WorkbenchState
from uqfe_gui.workers import FunctionWorker, TaskManager
from uqkit.dataset import StudyDataset
from uqkit.sensitivity import (
    FieldSobolResult,
    MorrisResult,
    SobolResult,
    field_sobol_maps,
    morris_analysis,
    sobol_indices,
)
from uqkit.space import Parameter, ParameterSpace
from uqkit.surrogates import (
    CVMetrics,
    FieldSurrogate,
    GaussianProcessSurrogate,
    PCESurrogate,
    cross_validate_surrogate,
    filter_valid_rows,
    nrmse,
    predictive_coverage,
    q2_score,
    rmse,
)

_SLIDER_STEPS = 1000


class SurrogateSensitivityTab(QWidget):
    """Surrogate fitting, K-fold CV, real-time explorer, and Sobol/Morris SA."""

    def __init__(
        self,
        state: WorkbenchState,
        tasks: TaskManager,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.state = state
        self.tasks = tasks
        self._fit_worker: FunctionWorker | None = None
        self._sa_worker: FunctionWorker | None = None

        self._mesh_cache: dict[str, Mesh] = {}
        self._tri_cache: dict[str, Triangulation] = {}
        self._slider_rows: list[tuple[str, float, float, QSlider, QLabel]] = []
        self._last_field_sobol: FieldSobolResult | None = None

        self._build_ui()

        self.state.dataset_updated.connect(self._on_dataset_updated)
        self.state.space_updated.connect(self._on_space_updated)
        self.state.surrogate_updated.connect(self._on_surrogate_updated)

        if self.state.parameter_space is not None:
            self._rebuild_sliders(self.state.parameter_space)
        if self.state.dataset is not None:
            self._populate_targets(self.state.dataset)

    # ------------------------------------------------------------------
    # UI Construction
    # ------------------------------------------------------------------
    def _build_ui(self) -> None:
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(8, 8, 8, 8)
        root_layout.setSpacing(8)

        main_splitter = QSplitter(Qt.Orientation.Horizontal, self)
        root_layout.addWidget(main_splitter, stretch=1)

        # Left column: Controls + CV Table + Real-Time Explorer Sliders
        left_panel = QWidget(self)
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(8)

        left_layout.addWidget(self._build_surrogate_group())
        left_layout.addWidget(self._build_cv_table_group())
        left_layout.addWidget(self._build_explorer_group(), stretch=1)
        left_layout.addWidget(self._build_sa_controls_group())

        main_splitter.addWidget(left_panel)

        # Right column: Tabbed plots (Validation, Real-Time 2D Field, Sensitivity)
        self.plot_tabs = QTabWidget(self)

        self.cv_canvas = MplCanvas(self, figsize=(7.5, 4.5))
        self.plot_tabs.addTab(self.cv_canvas, "CV Parity && Learning Curve")

        self.field_canvas = MplCanvas(self, figsize=(7.5, 4.5))
        self.plot_tabs.addTab(self.field_canvas, "Real-Time 2D Field Explorer")

        sa_tab_widget = QWidget(self)
        sa_tab_layout = QVBoxLayout(sa_tab_widget)
        sa_tab_layout.setContentsMargins(4, 4, 4, 4)
        self.field_sobol_ctrl_row = QHBoxLayout()
        self.field_sobol_ctrl_row.addWidget(QLabel("Field Sobol Metric:", sa_tab_widget))
        self.combo_field_sobol_kind = QComboBox(sa_tab_widget)
        self.combo_field_sobol_kind.addItems(["ST (Total)", "S1 (First-Order)"])
        self.combo_field_sobol_kind.currentIndexChanged.connect(
            self._replot_field_sobol_if_available
        )
        self.field_sobol_ctrl_row.addWidget(self.combo_field_sobol_kind)
        self.field_sobol_ctrl_row.addStretch(1)
        sa_tab_layout.addLayout(self.field_sobol_ctrl_row)

        self.sa_canvas = MplCanvas(sa_tab_widget, figsize=(7.5, 5.0))
        sa_tab_layout.addWidget(self.sa_canvas, stretch=1)
        self.plot_tabs.addTab(sa_tab_widget, "Sensitivity Analysis")

        main_splitter.addWidget(self.plot_tabs)
        main_splitter.setStretchFactor(0, 2)
        main_splitter.setStretchFactor(1, 3)

    def _build_surrogate_group(self) -> QGroupBox:
        box = QGroupBox("Surrogate Modeling && Cross-Validation", self)
        layout = QVBoxLayout(box)
        form = QFormLayout()

        self.combo_target = QComboBox(box)
        self.combo_target.currentIndexChanged.connect(self._on_target_changed)
        form.addRow("Target Output:", self.combo_target)

        self.combo_surr_type = QComboBox(box)
        self.combo_surr_type.addItems(
            [
                "GP",
                "PCE",
                "FieldSurrogate (WeightedPOD + GP)",
                "FieldSurrogate (WeightedPOD + PCE)",
            ]
        )
        self.combo_surr_type.currentIndexChanged.connect(self._on_surr_type_changed)
        form.addRow("Surrogate Type:", self.combo_surr_type)

        self.combo_kernel = QComboBox(box)
        self.combo_kernel.addItems(["matern52", "matern32", "rbf"])
        form.addRow("GP Kernel:", self.combo_kernel)

        self.spin_pce_degree = QSpinBox(box)
        self.spin_pce_degree.setRange(1, 5)
        self.spin_pce_degree.setValue(3)
        form.addRow("PCE Degree (1..5):", self.spin_pce_degree)

        self.spin_cv_folds = QSpinBox(box)
        self.spin_cv_folds.setRange(2, 20)
        self.spin_cv_folds.setValue(5)
        form.addRow("K-Fold CV Splits:", self.spin_cv_folds)

        layout.addLayout(form)

        self.btn_fit_cv = QPushButton("Fit && Cross-Validate", box)
        self.btn_fit_cv.setStyleSheet("font-weight: bold;")
        self.btn_fit_cv.clicked.connect(self._launch_fit_cv)
        layout.addWidget(self.btn_fit_cv)

        self.fit_progress = QProgressBar(box)
        self.fit_progress.setRange(0, 100)
        self.fit_progress.setValue(0)
        self.fit_status_label = QLabel("Load a dataset to fit surrogates.", box)
        layout.addWidget(self.fit_progress)
        layout.addWidget(self.fit_status_label)
        return box

    def _build_cv_table_group(self) -> QGroupBox:
        box = QGroupBox("Cross-Validation Metrics", self)
        layout = QVBoxLayout(box)
        self.cv_table = QTableWidget(1, 6, box)
        self.cv_table.setHorizontalHeaderLabels(
            ["Q²", "RMSE", "NRMSE", "90% Cov", "95% Cov", "Valid / Total"]
        )
        self.cv_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.cv_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.cv_table.setMaximumHeight(76)
        layout.addWidget(self.cv_table)
        return box

    def _build_explorer_group(self) -> QGroupBox:
        box = QGroupBox("Real-Time Surrogate Explorer", self)
        layout = QVBoxLayout(box)

        scroll = QScrollArea(box)
        scroll.setWidgetResizable(True)
        self.sliders_container = QWidget(scroll)
        self.sliders_layout = QFormLayout(self.sliders_container)
        scroll.setWidget(self.sliders_container)
        layout.addWidget(scroll, stretch=1)

        self.explorer_readout = QLabel("Prediction: (fit a surrogate first)", box)
        self.explorer_readout.setWordWrap(True)
        self.explorer_readout.setStyleSheet("font-weight: bold; padding: 4px;")
        layout.addWidget(self.explorer_readout)
        return box

    def _build_sa_controls_group(self) -> QGroupBox:
        box = QGroupBox("Sensitivity Analysis (Sobol && Morris)", self)
        layout = QVBoxLayout(box)
        form = QFormLayout()

        self.spin_n_sobol = QSpinBox(box)
        self.spin_n_sobol.setRange(32, 8192)
        self.spin_n_sobol.setSingleStep(128)
        self.spin_n_sobol.setValue(512)
        form.addRow("N_sobol:", self.spin_n_sobol)

        self.spin_n_boot = QSpinBox(box)
        self.spin_n_boot.setRange(0, 2000)
        self.spin_n_boot.setSingleStep(50)
        self.spin_n_boot.setValue(200)
        form.addRow("Bootstrap Resamples:", self.spin_n_boot)

        layout.addLayout(form)

        self.btn_run_sa = QPushButton("Run Sobol && Morris", box)
        self.btn_run_sa.setStyleSheet("font-weight: bold;")
        self.btn_run_sa.clicked.connect(self._launch_sa)
        layout.addWidget(self.btn_run_sa)
        return box

    # ------------------------------------------------------------------
    # State Signal Handlers
    # ------------------------------------------------------------------
    def _on_dataset_updated(self, ds: StudyDataset) -> None:
        self._populate_targets(ds)
        if self.state.parameter_space is None and ds.param_names:
            inferred = self._infer_space_from_dataset(ds)
            self._rebuild_sliders(inferred)

    def _on_space_updated(self, space: ParameterSpace) -> None:
        self._rebuild_sliders(space)

    def _on_surrogate_updated(self, name: str, _surrogate: Any) -> None:
        self._evaluate_sliders()
        if name.startswith("field:"):
            self.fit_status_label.setText(f"Registered field surrogate: {name[6:]}")
        else:
            self.fit_status_label.setText(f"Registered scalar surrogate: {name}")

    def _populate_targets(self, ds: StudyDataset) -> None:
        self.combo_target.blockSignals(True)
        self.combo_target.clear()
        for sk in ds.scalars:
            self.combo_target.addItem(sk, ("scalar", sk))
        for fk in ds.fields:
            self.combo_target.addItem(f"[field] {fk}", ("field", fk))
        self.combo_target.blockSignals(False)
        if self.combo_target.count() > 0:
            self._on_target_changed()
            self.fit_status_label.setText(
                f"Dataset ready ({len(ds)} runs). Select target & click Fit."
            )

    def _on_target_changed(self) -> None:
        data = self.combo_target.currentData()
        if not data:
            return
        kind, _ = data
        if kind == "field":
            if not self.combo_surr_type.currentText().startswith("FieldSurrogate"):
                self.combo_surr_type.setCurrentText("FieldSurrogate (WeightedPOD + GP)")
        else:
            if self.combo_surr_type.currentText().startswith("FieldSurrogate"):
                self.combo_surr_type.setCurrentText("GP")
        self._on_surr_type_changed()
        self._evaluate_sliders()

    def _on_surr_type_changed(self) -> None:
        txt = self.combo_surr_type.currentText()
        is_gp = "GP" in txt
        is_pce = "PCE" in txt
        self.combo_kernel.setEnabled(is_gp)
        self.spin_pce_degree.setEnabled(is_pce)

    # ------------------------------------------------------------------
    # Parameter Sliders & Real-Time Evaluation
    # ------------------------------------------------------------------
    @staticmethod
    def _infer_space_from_dataset(ds: StudyDataset) -> ParameterSpace:
        x_mat = ds.X
        params: list[Parameter] = []
        for j, name in enumerate(ds.param_names):
            col = x_mat[:, j] if x_mat.shape[0] > 0 else np.array([0.0, 1.0])
            finite = col[np.isfinite(col)]
            lo = float(np.min(finite)) if finite.size > 0 else 0.0
            hi = float(np.max(finite)) if finite.size > 0 else 1.0
            if hi <= lo:
                lo -= 1e-4
                hi += 1e-4
            params.append(Parameter(name=name, distribution="uniform", params=(lo, hi)))
        return ParameterSpace(params)

    def _get_effective_space(self) -> ParameterSpace | None:
        if self.state.parameter_space is not None:
            return self.state.parameter_space
        if self.state.dataset is not None and self.state.dataset.param_names:
            return self._infer_space_from_dataset(self.state.dataset)
        return None

    def _rebuild_sliders(self, space: ParameterSpace) -> None:
        while self.sliders_layout.rowCount() > 0:
            self.sliders_layout.removeRow(0)
        self._slider_rows.clear()

        for p in space.active_parameters:
            lo, hi = p.bounds
            if not np.isfinite(lo) or not np.isfinite(hi):
                if p.distribution == "normal":
                    m, s = p._dist_params["mean"], p._dist_params["std"]
                    lo, hi = m - 3.0 * s, m + 3.0 * s
                elif p.distribution == "lognormal":
                    mu, sig = p._dist_params["mu"], p._dist_params["sigma"]
                    lo, hi = float(np.exp(mu - 3.0 * sig)), float(np.exp(mu + 3.0 * sig))
                else:
                    lo, hi = 0.0, 1.0

            row_widget = QWidget(self.sliders_container)
            row_layout = QHBoxLayout(row_widget)
            row_layout.setContentsMargins(0, 0, 0, 0)

            slider = QSlider(Qt.Orientation.Horizontal, row_widget)
            slider.setRange(0, _SLIDER_STEPS)
            default_val = float(p.default) if p.default is not None else 0.5 * (lo + hi)
            frac = float(np.clip((default_val - lo) / max(hi - lo, 1e-15), 0.0, 1.0))
            slider.setValue(int(round(frac * _SLIDER_STEPS)))

            val_label = QLabel(f"{default_val:.4g}", row_widget)
            val_label.setMinimumWidth(68)
            val_label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

            slider.valueChanged.connect(self._on_slider_moved)

            row_layout.addWidget(slider, stretch=1)
            row_layout.addWidget(val_label)
            self.sliders_layout.addRow(f"{p.name}:", row_widget)
            self._slider_rows.append((p.name, lo, hi, slider, val_label))

    def _on_slider_moved(self) -> None:
        for _, lo, hi, slider, lbl in self._slider_rows:
            val = lo + (slider.value() / _SLIDER_STEPS) * (hi - lo)
            lbl.setText(f"{val:.4g}")
        self._evaluate_sliders()

    def _current_slider_vector(self) -> np.ndarray | None:
        if not self._slider_rows:
            return None
        return np.array(
            [lo + (s.value() / _SLIDER_STEPS) * (hi - lo) for _, lo, hi, s, _ in self._slider_rows],
            dtype=np.float64,
        )

    def _evaluate_sliders(self) -> None:
        x_vec = self._current_slider_vector()
        if x_vec is None:
            return

        data = self.combo_target.currentData()
        target_kind, target_name = data if data else ("scalar", "")

        # Scalar readout
        scalar_surr = self.state.scalar_surrogates.get(target_name)
        if scalar_surr is None and self.state.scalar_surrogates:
            first_key = next(iter(self.state.scalar_surrogates))
            scalar_surr = self.state.scalar_surrogates[first_key]
            scalar_label = first_key
        else:
            scalar_label = target_name

        lines: list[str] = []
        if scalar_surr is not None:
            try:
                mean, std = scalar_surr.predict(x_vec[None, :], return_std=True)
                m_val = float(np.asarray(mean).ravel()[0])
                s_val = float(np.asarray(std).ravel()[0])
                ci95 = 1.96 * s_val
                lines.append(f"{scalar_label} = {m_val:.5g} ± {ci95:.4g} (95% CI)")
            except Exception:  # noqa: BLE001
                pass

        # Field 2D evaluation
        field_surr = (
            self.state.field_surrogates.get(target_name)
            if target_kind == "field"
            else None
        )
        if field_surr is None and self.state.field_surrogates:
            first_fkey = next(iter(self.state.field_surrogates))
            field_surr = self.state.field_surrogates[first_fkey]
            field_label = first_fkey
        else:
            field_label = target_name

        if field_surr is not None:
            try:
                f_mean, f_std = field_surr.predict(x_vec[None, :], return_std=True)
                f_vals = np.asarray(f_mean, dtype=np.float64).ravel()
                s_vals = np.asarray(f_std, dtype=np.float64).ravel()
                lines.append(
                    f"Field [{field_label}]: min={np.min(f_vals):.4g}, "
                    f"max={np.max(f_vals):.4g}, mean std={np.mean(s_vals):.4g}"
                )
                self._plot_2d_field(f_vals, title=f"Predicted {field_label}")
            except Exception:  # noqa: BLE001
                pass

        if lines:
            self.explorer_readout.setText("\n".join(lines))
        else:
            self.explorer_readout.setText("Prediction: (fit a surrogate first)")

    # ------------------------------------------------------------------
    # Mesh & 2D Field Plotting Helpers
    # ------------------------------------------------------------------
    def _resolve_mesh_for_dof(self, n_dof: int) -> Mesh | None:
        preferred = self.state.dataset_level or "campaign"
        candidates = [preferred, *[lvl for lvl in ("coarse", "campaign", "fine") if lvl != preferred]]
        for lvl in candidates:
            mesh = self._mesh_cache.get(lvl)
            if mesh is None:
                try:
                    mesh = generate_dfg_mesh(level=lvl)
                    self._mesh_cache[lvl] = mesh
                except Exception:  # noqa: BLE001
                    continue
            if n_dof in (mesh.n_p2_nodes, mesh.n_p1_nodes, 2 * mesh.n_p2_nodes):
                return mesh
        return None

    def _get_triangulation(self, mesh: Mesh) -> Triangulation:
        key = f"{mesh.n_p1_nodes}_{mesh.n_triangles}"
        tri = self._tri_cache.get(key)
        if tri is None:
            pts = mesh.nodes[: mesh.n_p1_nodes]
            tri = Triangulation(pts[:, 0], pts[:, 1], mesh.triangles[:, :3])
            self._tri_cache[key] = tri
        return tri

    def _plot_2d_field(self, field_vec: np.ndarray, *, title: str) -> None:
        n_dof = field_vec.shape[0]
        mesh = self._resolve_mesh_for_dof(n_dof)
        if mesh is None:
            return
        tri = self._get_triangulation(mesh)

        if n_dof == 2 * mesh.n_p2_nodes:
            u_p1 = field_vec[: mesh.n_p1_nodes]
            v_p1 = field_vec[mesh.n_p2_nodes : mesh.n_p2_nodes + mesh.n_p1_nodes]
            node_vals = np.hypot(u_p1, v_p1)
        else:
            node_vals = field_vec[: mesh.n_p1_nodes]

        self.field_canvas.clear()
        ax = self.field_canvas.figure.add_subplot(111)
        tpc = ax.tripcolor(tri, node_vals, shading="gouraud", cmap="viridis")
        self.field_canvas.figure.colorbar(tpc, ax=ax, shrink=0.85)
        ax.add_patch(Circle((0.2, 0.2), 0.05, facecolor="white", edgecolor="black", lw=0.8))
        ax.set_aspect("equal")
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_title(title)
        self.field_canvas.draw()

    # ------------------------------------------------------------------
    # Fit & Cross-Validate
    # ------------------------------------------------------------------
    @staticmethod
    def _align_x_to_space(
        ds: StudyDataset,
        x_mat: np.ndarray,
        space: ParameterSpace,
    ) -> np.ndarray:
        if not ds.param_names or list(ds.param_names) == space.names:
            return x_mat
        name_to_idx = {n: i for i, n in enumerate(ds.param_names)}
        cols = [name_to_idx[n] for n in space.names if n in name_to_idx]
        if len(cols) != space.dim:
            return x_mat
        return x_mat[:, cols]

    def _launch_fit_cv(self) -> None:
        if self._fit_worker is not None:
            return
        ds = self.state.dataset
        if ds is None or len(ds) == 0:
            QMessageBox.information(self, "Fit Surrogate", "Load or run a dataset first.")
            return
        space = self._get_effective_space()
        if space is None or space.dim == 0:
            QMessageBox.warning(self, "Fit Surrogate", "ParameterSpace has no active dimensions.")
            return

        data = self.combo_target.currentData()
        if not data:
            return
        target_kind, target_name = data
        surr_label = self.combo_surr_type.currentText()
        kernel = self.combo_kernel.currentText()
        degree = int(self.spin_pce_degree.value())
        k_folds = int(self.spin_cv_folds.value())
        level = self.state.dataset_level or "campaign"

        self.btn_fit_cv.setEnabled(False)
        self.fit_progress.setValue(0)
        self.fit_status_label.setText(f"Fitting {surr_label} for {target_name}...")

        def _fit_task(progress_cb: Any = None, cancel_check: Any = None) -> dict[str, Any]:
            x_raw = self._align_x_to_space(ds, ds.X, space)

            if target_kind == "scalar":
                y_raw = ds.scalars[target_name]
                x_ok, y_ok, _ = filter_valid_rows(x_raw, y_raw, statuses=ds.statuses)
                n_ok = x_ok.shape[0]
                if n_ok < 4:
                    raise ValueError(f"Need at least 4 valid OK rows, got {n_ok}.")
                folds = min(k_folds, n_ok)

                def _factory() -> Any:
                    if "PCE" in surr_label:
                        return PCESurrogate(degree=degree, space=space)
                    return GaussianProcessSurrogate(kernel=kernel)  # type: ignore[arg-type]

                if progress_cb:
                    progress_cb(20, "Running K-fold CV...")
                cv = cross_validate_surrogate(_factory, x_ok, y_ok, n_splits=folds)

                if progress_cb:
                    progress_cb(55, "Computing learning curve...")
                min_n = max(space.dim + 2, 4)
                sizes = sorted(
                    {
                        min(n_ok, max(min_n, int(round(frac * n_ok))))
                        for frac in (0.3, 0.5, 0.7, 0.85, 1.0)
                    }
                )
                lc_n: list[int] = []
                lc_q2: list[float] = []
                for sz in sizes:
                    if cancel_check and cancel_check():
                        break
                    if sz == n_ok:
                        lc_n.append(sz)
                        lc_q2.append(cv.q2)
                    else:
                        sub_cv = cross_validate_surrogate(
                            _factory, x_ok[:sz], y_ok[:sz], n_splits=min(folds, sz)
                        )
                        lc_n.append(sz)
                        lc_q2.append(sub_cv.q2)

                if progress_cb:
                    progress_cb(85, "Fitting final surrogate...")
                model = _factory().fit(x_ok, y_ok)
                return {
                    "kind": "scalar",
                    "name": target_name,
                    "model": model,
                    "cv": cv,
                    "y_true": y_ok,
                    "lc_n": lc_n,
                    "lc_q2": lc_q2,
                }

            # Field surrogate path
            f_raw = ds.fields[target_name]
            x_ok, f_ok, n_skipped = filter_valid_rows(x_raw, f_raw, statuses=ds.statuses)
            n_ok, n_dof = f_ok.shape
            if n_ok < 4:
                raise ValueError(f"Need at least 4 valid OK field rows, got {n_ok}.")
            folds = min(k_folds, n_ok)

            mesh = self._resolve_mesh_for_dof(n_dof)
            w_mat = None
            if mesh is not None:
                if n_dof == mesh.n_p2_nodes:
                    w_mat = get_fe_mass_matrix(
                        level=mesh.metadata.get("level", level)
                        if isinstance(mesh.metadata, dict)
                        else level
                    )
                elif n_dof == 2 * mesh.n_p2_nodes:
                    w_mat = get_fe_uv_mass_matrix(
                        level=mesh.metadata.get("level", level)
                        if isinstance(mesh.metadata, dict)
                        else level
                    )

            base_kind = "pce" if "PCE" in surr_label else "gp"
            base_kwargs: dict[str, Any] = (
                {"degree": degree, "space": space}
                if base_kind == "pce"
                else {"kernel": kernel}
            )

            def _field_factory() -> FieldSurrogate:
                return FieldSurrogate(
                    surrogate_type=base_kind,  # type: ignore[arg-type]
                    surrogate_kwargs=base_kwargs,
                    weight_matrix=w_mat,
                )

            if progress_cb:
                progress_cb(20, "Running field K-fold CV...")
            rng = np.random.default_rng(42)
            perm = rng.permutation(n_ok)
            fold_indices = np.array_split(perm, folds)
            f_pred = np.empty_like(f_ok)
            f_std = np.empty_like(f_ok)
            for test_idx in fold_indices:
                tr_mask = np.ones(n_ok, dtype=bool)
                tr_mask[test_idx] = False
                m_cv = _field_factory().fit(x_ok[tr_mask], f_ok[tr_mask])
                pm, ps = m_cv.predict(x_ok[test_idx], return_std=True)
                f_pred[test_idx] = pm
                f_std[test_idx] = ps

            cv = CVMetrics(
                q2=q2_score(f_ok, f_pred),
                rmse=rmse(f_ok, f_pred),
                nrmse=nrmse(f_ok, f_pred),
                coverage=predictive_coverage(f_ok, f_pred, f_std, levels=(0.90, 0.95)),
                y_pred=f_pred,
                y_std=f_std,
                n_total=len(ds),
                n_valid=n_ok,
                n_skipped=n_skipped,
            )

            if progress_cb:
                progress_cb(60, "Computing field learning curve...")
            min_n = max(space.dim + 2, 4)
            sizes = sorted(
                {min(n_ok, max(min_n, int(round(frac * n_ok)))) for frac in (0.4, 0.7, 1.0)}
            )
            lc_n = []
            lc_q2 = []
            for sz in sizes:
                if sz == n_ok:
                    lc_n.append(sz)
                    lc_q2.append(cv.q2)
                else:
                    sub_perm = np.arange(sz)
                    sub_folds = np.array_split(sub_perm, min(folds, sz))
                    sp_pred = np.empty_like(f_ok[:sz])
                    for ti in sub_folds:
                        tm = np.ones(sz, dtype=bool)
                        tm[ti] = False
                        sm = _field_factory().fit(x_ok[:sz][tm], f_ok[:sz][tm])
                        sp_pred[ti] = sm.predict(x_ok[:sz][ti], return_std=False)
                    lc_n.append(sz)
                    lc_q2.append(q2_score(f_ok[:sz], sp_pred))

            if progress_cb:
                progress_cb(85, "Fitting final FieldSurrogate...")
            model = _field_factory().fit(x_ok, f_ok)
            return {
                "kind": "field",
                "name": target_name,
                "model": model,
                "cv": cv,
                "y_true": f_ok,
                "lc_n": lc_n,
                "lc_q2": lc_q2,
            }

        def _on_progress(pct: int, msg: str) -> None:
            self.fit_progress.setValue(pct)
            self.fit_status_label.setText(msg)

        def _on_result(res: dict[str, Any]) -> None:
            cv: CVMetrics = res["cv"]
            if res["kind"] == "scalar":
                self.state.register_scalar_surrogate(res["name"], res["model"])
            else:
                self.state.register_field_surrogate(res["name"], res["model"])

            self._update_cv_table(cv)
            self._plot_cv_and_learning_curve(
                res["name"],
                res["y_true"],
                cv,
                res["lc_n"],
                res["lc_q2"],
            )
            self.fit_progress.setValue(100)
            self.fit_status_label.setText(
                f"Fitted {res['name']} (Q²={cv.q2:.4f}, NRMSE={cv.nrmse:.4f})"
            )
            self.state.emit_log(
                f"[Surrogate] Fitted {res['kind']} '{res['name']}': Q²={cv.q2:.4f}, RMSE={cv.rmse:.4g}"
            )

        def _on_error(err: str) -> None:
            self.fit_status_label.setText("Fit failed.")
            self.state.emit_log(f"[Surrogate] Error:\n{err}")
            QMessageBox.critical(self, "Surrogate Fit Error", err)

        def _on_finished() -> None:
            self._fit_worker = None
            self.btn_fit_cv.setEnabled(True)

        self._fit_worker = self.tasks.submit(
            _fit_task,
            name="fit_surrogate_cv",
            pass_progress=True,
            on_progress=_on_progress,
            on_result=_on_result,
            on_error=_on_error,
            on_finished=_on_finished,
        )

    def _update_cv_table(self, cv: CVMetrics) -> None:
        cov90 = cv.coverage.get(0.90, float("nan"))
        cov95 = cv.coverage.get(0.95, float("nan"))
        vals = [
            f"{cv.q2:.4f}",
            f"{cv.rmse:.4g}",
            f"{cv.nrmse:.4f}",
            f"{cov90 * 100:.1f}%" if np.isfinite(cov90) else "N/A",
            f"{cov95 * 100:.1f}%" if np.isfinite(cov95) else "N/A",
            f"{cv.n_valid} / {cv.n_total}",
        ]
        for col, txt in enumerate(vals):
            self.cv_table.setItem(0, col, QTableWidgetItem(txt))

    def _plot_cv_and_learning_curve(
        self,
        name: str,
        y_true: np.ndarray,
        cv: CVMetrics,
        lc_n: list[int],
        lc_q2: list[float],
    ) -> None:
        self.cv_canvas.clear()
        ax1 = self.cv_canvas.figure.add_subplot(121)
        ax2 = self.cv_canvas.figure.add_subplot(122)

        yt = np.asarray(y_true, dtype=np.float64).ravel()
        yp = np.asarray(cv.y_pred, dtype=np.float64).ravel()
        ys = np.asarray(cv.y_std, dtype=np.float64).ravel() if cv.y_std is not None else None

        # Subsample parity points if field has thousands of DOFs
        if yt.size > 800:
            idx = np.linspace(0, yt.size - 1, 800, dtype=int)
            yt_p, yp_p = yt[idx], yp[idx]
            ys_p = ys[idx] if ys is not None else None
        else:
            yt_p, yp_p, ys_p = yt, yp, ys

        if ys_p is not None:
            ax1.errorbar(
                yt_p,
                yp_p,
                yerr=2.0 * ys_p,
                fmt="o",
                markersize=4,
                alpha=0.65,
                elinewidth=0.9,
                capsize=2,
                label="CV ±2σ",
            )
        else:
            ax1.scatter(yt_p, yp_p, s=16, alpha=0.7, label="CV pred")

        lo = float(min(np.min(yt_p), np.min(yp_p)))
        hi = float(max(np.max(yt_p), np.max(yp_p)))
        ax1.plot([lo, hi], [lo, hi], "k--", lw=1.0, label="y = x")
        ax1.set_xlabel(f"True {name}")
        ax1.set_ylabel(f"Predicted {name}")
        ax1.set_title(f"Parity Plot (Q²={cv.q2:.4f})")
        ax1.legend(fontsize=8)
        ax1.grid(alpha=0.25)

        ax2.plot(lc_n, lc_q2, "o-", lw=1.8, color="#1f77b4")
        ax2.set_xlabel("Training Sample Count N")
        ax2.set_ylabel("CV Q²")
        ax2.set_title("Learning Curve (Q² vs N)")
        ax2.set_ylim(min(-0.1, min(lc_q2) - 0.05), 1.03)
        ax2.grid(alpha=0.25)

        self.cv_canvas.draw()
        self.plot_tabs.setCurrentIndex(0)

    # ------------------------------------------------------------------
    # Sensitivity Analysis (Sobol & Morris + Field Sobol Map)
    # ------------------------------------------------------------------
    def _launch_sa(self) -> None:
        if self._sa_worker is not None:
            return
        space = self._get_effective_space()
        if space is None or space.dim == 0:
            QMessageBox.warning(self, "Sensitivity Analysis", "ParameterSpace is required.")
            return

        data = self.combo_target.currentData()
        if not data:
            QMessageBox.information(self, "Sensitivity Analysis", "Select a target output first.")
            return
        target_kind, target_name = data

        if target_kind == "scalar":
            surr = self.state.scalar_surrogates.get(target_name)
            if surr is None:
                QMessageBox.information(
                    self,
                    "Sensitivity Analysis",
                    f"Fit a scalar surrogate for '{target_name}' first.",
                )
                return
        else:
            surr = self.state.field_surrogates.get(target_name)
            if surr is None:
                QMessageBox.information(
                    self,
                    "Sensitivity Analysis",
                    f"Fit a FieldSurrogate for '{target_name}' first.",
                )
                return

        n_sobol = int(self.spin_n_sobol.value())
        n_boot = int(self.spin_n_boot.value())

        self.btn_run_sa.setEnabled(False)
        self.fit_status_label.setText(f"Running Sobol & Morris for {target_name}...")

        def _sa_task() -> dict[str, Any]:
            if target_kind == "scalar":
                sob = sobol_indices(
                    surr, space, n=n_sobol, n_bootstrap=n_boot, nan_policy="omit"
                )
                mor = morris_analysis(surr, space, n_trajectories=30, nan_policy="omit")
                return {"kind": "scalar", "name": target_name, "sobol": sob, "morris": mor}

            f_sob = field_sobol_maps(surr, space, n=n_sobol, nan_policy="omit")

            # Also compute scalar Sobol & Morris on spatial L2-norm for summary
            def _l2_wrapper(x_arr: np.ndarray) -> np.ndarray:
                pred = surr.predict(x_arr, return_std=False)
                return np.linalg.norm(pred, axis=1)

            sob = sobol_indices(
                _l2_wrapper, space, n=min(n_sobol, 512), n_bootstrap=n_boot, nan_policy="omit"
            )
            mor = morris_analysis(_l2_wrapper, space, n_trajectories=25, nan_policy="omit")
            return {
                "kind": "field",
                "name": target_name,
                "field_sobol": f_sob,
                "sobol": sob,
                "morris": mor,
            }

        def _on_result(res: dict[str, Any]) -> None:
            self.state.sensitivity_results[res["name"]] = res
            if res["kind"] == "scalar":
                self._last_field_sobol = None
                self._plot_scalar_sa(res["name"], res["sobol"], res["morris"])
            else:
                self._last_field_sobol = res["field_sobol"]
                self._plot_field_sa(res["name"], res["field_sobol"])
            self.fit_status_label.setText(f"Sensitivity analysis complete for {res['name']}.")
            self.plot_tabs.setCurrentIndex(2)
            self.state.emit_log(f"[SA] Completed Sobol & Morris for {res['name']}")

        def _on_error(err: str) -> None:
            self.fit_status_label.setText("SA failed.")
            self.state.emit_log(f"[SA] Error:\n{err}")
            QMessageBox.critical(self, "Sensitivity Analysis Error", err)

        def _on_finished() -> None:
            self._sa_worker = None
            self.btn_run_sa.setEnabled(True)

        self._sa_worker = self.tasks.submit(
            _sa_task,
            name="run_sobol_morris",
            on_result=_on_result,
            on_error=_on_error,
            on_finished=_on_finished,
        )

    def _plot_scalar_sa(self, name: str, sob: SobolResult, mor: MorrisResult) -> None:
        self.sa_canvas.clear()
        ax1 = self.sa_canvas.figure.add_subplot(121)
        ax2 = self.sa_canvas.figure.add_subplot(122)

        idx = np.arange(len(sob.names))
        width = 0.36
        s1_err = np.vstack([np.maximum(0.0, sob.S1 - sob.S1_ci_low), np.maximum(0.0, sob.S1_ci_high - sob.S1)])
        st_err = np.vstack([np.maximum(0.0, sob.ST - sob.ST_ci_low), np.maximum(0.0, sob.ST_ci_high - sob.ST)])

        ax1.bar(idx - width / 2, sob.S1, width, yerr=s1_err, capsize=3, label="S1 (1st order)")
        ax1.bar(idx + width / 2, sob.ST, width, yerr=st_err, capsize=3, label="ST (Total)")
        ax1.set_xticks(idx)
        ax1.set_xticklabels(sob.names, rotation=20)
        ax1.set_ylabel("Sobol Index")
        ax1.set_title(f"Sobol Indices: {name}")
        ax1.legend(fontsize=8)
        ax1.grid(axis="y", alpha=0.25)

        ax2.scatter(mor.mu_star, mor.sigma, s=60, zorder=3)
        for j, pname in enumerate(mor.names):
            ax2.annotate(pname, (mor.mu_star[j], mor.sigma[j]), xytext=(5, 4), textcoords="offset points", fontsize=8)
        max_val = float(max(np.max(mor.mu_star), np.max(mor.sigma), 1e-12)) * 1.1
        ax2.plot([0.0, max_val], [0.0, max_val], "k--", lw=0.9, label="σ = μ*")
        ax2.set_xlabel("μ* (Mean |EE|)")
        ax2.set_ylabel("σ (Std EE)")
        ax2.set_title(f"Morris Screening: {name}")
        ax2.legend(fontsize=8)
        ax2.grid(alpha=0.25)

        self.sa_canvas.draw()

    def _replot_field_sobol_if_available(self) -> None:
        if self._last_field_sobol is not None:
            data = self.combo_target.currentData()
            name = data[1] if data else "field"
            self._plot_field_sa(name, self._last_field_sobol)

    def _plot_field_sa(self, name: str, f_sob: FieldSobolResult) -> None:
        n_dof = f_sob.S1.shape[1]
        mesh = self._resolve_mesh_for_dof(n_dof)
        if mesh is None:
            return
        tri = self._get_triangulation(mesh)

        use_st = self.combo_field_sobol_kind.currentIndex() == 0
        mat = f_sob.ST if use_st else f_sob.S1
        metric_lbl = "ST" if use_st else "S1"

        d = len(f_sob.names)
        ncols = 2 if d > 1 else 1
        nrows = int(np.ceil(d / ncols))

        self.sa_canvas.clear()
        for i, pname in enumerate(f_sob.names):
            ax = self.sa_canvas.figure.add_subplot(nrows, ncols, i + 1)
            raw = mat[i]
            if n_dof == 2 * mesh.n_p2_nodes:
                vals = 0.5 * (
                    raw[: mesh.n_p1_nodes]
                    + raw[mesh.n_p2_nodes : mesh.n_p2_nodes + mesh.n_p1_nodes]
                )
            else:
                vals = raw[: mesh.n_p1_nodes]
            vals = np.clip(vals, 0.0, 1.0)
            tpc = ax.tripcolor(tri, vals, shading="gouraud", cmap="inferno", vmin=0.0, vmax=1.0)
            self.sa_canvas.figure.colorbar(tpc, ax=ax, shrink=0.8)
            ax.add_patch(Circle((0.2, 0.2), 0.05, facecolor="white", edgecolor="black", lw=0.7))
            ax.set_aspect("equal")
            ax.set_title(f"{name} {metric_lbl}({pname})", fontsize=9)
        self.sa_canvas.draw()
