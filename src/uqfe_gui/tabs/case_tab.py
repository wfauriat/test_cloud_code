"""Case Studio tab for DFG parametric configuration, mesh preview, and single-case runs."""

from __future__ import annotations

import math
import time
from collections.abc import Callable

import numpy as np
from matplotlib.tri import Triangulation
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPlainTextEdit,
    QProgressBar,
    QPushButton,
    QSpinBox,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)
from scipy import sparse
from scipy.sparse.linalg import splu

from ufe.assembly import (
    FEContext,
    assemble_divergence,
    assemble_mass_p2,
    assemble_stiffness_p2,
    solve_stokes,
)
from ufe.derivatives import DerivativeResult, compute_parametric_derivatives
from ufe.geometry import ObstacleGeometry
from ufe.parametric import ParametricCase, build_validated_mesh, validate_geometry
from ufe.periodic_stats import (
    DEFAULT_CFL_SAFETY,
    _estimate_cfl_safe_dt,
    compute_phase_independent_outputs,
)
from ufe.stability import (
    CriticalReynoldsResult,
    StabilityResult,
    analyze_linear_stability,
    find_critical_reynolds,
)
from ufe.steady import STATUS_OK, SteadyConfig, solve_steady_ns
from ufe.unsteady import (
    P1PointEvaluator,
    _dedup_bc_dofs,
    _eval_bc_values,
    _prepare_bc_operator,
    _solve_with_lifted_bc,
    compute_convection_vector,
)
from uqfe_gui.canvas import MplCanvas
from uqfe_gui.state import FlowSnapshotBundle, WorkbenchState
from uqfe_gui.workers import FunctionWorker, TaskManager


