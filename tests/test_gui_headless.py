"""Headless Qt GUI tests for the UQ-FE Workbench."""

from __future__ import annotations

import importlib
import io
import os
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np
import pytest

PySide6 = pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication  # noqa: E402

from ufe.mesh import generate_dfg_mesh  # noqa: E402
from uqfe_gui.canvas import MplCanvas  # noqa: E402
from uqfe_gui.state import FlowSnapshotBundle, WorkbenchState  # noqa: E402
from uqfe_gui.tabs.calibration_tab import CalibrationTab  # noqa: E402
from uqfe_gui.tabs.optimization_tab import OptimizationTab  # noqa: E402
from uqfe_gui.workers import TaskManager  # noqa: E402
from uqkit.calibration import LaplaceResult, MCMCResult  # noqa: E402
from uqkit.dataset import EvalResult, RunStatus, StudyDataset  # noqa: E402
from uqkit.optimization import BayesOptResult, RobustOptResult  # noqa: E402
from uqkit.space import Parameter, ParameterSpace  # noqa: E402
from uqkit.surrogates.gp import GaussianProcessSurrogate  # noqa: E402


@pytest.fixture(scope="module")
def qapp() -> QApplication:
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    return app


def _make_synthetic_state(qapp: QApplication) -> tuple[WorkbenchState, TaskManager]:
    state = WorkbenchState()
    tasks = TaskManager(max_threads=2)

    space = ParameterSpace(
        [
            Parameter("U_max", "uniform", (0.2, 0.5), role="design"),
            Parameter("nu", "uniform", (0.0008, 0.0015), role="uncertain"),
        ]
    )
    state.set_space(space)

    rng = np.random.default_rng(7)
    X = space.sample(12, seed=rng)
    results = []
    for row in X:
        u_val, nu_val = float(row[0]), float(row[1])
        cd = 5.5 - 2.0 * u_val + 400.0 * (nu_val - 0.001) ** 2
        cl = 0.02 * u_val - 5.0 * (nu_val - 0.001)
        results.append(
            EvalResult(
                params={"U_max": u_val, "nu": nu_val},
                status=RunStatus.OK,
                scalars={"C_D": cd, "C_L": cl},
            )
        )
    ds = StudyDataset.from_results(results, param_names=["U_max", "nu"])
    state.set_dataset(ds, level="coarse", regime="steady")

    for out_name in ("C_D", "C_L"):
        X_ok, y_ok = ds.get_valid_scalars(out_name)
        gp = GaussianProcessSurrogate(kernel="matern52", n_restarts=1, seed=42)
        gp.fit(X_ok, y_ok)
        state.register_scalar_surrogate(out_name, gp)

    qapp.processEvents()
    return state, tasks


def test_workbench_state_signals_and_canvas(qapp: QApplication) -> None:
    state = WorkbenchState()
    seen: list[str] = []

    state.flow_updated.connect(lambda _b: seen.append("flow"))
    state.dataset_updated.connect(lambda _d: seen.append("dataset"))
    state.space_updated.connect(lambda _s: seen.append("space"))
    state.surrogate_updated.connect(lambda n, _s: seen.append(f"surr:{n}"))
    state.log_message.connect(lambda m: seen.append(f"log:{m}"))
    state.status_message.connect(lambda m: seen.append(f"status:{m}"))

    mesh = generate_dfg_mesh(level="coarse")
    bundle = FlowSnapshotBundle(
        regime="steady",
        level="coarse",
        params={"U_max": 0.3, "nu": 1e-3},
        mesh=mesh,
        scalars={"C_D": 5.5},
    )
    state.set_flow(bundle)
    state.set_space(ParameterSpace([Parameter("U_max", "uniform", (0.2, 0.5))]))
    state.set_dataset(StudyDataset(["U_max"]))
    state.register_scalar_surrogate("C_D", object())
    state.emit_log("hello")
    state.emit_status("ready")
    qapp.processEvents()

    assert seen == ["flow", "space", "dataset", "surr:C_D", "log:hello", "status:ready"]

    canvas = MplCanvas(figsize=(4.0, 3.0), dpi=80, with_toolbar=False)
    ax = canvas.figure.add_subplot(111)
    ax.plot([0.0, 1.0], [1.0, 2.0])
    canvas.draw()
    buf = io.BytesIO()
    canvas.figure.savefig(buf, format="png")
    assert len(buf.getvalue()) > 500


