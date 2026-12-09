"""Flow Visualizer tab for 2D FE field rendering and unsteady snapshot animation."""

from __future__ import annotations

import math
from typing import Any

import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Polygon
from matplotlib.ticker import MaxNLocator
from matplotlib.tri import Triangulation
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QFileDialog,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QRadioButton,
    QSlider,
    QSplitter,
    QVBoxLayout,
    QWidget,
)

from ufe.geometry import ObstacleGeometry
from ufe.postprocess import VorticityProjector, p2_subtriangles
from uqfe_gui.canvas import MplCanvas
from uqfe_gui.state import (
    DEFAULT_SINGLE_RUNS_DIR,
    FlowSnapshotBundle,
    WorkbenchState,
    load_flow_bundle,
    save_flow_bundle,
)
from uqfe_gui.workers import TaskManager

_PHASE_INDEPENDENT_FIELDS = (
    "u_mean",
    "v_mean",
    "speed_mean",
    "u_rms",
    "v_rms",
    "tke_2d",
    "u_harm1_amp",
    "v_harm1_amp",
    "u_phase0",
    "v_phase0",
    "p_phase0",
)

_INSTANTANEOUS_FIELDS = ("speed", "u", "v", "p", "vorticity")

# Diverging map for vorticity: blue = clockwise (omega < 0), orange = counter-clockwise.
_VORTICITY_CMAP = LinearSegmentedColormap.from_list(
    "vorticity", ["#08306b", "#2171b5", "#9ecae1", "#f1f1f1", "#fdae6b", "#e6550d", "#7f2704"]
)
# Default color range: this percentile of |omega| on the last frame, held fixed during playback.
_VORTICITY_AUTO_PERCENTILE = 95.0