def _run_unsteady_with_snapshots(
    case: ParametricCase,
    *,
    level: str,
    dt: float | None,
    t_end: float,
    t_stats_start: float,
    snapshot_stride: int | None,
    progress_cb: Callable[[int, str], None] | None = None,
    cancel_check: Callable[[], bool] | None = None,
) -> FlowSnapshotBundle:
    """Run BDF2-AB2 unsteady DFG simulation while collecting field snapshots."""
    t0 = time.perf_counter()
    quad_degree = 5
    t_ramp = 0.2
    cfl_safety = DEFAULT_CFL_SAFETY
    cl_rms_threshold = 1e-3

    mres = build_validated_mesh(case, level=level, quad_degree=quad_degree)
    if not mres.ok or mres.mesh is None or mres.geometry is None:
        raise ValueError(f"Mesh validation failed: {mres.error_message}")

    mesh = mres.mesh
    geom = mres.geometry
    dt_eff = float(dt) if dt is not None and dt > 0.0 else _estimate_cfl_safe_dt(
        mesh, case.U_max, cfl_safety
    )

    h_chan = geom.H
    hx, hy = geom.obstacle.bounding_half_extents()
    diam = 2.0 * hy
    u_bar = (2.0 / 3.0) * case.U_max
    force_scale = 2.0 / (u_bar * u_bar * diam)
    vel_limit = 100.0 * case.U_max

    inlet_dofs = mesh.boundary_nodes["inlet"]
    walls_dofs = mesh.boundary_nodes["walls"]
    obs_dofs = mesh.boundary_nodes["obstacle"]
    u_dofs = np.unique(np.concatenate([inlet_dofs, walls_dofs, obs_dofs]))
    v_dofs = u_dofs

    inlet_set = set(inlet_dofs.tolist())
    is_inlet_u = np.array([int(d) in inlet_set for d in u_dofs], dtype=bool)
    asym = case.inflow_asymmetry

    def u_bc_fn(x: np.ndarray, y: np.ndarray, t: float) -> np.ndarray:
        ramp = math.sin(0.5 * math.pi * min(t / t_ramp, 1.0)) if t_ramp > 0.0 else 1.0
        parab = 4.0 * case.U_max * y * (h_chan - y) / (h_chan * h_chan)
        if asym != 0.0:
            parab = parab * (1.0 + asym * (2.0 * y / h_chan - 1.0))
        return np.where(is_inlet_u, ramp * parab, 0.0)

    def v_bc_fn(x: np.ndarray, y: np.ndarray, t: float) -> np.ndarray:
        return np.zeros_like(x)

    n_p2 = mesh.nodes.shape[0]
    n_p1 = mesh.n_p1_nodes
    fe = FEContext.from_mesh(mesh, quad_degree=quad_degree)
    m_mat = assemble_mass_p2(mesh, quad_degree=quad_degree, ctx=fe)
    k_mat = assemble_stiffness_p2(mesh, quad_degree=quad_degree, ctx=fe)
    bx_mat, by_mat = assemble_divergence(mesh, quad_degree=quad_degree, ctx=fe)

    u_arr, v_arr, bc_dofs = _dedup_bc_dofs(n_p2, u_dofs, v_dofs, None)
    obs_arr = np.asarray(obs_dofs, dtype=np.int64)
    chi_obs = np.zeros(n_p2, dtype=np.float64)
    chi_obs[obs_arr] = 1.0
    chi_m = m_mat @ chi_obs
    chi_k = k_mat @ chi_obs
    chi_bx = bx_mat @ chi_obs
    chi_by = by_mat @ chi_obs

    probes = np.array([[geom.cx - hx, geom.cy], [geom.cx + hx, geom.cy]], dtype=np.float64)
    probe_eval = P1PointEvaluator(mesh, probes)

    alpha2 = 1.5 / dt_eff
    a2 = sparse.bmat(
        [
            [alpha2 * m_mat + case.nu * k_mat, None, bx_mat.T],
            [None, alpha2 * m_mat + case.nu * k_mat, by_mat.T],
            [bx_mat, by_mat, None],
        ],
        format="csr",
    )
    a2_bc, a2_cols = _prepare_bc_operator(a2, bc_dofs)
    lu2 = splu(a2_bc.tocsc())
    n_sys = a2_bc.shape[0]

    if t_ramp <= 0.0:
        u, v, p = solve_stokes(
            mesh,
            nu=case.nu,
            fx_func=None,
            fy_func=None,
            u_dofs=u_dofs,
            u_bc=lambda x, y: u_bc_fn(x, y, 0.0),
            v_dofs=v_dofs,
            v_bc=0.0,
            quad_degree=quad_degree,
        )
    else:
        u = np.zeros(n_p2, dtype=np.float64)
        v = np.zeros(n_p2, dtype=np.float64)
        p = np.zeros(n_p1, dtype=np.float64)

    u_prev: np.ndarray | None = None
    v_prev: np.ndarray | None = None
    cx_curr, cy_curr = compute_convection_vector(fe, u, v)
    cx_prev = np.zeros(n_p2, dtype=np.float64)
    cy_prev = np.zeros(n_p2, dtype=np.float64)

    n_steps = max(1, int(round(t_end / dt_eff)))
    if snapshot_stride is None or snapshot_stride <= 0:
        n_post = max(1, int(round(max(t_end - t_stats_start, dt_eff) / dt_eff)))
        stride = max(1, n_post // 60)
    else:
        stride = max(1, int(snapshot_stride))

    alpha1 = 1.0 / dt_eff
    a1 = sparse.bmat(
        [
            [alpha1 * m_mat + case.nu * k_mat, None, bx_mat.T],
            [None, alpha1 * m_mat + case.nu * k_mat, by_mat.T],
            [bx_mat, by_mat, None],
        ],
        format="csr",
    )
    a1_bc, a1_cols = _prepare_bc_operator(a1, bc_dofs)

    history: dict[str, list[float]] = {"t": [], "max_vel": [], "cd": [], "cl": [], "dp": []}
    snap_t: list[float] = []
    snap_u: list[np.ndarray] = []
    snap_v: list[np.ndarray] = []
    snap_p: list[np.ndarray] = []

    t = 0.0
    report_every = max(1, n_steps // 50)

    for step in range(n_steps):
        if cancel_check is not None and cancel_check():
            raise InterruptedError("Unsteady simulation cancelled by user.")

        t_next = t + dt_eff
        u_bc_vals = _eval_bc_values(u_arr, u_bc_fn, mesh.nodes, t_next)
        v_bc_vals = _eval_bc_values(v_arr, v_bc_fn, mesh.nodes, t_next)
        bc_vals = np.concatenate([u_bc_vals, v_bc_vals])

        rhs = np.zeros(n_sys, dtype=np.float64)
        if step == 0:
            rhs[:n_p2] = (1.0 / dt_eff) * (m_mat @ u) - cx_curr
            rhs[n_p2 : 2 * n_p2] = (1.0 / dt_eff) * (m_mat @ v) - cy_curr
            sol = _solve_with_lifted_bc(None, a1_bc, a1_cols, bc_dofs, bc_vals, rhs)
        else:
            assert u_prev is not None and v_prev is not None
            rhs[:n_p2] = (1.0 / dt_eff) * (m_mat @ (2.0 * u - 0.5 * u_prev)) - (
                2.0 * cx_curr - cx_prev
            )
            rhs[n_p2 : 2 * n_p2] = (1.0 / dt_eff) * (m_mat @ (2.0 * v - 0.5 * v_prev)) - (
                2.0 * cy_curr - cy_prev
            )
            sol = _solve_with_lifted_bc(lu2, a2_bc, a2_cols, bc_dofs, bc_vals, rhs)

        u_next = sol[:n_p2]
        v_next = sol[n_p2 : 2 * n_p2]
        p_next = sol[2 * n_p2 : 2 * n_p2 + n_p1]

        if not (
            np.all(np.isfinite(u_next))
            and np.all(np.isfinite(v_next))
            and np.all(np.isfinite(p_next))
        ):
            raise RuntimeError(f"Non-finite state at step {step + 1}, t={t_next:.4f}")

        max_vel = float(max(np.max(np.abs(u_next)), np.max(np.abs(v_next))))
        if max_vel > vel_limit:
            raise RuntimeError(
                f"Velocity exceeded limit ({max_vel:.3e} > {vel_limit:.3e}) at t={t_next:.4f}"
            )

        cx_next, cy_next = compute_convection_vector(fe, u_next, v_next)
        if step == 0:
            du_dt = (u_next - u) / dt_eff
            dv_dt = (v_next - v) / dt_eff
        else:
            assert u_prev is not None and v_prev is not None
            du_dt = (3.0 * u_next - 4.0 * u + u_prev) / (2.0 * dt_eff)
            dv_dt = (3.0 * v_next - 4.0 * v + v_prev) / (2.0 * dt_eff)

        fd = -float(
            chi_m @ du_dt + case.nu * (chi_k @ u_next) + np.sum(cx_next[obs_arr]) + chi_bx @ p_next
        )
        fl = -float(
            chi_m @ dv_dt + case.nu * (chi_k @ v_next) + np.sum(cy_next[obs_arr]) + chi_by @ p_next
        )
        p_probes = probe_eval(p_next)

        history["t"].append(float(t_next))
        history["max_vel"].append(max_vel)
        history["cd"].append(force_scale * fd)
        history["cl"].append(force_scale * fl)
        history["dp"].append(float(p_probes[0] - p_probes[1]))

        if t_next >= t_stats_start - 1e-12 and ((step + 1) % stride == 0 or step == n_steps - 1):
            snap_t.append(float(t_next))
            snap_u.append(u_next.copy())
            snap_v.append(v_next.copy())
            snap_p.append(p_next.copy())

        u_prev, v_prev = u, v
        u, v, p = u_next, v_next, p_next
        cx_prev, cy_prev = cx_curr, cy_curr
        cx_curr, cy_curr = cx_next, cy_next
        t = t_next

        if progress_cb is not None and ((step + 1) % report_every == 0 or step == n_steps - 1):
            pct = int(100.0 * (step + 1) / n_steps)
            progress_cb(pct, f"Unsteady step {step + 1}/{n_steps} (t={t:.3f}s)")

    if not snap_t:
        snap_t.append(float(t))
        snap_u.append(u.copy())
        snap_v.append(v.copy())
        snap_p.append(p.copy())

    u_stack = np.stack(snap_u, axis=0)
    v_stack = np.stack(snap_v, axis=0)
    p_stack = np.stack(snap_p, axis=0)

    outputs = compute_phase_independent_outputs(
        history["t"],
        history["cd"],
        history["cl"],
        history["dp"],
        snap_t,
        u_stack,
        v_stack,
        p_stack,
        D=diam,
        U_bar=u_bar,
        t_start=t_stats_start,
        cl_rms_threshold=cl_rms_threshold,
    )

    fields = outputs.fields_dict()
    fields["u"] = u_stack[-1]
    fields["v"] = v_stack[-1]
    fields["p"] = p_stack[-1]
    fields["speed"] = np.hypot(u_stack[-1], v_stack[-1])

    hist_arrays = {k: np.asarray(val, dtype=np.float64) for k, val in history.items()}
    return FlowSnapshotBundle(
        regime="unsteady",
        level=level,
        params=case.to_dict(),
        mesh=mesh,
        scalars=outputs.scalars_dict(),
        fields=fields,
        history=hist_arrays,
        snapshots_t=np.asarray(snap_t, dtype=np.float64),
        snapshots_u=u_stack,
        snapshots_v=v_stack,
        snapshots_p=p_stack,
        status=STATUS_OK,
        runtime_s=time.perf_counter() - t0,
    )


class CaseStudioTab(QWidget):
    """Tab 1: Parametric DFG case configuration, live mesh preview, and single-case solver."""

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
        self._connect_signals()
        self._update_preview()

    def _build_ui(self) -> None:
        root = QHBoxLayout(self)
        splitter = QSplitter(Qt.Orientation.Horizontal)
        root.addWidget(splitter)

        # Left column: parameter controls & solver actions
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)

        flow_group = QGroupBox("Flow && Regime Parameters")
        flow_form = QFormLayout(flow_group)

        self.u_max_spin = QDoubleSpinBox()
        self.u_max_spin.setRange(0.01, 10.0)
        self.u_max_spin.setDecimals(4)
        self.u_max_spin.setSingleStep(0.05)
        self.u_max_spin.setValue(0.3)

        self.nu_spin = QDoubleSpinBox()
        self.nu_spin.setRange(1e-5, 1.0)
        self.nu_spin.setDecimals(6)
        self.nu_spin.setSingleStep(0.0002)
        self.nu_spin.setValue(0.001)

        self.asym_spin = QDoubleSpinBox()
        self.asym_spin.setRange(-1.0, 1.0)
        self.asym_spin.setDecimals(3)
        self.asym_spin.setSingleStep(0.05)
        self.asym_spin.setValue(0.0)

        self.re_label = QLabel("Re = 20.00")
        self.re_label.setStyleSheet("font-weight: 600;")

        self.level_combo = QComboBox()
        self.level_combo.addItems(["coarse", "campaign", "fine", "verify"])
        self.level_combo.setCurrentText("campaign")

        self.regime_combo = QComboBox()
        self.regime_combo.addItems(["steady", "unsteady"])

        flow_form.addRow("U_max (m/s):", self.u_max_spin)
        flow_form.addRow("nu (m^2/s):", self.nu_spin)
        flow_form.addRow("Inflow asymmetry:", self.asym_spin)
        flow_form.addRow("Reynolds number:", self.re_label)
        flow_form.addRow("Mesh level:", self.level_combo)
        flow_form.addRow("Regime:", self.regime_combo)
        left_layout.addWidget(flow_group)

        geom_group = QGroupBox("Obstacle Geometry")
        geom_form = QFormLayout(geom_group)

        self.cx_spin = QDoubleSpinBox()
        self.cx_spin.setRange(0.05, 2.0)
        self.cx_spin.setDecimals(4)
        self.cx_spin.setSingleStep(0.01)
        self.cx_spin.setValue(0.2)

        self.cy_spin = QDoubleSpinBox()
        self.cy_spin.setRange(0.05, 0.38)
        self.cy_spin.setDecimals(4)
        self.cy_spin.setSingleStep(0.01)
        self.cy_spin.setValue(0.2)

        self.rx_spin = QDoubleSpinBox()
        self.rx_spin.setRange(0.01, 0.15)
        self.rx_spin.setDecimals(4)
        self.rx_spin.setSingleStep(0.005)
        self.rx_spin.setValue(0.05)

        self.ry_spin = QDoubleSpinBox()
        self.ry_spin.setRange(0.01, 0.15)
        self.ry_spin.setDecimals(4)
        self.ry_spin.setSingleStep(0.005)
        self.ry_spin.setValue(0.05)

        self.angle_spin = QDoubleSpinBox()
        self.angle_spin.setRange(-3.1416, 3.1416)
        self.angle_spin.setDecimals(4)
        self.angle_spin.setSingleStep(0.1)
        self.angle_spin.setValue(0.0)

        geom_form.addRow("cx (m):", self.cx_spin)
        geom_form.addRow("cy (m):", self.cy_spin)
        geom_form.addRow("rx (m):", self.rx_spin)
        geom_form.addRow("ry (m):", self.ry_spin)
        geom_form.addRow("angle (rad):", self.angle_spin)
        left_layout.addWidget(geom_group)

        self.unsteady_group = QGroupBox("Unsteady Integration Parameters")
        unsteady_form = QFormLayout(self.unsteady_group)

        self.dt_spin = QDoubleSpinBox()
        self.dt_spin.setRange(0.0, 0.5)
        self.dt_spin.setDecimals(5)
        self.dt_spin.setSingleStep(0.001)
        self.dt_spin.setSpecialValueText("auto (CFL)")
        self.dt_spin.setValue(0.0)

        self.t_end_spin = QDoubleSpinBox()
        self.t_end_spin.setRange(0.1, 50.0)
        self.t_end_spin.setDecimals(2)
        self.t_end_spin.setSingleStep(1.0)
        self.t_end_spin.setValue(8.0)

        self.t_stats_spin = QDoubleSpinBox()
        self.t_stats_spin.setRange(0.0, 49.0)
        self.t_stats_spin.setDecimals(2)
        self.t_stats_spin.setSingleStep(0.5)
        self.t_stats_spin.setValue(5.0)

        self.stride_spin = QSpinBox()
        self.stride_spin.setRange(0, 1000)
        self.stride_spin.setSpecialValueText("auto")
        self.stride_spin.setValue(0)

        unsteady_form.addRow("dt (s):", self.dt_spin)
        unsteady_form.addRow("t_end (s):", self.t_end_spin)
        unsteady_form.addRow("t_stats_start (s):", self.t_stats_spin)
        unsteady_form.addRow("snapshot_stride:", self.stride_spin)
        self.unsteady_group.setEnabled(False)
        left_layout.addWidget(self.unsteady_group)

        # Action buttons
        btn_row1 = QHBoxLayout()
        self.run_btn = QPushButton("Run Single Case")
        self.run_btn.setObjectName("primaryButton")
        self.deriv_btn = QPushButton("Parametric Derivatives")
        btn_row1.addWidget(self.run_btn)
        btn_row1.addWidget(self.deriv_btn)
        left_layout.addLayout(btn_row1)

        btn_row2 = QHBoxLayout()
        self.stab_btn = QPushButton("Linear Stability")
        self.rec_btn = QPushButton("Find Critical Re_c")
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.setEnabled(False)
        btn_row2.addWidget(self.stab_btn)
        btn_row2.addWidget(self.rec_btn)
        btn_row2.addWidget(self.cancel_btn)
        left_layout.addLayout(btn_row2)

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        left_layout.addWidget(self.progress_bar)
        left_layout.addStretch(1)

        # Right column: live mesh preview + QoI / sensitivity / stability readouts
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)

        preview_group = QGroupBox("Live Geometry Validity && Coarse Mesh Preview")
        preview_layout = QVBoxLayout(preview_group)
        self.mesh_status_label = QLabel("Validating geometry...")
        self.mesh_status_label.setWordWrap(True)
        self.preview_canvas = MplCanvas(figsize=(6.0, 3.2), with_toolbar=True)
        preview_layout.addWidget(self.mesh_status_label)
        preview_layout.addWidget(self.preview_canvas, stretch=1)
        right_layout.addWidget(preview_group, stretch=3)

        results_group = QGroupBox("Solver Readout && Sensitivity / Stability Results")
        results_layout = QVBoxLayout(results_group)
        self.results_text = QPlainTextEdit()
        self.results_text.setReadOnly(True)
        self.results_text.setMaximumHeight(140)
        self.sens_table = QTableWidget(0, 3)
        self.sens_table.setHorizontalHeaderLabels(["Quantity", "Value / d/d(nu)", "d/d(U_max) / Info"])
        self.sens_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        results_layout.addWidget(self.results_text)
        results_layout.addWidget(self.sens_table, stretch=1)
        right_layout.addWidget(results_group, stretch=2)

        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        splitter.setSizes([360, 720])

    def _connect_signals(self) -> None:
        for spin in (
            self.u_max_spin,
            self.nu_spin,
            self.asym_spin,
            self.cx_spin,
            self.cy_spin,
            self.rx_spin,
            self.ry_spin,
            self.angle_spin,
        ):
            spin.valueChanged.connect(self._on_param_changed)

        self.regime_combo.currentTextChanged.connect(self._on_regime_changed)
        self.run_btn.clicked.connect(self._on_run_case)
        self.deriv_btn.clicked.connect(self._on_run_derivatives)
        self.stab_btn.clicked.connect(self._on_run_stability)
        self.rec_btn.clicked.connect(self._on_run_critical_re)
        self.cancel_btn.clicked.connect(self._on_cancel)

    def _current_case(self) -> ParametricCase:
        return ParametricCase(
            U_max=float(self.u_max_spin.value()),
            nu=float(self.nu_spin.value()),
            inflow_asymmetry=float(self.asym_spin.value()),
            cx=float(self.cx_spin.value()),
            cy=float(self.cy_spin.value()),
            rx=float(self.rx_spin.value()),
            ry=float(self.ry_spin.value()),
            angle=float(self.angle_spin.value()),
        )

    def _on_regime_changed(self, regime: str) -> None:
        self.unsteady_group.setEnabled(regime == "unsteady")

    def _on_param_changed(self) -> None:
        self._update_preview()

    def _update_preview(self) -> None:
        case = self._current_case()
        re_val = case.reynolds_number()
        self.re_label.setText(f"Re = {re_val:.2f}")

        ok, err = validate_geometry(case)
        self.preview_canvas.clear()
        ax = self.preview_canvas.figure.add_subplot(111)

        if not ok:
            self.mesh_status_label.setText(f"MESH_ERROR: {err}")
            self.mesh_status_label.setStyleSheet("color: #c62828; font-weight: 600;")
            ax.text(
                0.5,
                0.5,
                f"Invalid Geometry\n{err}",
                ha="center",
                va="center",
                transform=ax.transAxes,
                color="#c62828",
            )
            ax.set_axis_off()
            self.preview_canvas.draw()
            return

        mres = build_validated_mesh(case, level="coarse")
        if not mres.ok or mres.mesh is None:
            self.mesh_status_label.setText(
                f"MESH_ERROR: {mres.error_message} (min_detJ={mres.min_det_j:.3e})"
            )
            self.mesh_status_label.setStyleSheet("color: #c62828; font-weight: 600;")
            ax.set_axis_off()
            self.preview_canvas.draw()
            return

        mesh = mres.mesh
        self.mesh_status_label.setText(
            f"OK | min_detJ = {mres.min_det_j:.3e} | "
            f"coarse: {mesh.n_triangles} tris, {mesh.n_p2_nodes} P2 nodes"
        )
        self.mesh_status_label.setStyleSheet("color: #2e7d32; font-weight: 600;")

        n_p1 = mesh.n_p1_nodes
        tri = Triangulation(mesh.nodes[:n_p1, 0], mesh.nodes[:n_p1, 1], mesh.triangles[:, :3])
        ax.triplot(tri, color="#5c6bc0", linewidth=0.55, alpha=0.8)

        obs = ObstacleGeometry(
            cx=case.cx, cy=case.cy, rx=case.rx, ry=case.ry, angle=case.angle
        )
        theta = np.linspace(0.0, 2.0 * math.pi, 128)
        bpts = obs.boundary_point(theta)
        ax.fill(bpts[:, 0], bpts[:, 1], facecolor="#37474f", edgecolor="#111111", linewidth=1.2)

        hx, hy = obs.bounding_half_extents()
        x_pad = max(0.12, 3.0 * hx)
        y_pad = max(0.10, 2.8 * hy)
        ax.set_xlim(max(0.0, case.cx - x_pad), min(case.L, case.cx + 1.6 * x_pad))
        ax.set_ylim(max(0.0, case.cy - y_pad), min(case.H, case.cy + y_pad))
        ax.set_aspect("equal")
        ax.set_xlabel("x (m)")
        ax.set_ylabel("y (m)")
        ax.set_title("Coarse Mesh Preview (Zoomed Around Obstacle)")
        self.preview_canvas.draw()

    def _set_busy(self, busy: bool, msg: str = "") -> None:
        for btn in (self.run_btn, self.deriv_btn, self.stab_btn, self.rec_btn):
            btn.setEnabled(not busy)
        self.cancel_btn.setEnabled(busy)
        if not busy:
            self._active_worker = None
        if msg:
            self.state.emit_status(msg)

    def _on_cancel(self) -> None:
        if self._active_worker is not None:
            self._active_worker.cancel()
            self.state.emit_log("[CaseStudio] Cancellation requested.")
            self.state.emit_status("Cancelling task...")

    def _on_worker_progress(self, pct: int, msg: str) -> None:
        self.progress_bar.setValue(max(0, min(100, pct)))
        if msg:
            self.state.emit_status(msg)

    def _on_worker_error(self, err_tb: str) -> None:
        self.results_text.setPlainText(err_tb)
        self.state.emit_log(f"[CaseStudio] Error:\n{err_tb.splitlines()[-1] if err_tb else 'Unknown'}")
        self.state.emit_status("Case task failed.")

    def _on_run_case(self) -> None:
        case = self._current_case()
        level = self.level_combo.currentText()
        regime = self.regime_combo.currentText()
        dt_val = float(self.dt_spin.value())
        dt = dt_val if dt_val > 0.0 else None
        t_end = float(self.t_end_spin.value())
        t_stats = float(self.t_stats_spin.value())
        stride_val = int(self.stride_spin.value())
        stride = stride_val if stride_val > 0 else None

        self.progress_bar.setValue(0)
        self._set_busy(True, f"Running {regime} case ({level})...")
        self.state.emit_log(
            f"[CaseStudio] Starting {regime} solve: level={level}, Re={case.reynolds_number():.2f}"
        )

        def _task(
            progress_cb: Callable[[int, str], None],
            cancel_check: Callable[[], bool],
        ) -> FlowSnapshotBundle:
            if regime == "steady":
                progress_cb(10, "Generating validated mesh...")
                mres = build_validated_mesh(case, level=level)
                if not mres.ok or mres.mesh is None or mres.geometry is None:
                    raise ValueError(f"Mesh validation failed: {mres.error_message}")
                if cancel_check():
                    raise InterruptedError("Cancelled.")
                progress_cb(30, f"Solving steady NS ({level})...")
                cont = 3 if case.reynolds_number() > 45.0 else None
                cfg = SteadyConfig(
                    nu=case.nu,
                    u_max=case.U_max,
                    inflow_asymmetry=case.inflow_asymmetry,
                    continuation_steps=cont,
                )
                res = solve_steady_ns(
                    mres.mesh, config=cfg, geometry=mres.geometry, extract_qois=True
                )
                progress_cb(100, "Steady solve complete.")
                scalars = dict(res.qois)
                scalars["residual_norm"] = float(res.residual_norm)
                scalars["iterations"] = float(res.iterations)
                fields = {
                    "u": res.u,
                    "v": res.v,
                    "p": res.p,
                    "speed": np.hypot(res.u, res.v),
                }
                return FlowSnapshotBundle(
                    regime="steady",
                    level=level,
                    params=case.to_dict(),
                    mesh=mres.mesh,
                    scalars=scalars,
                    fields=fields,
                    status=res.status,
                    runtime_s=res.runtime_s,
                )

            return _run_unsteady_with_snapshots(
                case,
                level=level,
                dt=dt,
                t_end=t_end,
                t_stats_start=t_stats,
                snapshot_stride=stride,
                progress_cb=progress_cb,
                cancel_check=cancel_check,
            )

        self._active_worker = self.tasks.submit(
            _task,
            name=f"run_{regime}",
            pass_progress=True,
            on_result=self._on_case_result,
            on_error=self._on_worker_error,
            on_progress=self._on_worker_progress,
            on_finished=lambda: self._set_busy(False),
        )

    def _on_case_result(self, bundle: FlowSnapshotBundle) -> None:
        self.progress_bar.setValue(100)
        self.state.set_flow(bundle)

        lines = [
            f"Status: {bundle.status} | Regime: {bundle.regime} | Level: {bundle.level} | "
            f"Runtime: {bundle.runtime_s:.2f}s"
        ]
        for k, v in bundle.scalars.items():
            lines.append(f"  {k}: {v:.6g}")
        self.results_text.setPlainText("\n".join(lines))

        self.sens_table.setRowCount(len(bundle.scalars))
        self.sens_table.setHorizontalHeaderLabels(["QoI", "Value", "Units / Note"])
        for row, (k, v) in enumerate(bundle.scalars.items()):
            self.sens_table.setItem(row, 0, QTableWidgetItem(k))
            self.sens_table.setItem(row, 1, QTableWidgetItem(f"{v:.6g}"))
            self.sens_table.setItem(row, 2, QTableWidgetItem(bundle.regime))

        self.state.emit_log(
            f"[CaseStudio] {bundle.regime} run finished ({bundle.status}) in {bundle.runtime_s:.2f}s"
        )
        self.state.emit_status(f"{bundle.regime.capitalize()} run complete ({bundle.status}).")

    def _on_run_derivatives(self) -> None:
        case = self._current_case()
        level = self.level_combo.currentText()
        self.progress_bar.setValue(0)
        self._set_busy(True, f"Computing parametric derivatives ({level})...")

        def _task(
            progress_cb: Callable[[int, str], None],
            cancel_check: Callable[[], bool],
        ) -> tuple[DerivativeResult, FlowSnapshotBundle]:
            progress_cb(15, "Building mesh & steady base flow...")
            mres = build_validated_mesh(case, level=level)
            if not mres.ok or mres.mesh is None or mres.geometry is None:
                raise ValueError(f"Mesh validation failed: {mres.error_message}")
            if cancel_check():
                raise InterruptedError("Cancelled.")

            cont = 3 if case.reynolds_number() > 45.0 else None
            res = solve_steady_ns(
                mres.mesh,
                config=SteadyConfig(
                    nu=case.nu,
                    u_max=case.U_max,
                    inflow_asymmetry=case.inflow_asymmetry,
                    continuation_steps=cont,
                ),
                geometry=mres.geometry,
                extract_qois=True,
            )
            if res.status != STATUS_OK:
                raise RuntimeError(f"Steady base flow failed with status {res.status}")
            if cancel_check():
                raise InterruptedError("Cancelled.")

            progress_cb(65, "Solving implicit sensitivities...")
            deriv = compute_parametric_derivatives(
                mres.mesh,
                res.u,
                res.v,
                res.p,
                nu=case.nu,
                u_max=case.U_max,
                inflow_asymmetry=case.inflow_asymmetry,
                geometry=mres.geometry,
            )
            progress_cb(100, "Derivatives complete.")
            bundle = FlowSnapshotBundle(
                regime="steady",
                level=level,
                params=case.to_dict(),
                mesh=mres.mesh,
                scalars=dict(res.qois),
                fields={
                    "u": res.u,
                    "v": res.v,
                    "p": res.p,
                    "speed": np.hypot(res.u, res.v),
                },
                status=res.status,
                runtime_s=res.runtime_s,
            )
            return deriv, bundle

        self._active_worker = self.tasks.submit(
            _task,
            name="parametric_derivatives",
            pass_progress=True,
            on_result=self._on_derivatives_result,
            on_error=self._on_worker_error,
            on_progress=self._on_worker_progress,
            on_finished=lambda: self._set_busy(False),
        )

    def _on_derivatives_result(self, payload: tuple[DerivativeResult, FlowSnapshotBundle]) -> None:
        deriv, bundle = payload
        self.progress_bar.setValue(100)
        self.state.set_flow(bundle)

        qoi_names = ["F_D", "F_L", "C_D", "C_L", "Delta_p"]
        self.sens_table.setRowCount(len(qoi_names))
        self.sens_table.setHorizontalHeaderLabels(["QoI", "d(QoI)/d(nu)", "d(QoI)/d(U_max)"])
        lines = ["Exact Implicit Parametric Sensitivities:"]
        for row, name in enumerate(qoi_names):
            d_nu = deriv.qoi_derivs["nu"][name]
            d_u = deriv.qoi_derivs["u_max"][name]
            self.sens_table.setItem(row, 0, QTableWidgetItem(name))
            self.sens_table.setItem(row, 1, QTableWidgetItem(f"{d_nu:.6e}"))
            self.sens_table.setItem(row, 2, QTableWidgetItem(f"{d_u:.6e}"))
            lines.append(f"  {name}: d/dnu = {d_nu:.6e}, d/dU_max = {d_u:.6e}")
        self.results_text.setPlainText("\n".join(lines))
        self.state.emit_log("[CaseStudio] Parametric derivatives computed.")
        self.state.emit_status("Parametric derivatives complete.")

    def _on_run_stability(self) -> None:
        case = self._current_case()
        level = self.level_combo.currentText()
        self.progress_bar.setValue(0)
        self._set_busy(True, f"Running linear stability ({level})...")

        def _task(
            progress_cb: Callable[[int, str], None],
            cancel_check: Callable[[], bool],
        ) -> StabilityResult:
            progress_cb(15, "Solving steady base flow...")
            mres = build_validated_mesh(case, level=level)
            if not mres.ok or mres.mesh is None or mres.geometry is None:
                raise ValueError(f"Mesh validation failed: {mres.error_message}")
            if cancel_check():
                raise InterruptedError("Cancelled.")

            cont = 3 if case.reynolds_number() > 45.0 else None
            res = solve_steady_ns(
                mres.mesh,
                config=SteadyConfig(
                    nu=case.nu,
                    u_max=case.U_max,
                    inflow_asymmetry=case.inflow_asymmetry,
                    continuation_steps=cont,
                ),
                geometry=mres.geometry,
                extract_qois=False,
            )
            if res.status != STATUS_OK:
                raise RuntimeError(f"Steady base flow failed with status {res.status}")
            if cancel_check():
                raise InterruptedError("Cancelled.")

            progress_cb(60, "Computing leading eigenvalues (ARPACK)...")
            stab = analyze_linear_stability(
                mres.mesh,
                res.u,
                res.v,
                res.p,
                nu=case.nu,
                u_max=case.U_max,
                inflow_asymmetry=case.inflow_asymmetry,
                geometry=mres.geometry,
            )
            progress_cb(100, "Linear stability complete.")
            return stab

        self._active_worker = self.tasks.submit(
            _task,
            name="linear_stability",
            pass_progress=True,
            on_result=self._on_stability_result,
            on_error=self._on_worker_error,
            on_progress=self._on_worker_progress,
            on_finished=lambda: self._set_busy(False),
        )

    def _on_stability_result(self, stab: StabilityResult) -> None:
        self.progress_bar.setValue(100)
        regime_str = "STABLE" if stab.is_stable else "UNSTABLE (Hopf supercritical)"
        lines = [
            f"Linear Stability: {regime_str}",
            f"  Leading eigenvalue: {stab.leading_eigenvalue.real:.6e} + {stab.leading_eigenvalue.imag:.6e}j",
            f"  Growth rate sigma:  {stab.growth_rate:.6e}",
            f"  Frequency omega:    {stab.frequency_rad:.6f} rad/s",
            f"  Strouhal St:        {stab.strouhal:.6f}",
        ]
        self.results_text.setPlainText("\n".join(lines))

        self.sens_table.setRowCount(len(stab.eigenvalues))
        self.sens_table.setHorizontalHeaderLabels(["Mode", "Re(lambda)", "Im(lambda)"])
        for row, lam in enumerate(stab.eigenvalues):
            self.sens_table.setItem(row, 0, QTableWidgetItem(f"lambda_{row}"))
            self.sens_table.setItem(row, 1, QTableWidgetItem(f"{lam.real:.6e}"))
            self.sens_table.setItem(row, 2, QTableWidgetItem(f"{lam.imag:.6e}"))

        self.state.emit_log(
            f"[CaseStudio] Linear stability: {regime_str}, sigma={stab.growth_rate:.4e}"
        )
        self.state.emit_status("Linear stability complete.")

    def _on_run_critical_re(self) -> None:
        case = self._current_case()
        level = self.level_combo.currentText()
        self.progress_bar.setValue(0)
        self._set_busy(True, f"Finding critical Reynolds Re_c ({level})...")

        def _task(
            progress_cb: Callable[[int, str], None],
            cancel_check: Callable[[], bool],
        ) -> CriticalReynoldsResult:
            progress_cb(15, "Generating mesh...")
            mres = build_validated_mesh(case, level=level)
            if not mres.ok or mres.mesh is None or mres.geometry is None:
                raise ValueError(f"Mesh validation failed: {mres.error_message}")
            if cancel_check():
                raise InterruptedError("Cancelled.")
            progress_cb(30, "Bracketing & root-finding Hopf bifurcation...")
            rec = find_critical_reynolds(
                mres.mesh,
                u_max=case.U_max,
                inflow_asymmetry=case.inflow_asymmetry,
                geometry=mres.geometry,
            )
            progress_cb(100, "Critical Reynolds found.")
            return rec

        self._active_worker = self.tasks.submit(
            _task,
            name="critical_reynolds",
            pass_progress=True,
            on_result=self._on_critical_re_result,
            on_error=self._on_worker_error,
            on_progress=self._on_worker_progress,
            on_finished=lambda: self._set_busy(False),
        )

    def _on_critical_re_result(self, rec: CriticalReynoldsResult) -> None:
        self.progress_bar.setValue(100)
        lines = [
            f"Critical Reynolds Re_c = {rec.re_critical:.4f}",
            f"  nu_critical  = {rec.nu_critical:.6e}",
            f"  St_critical  = {rec.st_critical:.6f}",
            f"  omega_c      = {rec.omega_critical:.6f} rad/s",
            f"  growth_rate  = {rec.growth_rate:.3e}",
            f"  evaluations  = {rec.evaluations}",
        ]
        self.results_text.setPlainText("\n".join(lines))
        self.sens_table.setRowCount(4)
        self.sens_table.setHorizontalHeaderLabels(["Metric", "Value", "Note"])
        rows = [
            ("Re_c", f"{rec.re_critical:.4f}", "Hopf onset"),
            ("nu_c", f"{rec.nu_critical:.6e}", "m^2/s"),
            ("St_c", f"{rec.st_critical:.6f}", "Strouhal at onset"),
            ("omega_c", f"{rec.omega_critical:.6f}", "rad/s"),
        ]
        for idx, (k, v, note) in enumerate(rows):
            self.sens_table.setItem(idx, 0, QTableWidgetItem(k))
            self.sens_table.setItem(idx, 1, QTableWidgetItem(v))
            self.sens_table.setItem(idx, 2, QTableWidgetItem(note))

        self.state.emit_log(f"[CaseStudio] Critical Reynolds Re_c = {rec.re_critical:.3f}")
        self.state.emit_status(f"Critical Reynolds Re_c = {rec.re_critical:.3f}")