def test_calibration_tab_synthetic_laplace_and_mcmc(qapp: QApplication) -> None:
    state, tasks = _make_synthetic_state(qapp)
    tab = CalibrationTab(state, tasks)
    assert tab.obs_table.rowCount() == 2

    # Generate synthetic truth via surrogate
    tab.fine_mesh_check.setChecked(False)
    tab.synth_btn.click()
    assert tasks.wait_for_done(10000)
    qapp.processEvents()
    assert tab._synthetic_truth is not None

    # Run Laplace
    tab.engine_combo.setCurrentText("Laplace")
    tab.samples_spin.setValue(200)
    tab.run_btn.click()
    assert tasks.wait_for_done(10000)
    qapp.processEvents()
    assert isinstance(state.calibration_result, LaplaceResult)
    assert tab.summary_table.rowCount() == 2

    # Run Adaptive MH MCMC
    tab.engine_combo.setCurrentText("Adaptive MH MCMC")
    tab.chains_spin.setValue(2)
    tab.samples_spin.setValue(80)
    tab.burnin_spin.setValue(40)
    tab.run_btn.click()
    assert tasks.wait_for_done(10000)
    qapp.processEvents()
    assert isinstance(state.calibration_result, MCMCResult)
    assert tab.summary_table.rowCount() == 2

    # Switch to 2D Pairwise Scatter plot
    tab.plot_mode_combo.setCurrentText("2D Pairwise Scatter")
    qapp.processEvents()
    assert len(tab.canvas.figure.axes) > 0


def test_optimization_tab_synthetic_saa_and_bo(qapp: QApplication) -> None:
    state, tasks = _make_synthetic_state(qapp)
    tab = OptimizationTab(state, tasks)
    assert tab.obj_combo.count() == 2
    assert tab.role_table.rowCount() == 2

    # Run SAA (CRN Sobol)
    tab.obj_combo.setCurrentText("C_D")
    tab.risk_combo.setCurrentText("cvar")
    tab.solver_combo.setCurrentText("SAA (CRN Sobol)")
    tab.scenarios_spin.setValue(16)
    tab.budget_spin.setValue(2)
    tab.run_btn.click()
    assert tasks.wait_for_done(10000)
    qapp.processEvents()
    assert isinstance(state.optimization_result, RobustOptResult)
    assert tab.comp_table.rowCount() == 5

    # Run Bayesian Optimization (EI)
    tab.solver_combo.setCurrentText("Bayesian Optimization (EI)")
    tab.scenarios_spin.setValue(16)
    tab.budget_spin.setValue(3)
    tab.run_btn.click()
    assert tasks.wait_for_done(10000)
    qapp.processEvents()
    assert isinstance(state.optimization_result, BayesOptResult)
    assert len(tab.canvas.figure.axes) == 2


def test_workbench_window_if_present(qapp: QApplication) -> None:
    try:
        app_mod = importlib.import_module("uqfe_gui.app")
    except ImportError:
        pytest.skip("uqfe_gui.app not yet present in workspace")

    win = app_mod.WorkbenchWindow()
    assert win.tabs.count() == 6

    steady_json = Path("runs/steady_study/campaign.json")
    if steady_json.exists():
        ds = StudyDataset.load(steady_json)
        win.state.set_dataset(ds, level="campaign", regime="steady")
    else:
        ds = StudyDataset(["U_max", "nu"])
        ds.add(EvalResult(params={"U_max": 0.3, "nu": 1e-3}, scalars={"C_D": 5.57}))
        win.state.set_dataset(ds, level="coarse", regime="steady")
    qapp.processEvents()
    assert win.state.dataset is not None and len(win.state.dataset) >= 1
    win.close()