class FlowVisualizerTab(QWidget):
    """Tab 2: 2D FE triangulation flow field viewer and unsteady strip-chart animator."""

    def __init__(
        self,
        state: WorkbenchState,
        tasks: TaskManager,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.state = state
        self.tasks = tasks
        self._bundle: FlowSnapshotBundle | None = None
        self._tri: Triangulation | None = None
        self._tri_p2: Triangulation | None = None
        self._vort_proj: VorticityProjector | None = None
        self._vort_cache: dict[int, np.ndarray] = {}
        self._vort_auto_clip: float | None = None
        self._cursor_lines: list[Any] = []
        self._timer = QTimer(self)
        self._timer.setInterval(90)
        self._timer.timeout.connect(self._on_timer_tick)

        self._build_ui()
        self._connect_signals()

        if self.state.current_flow is not None:
            self._on_flow_updated(self.state.current_flow)

    def _build_ui(self) -> None:
        root = QVBoxLayout(self)

        # Top control bar
        ctrl_group = QGroupBox("Field && Rendering Controls")
        ctrl_layout = QHBoxLayout(ctrl_group)

        ctrl_layout.addWidget(QLabel("Field:"))
        self.field_combo = QComboBox()
        self.field_combo.addItems(["speed", "u", "v", "p"])
        ctrl_layout.addWidget(self.field_combo)

        ctrl_layout.addWidget(QLabel("Plot:"))
        self.render_combo = QComboBox()
        self.render_combo.addItems(["tripcolor", "tricontourf"])
        ctrl_layout.addWidget(self.render_combo)

        ctrl_layout.addWidget(QLabel("ω range ±"))
        self.vort_clip_spin = QDoubleSpinBox()
        self.vort_clip_spin.setRange(0.0, 1.0e5)
        self.vort_clip_spin.setDecimals(1)
        self.vort_clip_spin.setSingleStep(5.0)
        self.vort_clip_spin.setSpecialValueText("auto")
        self.vort_clip_spin.setValue(0.0)
        self.vort_clip_spin.setToolTip(
            "Symmetric color range for vorticity, kept fixed across frames.\n"
            f"'auto' = {_VORTICITY_AUTO_PERCENTILE:g}th percentile of |ω| on the last frame."
        )
        self.vort_clip_spin.setEnabled(False)
        ctrl_layout.addWidget(self.vort_clip_spin)

        self.inst_radio = QRadioButton("Instantaneous (t)")
        self.phase_radio = QRadioButton("Phase-Independent")
        self.inst_radio.setChecked(True)
        ctrl_layout.addWidget(self.inst_radio)
        ctrl_layout.addWidget(self.phase_radio)

        ctrl_layout.addStretch(1)

        self.save_btn = QPushButton("Save Run (.npz)...")
        self.save_btn.setEnabled(False)
        self.load_btn = QPushButton("Load Run (.npz)...")
        self.export_btn = QPushButton("Export PNG...")
        ctrl_layout.addWidget(self.save_btn)
        ctrl_layout.addWidget(self.load_btn)
        ctrl_layout.addWidget(self.export_btn)
        root.addWidget(ctrl_group)

        # Animation bar (for unsteady runs)
        anim_group = QGroupBox("Unsteady Snapshot Playback")
        anim_layout = QHBoxLayout(anim_group)
        self.play_btn = QPushButton("Play")
        self.play_btn.setEnabled(False)
        self.time_slider = QSlider(Qt.Orientation.Horizontal)
        self.time_slider.setRange(0, 0)
        self.time_slider.setEnabled(False)
        self.time_label = QLabel("No unsteady snapshots loaded")
        self.time_label.setMinimumWidth(180)
        anim_layout.addWidget(self.play_btn)
        anim_layout.addWidget(self.time_slider, stretch=1)
        anim_layout.addWidget(self.time_label)
        root.addWidget(anim_group)
        self.anim_group = anim_group

        # Main splitter: 2D field canvas + synchronized strip-chart canvas
        self.splitter = QSplitter(Qt.Orientation.Vertical)
        self.field_canvas = MplCanvas(figsize=(8.0, 4.2), with_toolbar=True)
        self.strip_canvas = MplCanvas(figsize=(8.0, 2.8), with_toolbar=False)
        self.strip_canvas.setVisible(False)
        self.splitter.addWidget(self.field_canvas)
        self.splitter.addWidget(self.strip_canvas)
        self.splitter.setSizes([450, 260])
        root.addWidget(self.splitter, stretch=1)

        self._render_empty()

    def _connect_signals(self) -> None:
        self.state.flow_updated.connect(self._on_flow_updated)
        self.field_combo.currentTextChanged.connect(self._on_field_changed)
        self.render_combo.currentTextChanged.connect(lambda _: self._render_field())
        self.vort_clip_spin.valueChanged.connect(lambda _: self._render_field())
        self.inst_radio.toggled.connect(self._on_mode_toggled)
        self.time_slider.valueChanged.connect(self._on_slider_changed)
        self.play_btn.clicked.connect(self._on_play_pause)
        self.export_btn.clicked.connect(self._on_export_clicked)
        self.save_btn.clicked.connect(self.save_run)
        self.load_btn.clicked.connect(self._on_load_npz)

    def _render_empty(self) -> None:
        self.field_canvas.clear()
        ax = self.field_canvas.figure.add_subplot(111)
        ax.text(
            0.5,
            0.5,
            "Run a steady or unsteady case in Case Studio\n(or load a saved .npz run) to visualize fields.",
            ha="center",
            va="center",
            transform=ax.transAxes,
            color="#607d8b",
            fontsize=11,
        )
        ax.set_axis_off()
        self.field_canvas.draw()

    def _on_flow_updated(self, bundle: FlowSnapshotBundle) -> None:
        self._stop_timer()
        self._bundle = bundle
        self.save_btn.setEnabled(True)
        mesh = bundle.mesh
        n_p1 = mesh.n_p1_nodes
        self._tri = Triangulation(
            mesh.nodes[:n_p1, 0], mesh.nodes[:n_p1, 1], mesh.triangles[:, :3]
        )
        # Full P2 resolution (vertices + edge midpoints) for P2 fields.
        self._tri_p2 = Triangulation(mesh.nodes[:, 0], mesh.nodes[:, 1], p2_subtriangles(mesh))
        self._vort_proj = None
        self._vort_cache = {}
        self._vort_auto_clip = None

        # Populate field selector
        self.field_combo.blockSignals(True)
        self.field_combo.clear()
        has_snaps = (
            bundle.snapshots_t is not None
            and bundle.snapshots_u is not None
            and len(bundle.snapshots_t) > 0
        )
        available: list[str] = []
        has_velocity = "u" in bundle.fields and "v" in bundle.fields
        if has_snaps or bundle.regime == "steady":
            for fname in _INSTANTANEOUS_FIELDS:
                if fname in bundle.fields or has_snaps or (fname == "vorticity" and has_velocity):
                    available.append(fname)
        for fname in _PHASE_INDEPENDENT_FIELDS:
            if fname in bundle.fields and fname not in available:
                available.append(fname)
        for fname in bundle.fields:
            if fname not in available and fname not in ("uv", "uv_mean"):
                available.append(fname)
        self.field_combo.addItems(available or ["speed"])
        self.field_combo.blockSignals(False)

        # Configure animation controls
        n_frames = len(bundle.snapshots_t) if bundle.snapshots_t is not None else 0
        has_anim = n_frames > 1
        self.time_slider.blockSignals(True)
        self.time_slider.setRange(0, max(0, n_frames - 1))
        self.time_slider.setValue(max(0, n_frames - 1))
        self.time_slider.setEnabled(has_anim)
        self.time_slider.blockSignals(False)
        self.play_btn.setEnabled(has_anim)

        has_phase = any(k in bundle.fields for k in _PHASE_INDEPENDENT_FIELDS)
        self.phase_radio.setEnabled(has_phase)
        self.inst_radio.setEnabled(True)
        self.inst_radio.setChecked(True)

        if has_anim and bundle.snapshots_t is not None:
            t_cur = float(bundle.snapshots_t[-1])
            self.time_label.setText(f"t = {t_cur:.3f} s  ({n_frames}/{n_frames})")
        elif bundle.regime == "steady":
            self.time_label.setText("Steady-state field")
        else:
            self.time_label.setText("Single snapshot")

        self._render_strip_chart()
        self._render_field()

    def _on_field_changed(self, field_name: str) -> None:
        if field_name in _PHASE_INDEPENDENT_FIELDS and self.phase_radio.isEnabled():
            self.phase_radio.blockSignals(True)
            self.phase_radio.setChecked(True)
            self.phase_radio.blockSignals(False)
        elif field_name in _INSTANTANEOUS_FIELDS:
            self.inst_radio.blockSignals(True)
            self.inst_radio.setChecked(True)
            self.inst_radio.blockSignals(False)
        self.vort_clip_spin.setEnabled(field_name == "vorticity")
        self._render_field()

    def _on_mode_toggled(self, checked: bool) -> None:
        if self._bundle is None:
            return
        cur = self.field_combo.currentText()
        if not checked and cur in _INSTANTANEOUS_FIELDS:
            # Switched to Phase-Independent
            for cand in ("u_mean", "speed_mean", "tke_2d", "u_harm1_amp"):
                idx = self.field_combo.findText(cand)
                if idx >= 0:
                    self.field_combo.setCurrentIndex(idx)
                    return
        elif checked and cur in _PHASE_INDEPENDENT_FIELDS:
            # Switched to Instantaneous
            for cand in ("speed", "u", "v", "p"):
                idx = self.field_combo.findText(cand)
                if idx >= 0:
                    self.field_combo.setCurrentIndex(idx)
                    return
        self._render_field()

    def _on_slider_changed(self, idx: int) -> None:
        if self._bundle is None or self._bundle.snapshots_t is None:
            return
        n_frames = len(self._bundle.snapshots_t)
        if 0 <= idx < n_frames:
            t_cur = float(self._bundle.snapshots_t[idx])
            self.time_label.setText(f"t = {t_cur:.3f} s  ({idx + 1}/{n_frames})")
            self._update_strip_cursor(t_cur)
            if self.inst_radio.isChecked():
                self._render_field()

    def _on_play_pause(self) -> None:
        if self._timer.isActive():
            self._stop_timer()
        else:
            if not self.inst_radio.isChecked():
                self.inst_radio.setChecked(True)
            self._timer.start()
            self.play_btn.setText("Pause")

    def _stop_timer(self) -> None:
        if self._timer.isActive():
            self._timer.stop()
        self.play_btn.setText("Play")

    def _on_timer_tick(self) -> None:
        if self._bundle is None or self._bundle.snapshots_t is None:
            self._stop_timer()
            return
        n_frames = len(self._bundle.snapshots_t)
        if n_frames <= 1:
            self._stop_timer()
            return
        nxt = (self.time_slider.value() + 1) % n_frames
        self.time_slider.setValue(nxt)

    def _resolve_field_values(self) -> tuple[np.ndarray | None, str]:
        if self._bundle is None:
            return None, ""
        b = self._bundle
        fname = self.field_combo.currentText()

        use_snap = (
            self.inst_radio.isChecked()
            and b.snapshots_t is not None
            and b.snapshots_u is not None
            and b.snapshots_v is not None
            and b.snapshots_p is not None
            and fname in _INSTANTANEOUS_FIELDS
        )
        if use_snap:
            assert b.snapshots_t is not None
            assert b.snapshots_u is not None
            assert b.snapshots_v is not None
            assert b.snapshots_p is not None
            idx = max(0, min(self.time_slider.value(), len(b.snapshots_t) - 1))
            t_cur = float(b.snapshots_t[idx])
            if fname == "u":
                arr = b.snapshots_u[idx]
            elif fname == "v":
                arr = b.snapshots_v[idx]
            elif fname == "p":
                arr = b.snapshots_p[idx]
            elif fname == "vorticity":
                arr = self._vorticity_for_frame(idx)
            else:
                arr = np.hypot(b.snapshots_u[idx], b.snapshots_v[idx])
            return arr, f"{fname} (t = {t_cur:.3f} s)"

        if fname == "vorticity" and "u" in b.fields and "v" in b.fields:
            return self._vorticity_for_frame(-1), f"vorticity ({b.regime})"
        if fname in b.fields:
            arr = b.fields[fname]
            return arr, f"{fname} ({b.regime})"
        return None, fname

    def _vorticity_for_frame(self, idx: int) -> np.ndarray:
        """P2 vorticity of snapshot ``idx`` (``-1``: the bundle's static u/v fields), cached."""
        assert self._bundle is not None
        b = self._bundle
        if idx in self._vort_cache:
            return self._vort_cache[idx]
        if self._vort_proj is None:
            self._vort_proj = VorticityProjector(b.mesh)
        if idx >= 0 and b.snapshots_u is not None and b.snapshots_v is not None:
            u, v = b.snapshots_u[idx], b.snapshots_v[idx]
        else:
            u, v = b.fields["u"], b.fields["v"]
        omega = self._vort_proj(u, v)
        self._vort_cache[idx] = omega
        return omega

    def _vorticity_clip(self) -> float:
        """Symmetric color limit for vorticity: user value, else auto from the last frame."""
        user = float(self.vort_clip_spin.value())
        if user > 0.0:
            return user
        if self._vort_auto_clip is None:
            b = self._bundle
            assert b is not None
            n_snap = len(b.snapshots_t) if b.snapshots_t is not None and b.snapshots_u is not None else 0
            last = self._vorticity_for_frame(n_snap - 1 if n_snap > 0 else -1)
            clip = float(np.percentile(np.abs(last), _VORTICITY_AUTO_PERCENTILE))
            if clip > 0.0:
                mag = 10.0 ** np.floor(np.log10(clip))
                clip = float(np.round(clip / mag, 1) * mag)  # 2 significant digits
            self._vort_auto_clip = clip if clip > 0.0 else 1.0
        return self._vort_auto_clip

    def _render_field(self) -> None:
        if self._bundle is None or self._tri is None:
            self._render_empty()
            return

        vals, subtitle = self._resolve_field_values()
        if vals is None:
            self._render_empty()
            return

        b = self._bundle
        self.field_canvas.clear()
        ax = self.field_canvas.figure.add_subplot(111)

        # P2 fields use the full sub-triangulation; P1 fields (pressure) the vertices only.
        n_p1 = b.mesh.n_p1_nodes
        if self._tri_p2 is not None and vals.shape[0] == b.mesh.nodes.shape[0]:
            tri = self._tri_p2
        else:
            tri, vals = self._tri, vals[:n_p1]

        is_vort = self.field_combo.currentText() == "vorticity"
        if is_vort:
            clip = self._vorticity_clip()
            vals = np.clip(vals, -clip, clip)
            cmap, norm_kw = _VORTICITY_CMAP, {"vmin": -clip, "vmax": clip}
            levels: Any = np.linspace(-clip, clip, 25)
            subtitle = f"{subtitle}, ±{clip:g}"
        else:
            cmap, norm_kw, levels = "viridis", {}, 24

        if self.render_combo.currentText() == "tricontourf":
            extend = "both" if is_vort else "neither"
            tcf = ax.tricontourf(tri, vals, levels=levels, cmap=cmap, extend=extend)
        else:
            tcf = ax.tripcolor(tri, vals, shading="gouraud", cmap=cmap, **norm_kw)
        cbar = self.field_canvas.figure.colorbar(tcf, ax=ax, pad=0.02, shrink=0.92)
        if is_vort:
            ticks = MaxNLocator(nbins=6, symmetric=True).tick_values(-clip, clip)
            cbar.set_ticks(ticks[np.abs(ticks) <= clip * (1.0 + 1e-9)])
            cbar.set_label("ω = ∂v/∂x − ∂u/∂y (1/s)")

        # Draw obstacle patch
        p = b.params
        obs = ObstacleGeometry(
            cx=float(p.get("cx", 0.2)),
            cy=float(p.get("cy", 0.2)),
            rx=float(p.get("rx", 0.05)),
            ry=float(p.get("ry", 0.05)),
            angle=float(p.get("angle", 0.0)),
        )
        theta = np.linspace(0.0, 2.0 * math.pi, 128)
        bpts = obs.boundary_point(theta)
        ax.add_patch(Polygon(bpts, closed=True, facecolor="#263238", edgecolor="#111111", lw=1.0))

        ax.set_aspect("equal")
        ax.set_xlim(0.0, float(p.get("L", 2.2)))
        ax.set_ylim(0.0, float(p.get("H", 0.41)))
        ax.set_xlabel("x (m)")
        ax.set_ylabel("y (m)")
        ax.set_title(f"DFG Flow Field: {subtitle} | mesh={b.level}")
        self.field_canvas.draw()

    def _render_strip_chart(self) -> None:
        self._cursor_lines.clear()
        if self._bundle is None or not self._bundle.history:
            self.strip_canvas.setVisible(False)
            return

        hist = self._bundle.history
        t = hist.get("t")
        cd = hist.get("cd")
        cl = hist.get("cl")
        dp = hist.get("dp")
        if t is None or len(t) == 0:
            self.strip_canvas.setVisible(False)
            return

        self.strip_canvas.setVisible(True)
        self.strip_canvas.clear()
        fig = self.strip_canvas.figure
        axes = fig.subplots(3, 1, sharex=True)

        t_cur = (
            float(self._bundle.snapshots_t[self.time_slider.value()])
            if self._bundle.snapshots_t is not None and len(self._bundle.snapshots_t) > 0
            else float(t[-1])
        )

        series = [
            (axes[0], cd, "C_D", "#1565c0"),
            (axes[1], cl, "C_L", "#2e7d32"),
            (axes[2], dp, "Delta p", "#ad1457"),
        ]
        for ax, y, ylabel, color in series:
            if y is not None and len(y) == len(t):
                ax.plot(t, y, color=color, linewidth=1.2)
            ax.set_ylabel(ylabel)
            ax.grid(True, alpha=0.3)
            vline = ax.axvline(t_cur, color="#d32f2f", linestyle="--", linewidth=1.2)
            self._cursor_lines.append(vline)

        axes[-1].set_xlabel("Time t (s)")
        self.strip_canvas.draw()

    def _update_strip_cursor(self, t_cur: float) -> None:
        if not self._cursor_lines:
            return
        for line in self._cursor_lines:
            line.set_xdata([t_cur, t_cur])
        self.strip_canvas.draw()

    def export_png(self, path: str | None = None) -> None:
        """Export the current 2D flow field figure as a PNG image."""
        if path is None:
            path, _ = QFileDialog.getSaveFileName(
                self,
                "Export Flow Field PNG",
                "flow_field.png",
                "PNG Images (*.png)",
            )
        if not path:
            return
        self.field_canvas.figure.savefig(path, dpi=150)
        self.state.emit_log(f"[FlowVisualizer] Exported PNG to {path}")
        self.state.emit_status(f"Exported PNG: {path}")

    def _on_export_clicked(self) -> None:
        self.export_png()

    def save_run(self, path: str | None = None) -> None:
        """Save the active steady or unsteady run bundle to a portable ``.npz`` archive."""
        if self._bundle is None:
            self.state.emit_status("No run loaded to save")
            return
        if path is None:
            DEFAULT_SINGLE_RUNS_DIR.mkdir(parents=True, exist_ok=True)
            default_name = f"{self._bundle.regime}_{self._bundle.level}.npz"
            path, _ = QFileDialog.getSaveFileName(
                self,
                "Save Single Run (.npz)",
                str(DEFAULT_SINGLE_RUNS_DIR / default_name),
                "NumPy Archive (*.npz)",
            )
        if not path:
            return
        try:
            saved = save_flow_bundle(path, self._bundle)
            self.state.emit_log(f"[FlowVisualizer] Saved run to {saved}")
            self.state.emit_status(f"Saved run: {saved}")
        except Exception as exc:
            self.state.emit_log(f"[FlowVisualizer] Failed to save {path}: {exc}")
            self.state.emit_status(f"Failed to save {path}")

    def _on_load_npz(self) -> None:
        start_dir = str(DEFAULT_SINGLE_RUNS_DIR) if DEFAULT_SINGLE_RUNS_DIR.exists() else ""
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Load Saved Run (.npz)",
            start_dir,
            "NumPy Archive (*.npz)",
        )
        if not path:
            return
        try:
            bundle = load_flow_bundle(path)
            self.state.set_flow(bundle)
            self.state.emit_log(f"[FlowVisualizer] Loaded run from {path}")
            self.state.emit_status(f"Loaded run: {path}")
        except Exception as exc:
            self.state.emit_log(f"[FlowVisualizer] Failed to load {path}: {exc}")
            self.state.emit_status(f"Failed to load {path}")
