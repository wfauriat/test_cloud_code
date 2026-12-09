#!/usr/bin/env python3
"""Screenshot of the UQ-FE Workbench showing vorticity playback (DFG 2D-2, Re = 100).

Builds the real ``WorkbenchWindow`` offscreen (light theme), fills Case Studio with an
unsteady Re = 100 case (``campaign`` mesh, automatic time step), runs it through the same
function as the Run button, then shows the Flow Visualizer tab on the vorticity field.

Usage (needs the ``gui`` extra: ``uv sync --extra gui``):
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run python scripts/make_gui_screenshot.py \
        [output.png] [--scale 1.5]
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "docs" / "fr" / "figures" / "fr_atelier_graphique.png"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out", nargs="?", default=str(DEFAULT_OUT))
    ap.add_argument("--scale", type=float, default=1.5, help="Qt scale factor (sharper image)")
    ap.add_argument("--frame", type=float, default=0.55, help="playback position in [0, 1]")
    a = ap.parse_args()

    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    os.environ["QT_SCALE_FACTOR"] = f"{a.scale:g}"
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    os.environ.setdefault("OMP_NUM_THREADS", "1")

    from PySide6.QtWidgets import QApplication

    from uqfe_gui.app import WorkbenchWindow, apply_theme
    from uqfe_gui.tabs.case_tab import _run_unsteady_with_snapshots

    app = QApplication([])
    apply_theme(app, "light")
    win = WorkbenchWindow(theme="light")
    win.resize(1360, 860)
    win.show()

    case_tab = win.case_tab
    case_tab.u_max_spin.setValue(1.5)
    case_tab.nu_spin.setValue(0.001)
    case_tab.level_combo.setCurrentText("campaign")
    case_tab.regime_combo.setCurrentText("unsteady")
    case_tab.t_end_spin.setValue(8.0)
    case_tab.t_stats_spin.setValue(7.0)
    case_tab.stride_spin.setValue(25)
    app.processEvents()

    bundle = _run_unsteady_with_snapshots(
        case_tab._current_case(),
        level="campaign",
        dt=None,
        t_end=8.0,
        t_stats_start=7.0,
        snapshot_stride=25,
    )
    case_tab._on_case_result(bundle)

    viz = win.viz_tab
    win.tabs.setCurrentWidget(viz)
    viz.field_combo.setCurrentText("vorticity")
    viz.render_combo.setCurrentText("tricontourf")
    n = len(bundle.snapshots_t) if bundle.snapshots_t is not None else 1
    viz.time_slider.setValue(int(round(a.frame * (n - 1))))
    viz.splitter.setSizes([500, 270])
    app.processEvents()

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    win.grab().save(str(out))
    print(f"Saved {out} ({n} frames, runtime {bundle.runtime_s:.1f}s)")


if __name__ == "__main__":
    main()