def test_flow_visualizer_vorticity_snapshots(qapp: QApplication, tmp_path: Path) -> None:
    """Vorticity is offered, computed per snapshot (cached), color-limited and rendered."""
    from uqfe_gui.tabs.viz_tab import FlowVisualizerTab

    mesh = generate_dfg_mesh(level="coarse")
    x, y = mesh.nodes[:, 0], mesh.nodes[:, 1]
    n1 = mesh.n_p1_nodes
    amps = np.array([1.0, 2.0, 3.0])  # rigid rotation u = -a y, v = a x  =>  omega = 2a
    state = WorkbenchState()
    tab = FlowVisualizerTab(state, TaskManager(max_threads=1))
    bundle = FlowSnapshotBundle(
        regime="unsteady",
        level="coarse",
        params={"U_max": 1.5, "nu": 1e-3},
        mesh=mesh,
        fields={"u": -amps[-1] * y, "v": amps[-1] * x, "p": np.zeros(n1)},
        snapshots_t=np.array([7.0, 7.1, 7.2]),
        snapshots_u=np.stack([-a * y for a in amps]),
        snapshots_v=np.stack([a * x for a in amps]),
        snapshots_p=np.zeros((3, n1)),
    )
    state.set_flow(bundle)
    qapp.processEvents()

    items = [tab.field_combo.itemText(i) for i in range(tab.field_combo.count())]
    assert "vorticity" in items
    tab.field_combo.setCurrentText("vorticity")
    assert tab.vort_clip_spin.isEnabled()

    for idx, a in enumerate(amps):
        tab.time_slider.setValue(idx)
        vals, subtitle = tab._resolve_field_values()
        assert vals is not None and vals.shape == (mesh.nodes.shape[0],)
        np.testing.assert_allclose(vals, 2.0 * a, atol=1e-8)
        assert "vorticity" in subtitle
    assert set(tab._vort_cache) == {0, 1, 2}

    assert tab._vorticity_clip() == pytest.approx(6.0)  # auto: 95th pct of |omega| on last frame
    tab.vort_clip_spin.setValue(4.0)
    assert tab._vorticity_clip() == pytest.approx(4.0)

    for mode in ("tricontourf", "tripcolor"):
        tab.render_combo.setCurrentText(mode)
        out = tmp_path / f"vort_{mode}.png"
        tab.export_png(str(out))
        assert out.stat().st_size > 1000

    # Steady bundle: vorticity derived from the static u/v fields.
    steady = FlowSnapshotBundle(
        regime="steady",
        level="coarse",
        params={},
        mesh=mesh,
        fields={"u": -y, "v": x, "p": np.zeros(n1), "speed": np.hypot(x, y)},
    )
    state.set_flow(steady)
    tab.field_combo.setCurrentText("vorticity")
    vals, _ = tab._resolve_field_values()
    assert vals is not None
    np.testing.assert_allclose(vals, 2.0, atol=1e-8)


def test_case_studio_unsteady_auto_dt_does_not_blow_up(qapp: QApplication) -> None:
    """Case Studio default ('auto (CFL)' dt) at Re = 100 used to hit 'Velocity exceeded limit'."""
    from ufe.parametric import ParametricCase
    from uqfe_gui.tabs.case_tab import _run_unsteady_with_snapshots

    bundle = _run_unsteady_with_snapshots(
        ParametricCase(U_max=1.5, nu=1e-3),
        level="campaign",
        dt=None,
        t_end=0.6,
        t_stats_start=0.4,
        snapshot_stride=None,
    )
    assert bundle.status == "OK"
    assert max(bundle.history["max_vel"]) < 3.0 * 1.5
    assert bundle.snapshots_t is not None and len(bundle.snapshots_t) > 1
