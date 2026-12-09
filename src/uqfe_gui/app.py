"""Main Qt 6 Workbench window and entry point for the UQ-FE Studio."""

from __future__ import annotations

import importlib
import os
import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QCloseEvent
from PySide6.QtWidgets import (
    QApplication,
    QDockWidget,
    QFileDialog,
    QLabel,
    QMainWindow,
    QPlainTextEdit,
    QTabWidget,
    QWidget,
)

from uqfe_gui.state import WorkbenchState
from uqfe_gui.tabs.case_tab import CaseStudioTab
from uqfe_gui.tabs.viz_tab import FlowVisualizerTab
from uqfe_gui.workers import TaskManager
from uqkit.dataset import StudyDataset

_WORKBENCH_QSS = """
QMainWindow {
    background-color: #f4f6f9;
    color: #1e293b;
}
QTabWidget::pane {
    border: 1px solid #cbd5e1;
    background: #ffffff;
    border-radius: 4px;
}
QTabBar::tab {
    background: #e2e8f0;
    color: #334155;
    padding: 7px 14px;
    margin-right: 2px;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
    font-weight: 500;
}
QTabBar::tab:selected {
    background: #ffffff;
    color: #0f172a;
    font-weight: 600;
    border-bottom: 2px solid #2563eb;
}
QGroupBox {
    font-weight: 600;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    margin-top: 8px;
    padding-top: 10px;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 4px;
}
QPushButton {
    padding: 5px 12px;
    border: 1px solid #94a3b8;
    border-radius: 4px;
    background-color: #f8fafc;
    color: #0f172a;
}
QPushButton:hover {
    background-color: #e2e8f0;
}
QPushButton#primaryButton {
    background-color: #2563eb;
    color: #ffffff;
    border: 1px solid #1d4ed8;
    font-weight: 600;
}
QPushButton#primaryButton:hover {
    background-color: #1d4ed8;
}
QPushButton:disabled {
    background-color: #e2e8f0;
    color: #94a3b8;
}
"""


def _load_optional_tab(
    module_name: str,
    class_name: str,
    state: WorkbenchState,
    tasks: TaskManager,
) -> QWidget:
    """Import and instantiate an optional tab, falling back to a QLabel if missing."""
    try:
        mod = importlib.import_module(module_name)
        cls = getattr(mod, class_name)
        return cls(state, tasks)
    except (ImportError, AttributeError) as exc:
        lbl = QLabel(f"{class_name} is not available ({exc}).")
        lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        return lbl


class WorkbenchWindow(QMainWindow):
    """Top-level Qt 6 main window hosting all 6 UQ-FE workbench tabs."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("UQ-FE Workbench — Navier-Stokes & Uncertainty Quantification")
        self.resize(1360, 860)

        self.state = WorkbenchState(self)
        self.tasks = TaskManager()

        self._build_tabs()
        self._build_log_dock()
        self._build_menu_bar()
        self._build_status_bar()
        self._connect_signals()

        self.state.emit_log("[Workbench] UQ-FE Workbench initialized.")
        self.state.emit_status("Ready")

    def _build_tabs(self) -> None:
        self.tabs = QTabWidget(self)
        self.case_tab = CaseStudioTab(self.state, self.tasks)
        self.viz_tab = FlowVisualizerTab(self.state, self.tasks)
        self.doe_tab = _load_optional_tab(
            "uqfe_gui.tabs.doe_tab", "DoEDatasetTab", self.state, self.tasks
        )
        self.surrogate_tab = _load_optional_tab(
            "uqfe_gui.tabs.surrogate_sa_tab", "SurrogateSensitivityTab", self.state, self.tasks
        )
        self.calibration_tab = _load_optional_tab(
            "uqfe_gui.tabs.calibration_tab", "CalibrationTab", self.state, self.tasks
        )
        self.optimization_tab = _load_optional_tab(
            "uqfe_gui.tabs.optimization_tab", "OptimizationTab", self.state, self.tasks
        )

        self.tabs.addTab(self.case_tab, "1. Case Studio")
        self.tabs.addTab(self.viz_tab, "2. Flow Visualizer")
        self.tabs.addTab(self.doe_tab, "3. DoE & Dataset")
        self.tabs.addTab(self.surrogate_tab, "4. Surrogate & SA")
        self.tabs.addTab(self.calibration_tab, "5. Calibration")
        self.tabs.addTab(self.optimization_tab, "6. Optimization")
        self.setCentralWidget(self.tabs)

    def _build_log_dock(self) -> None:
        self.log_dock = QDockWidget("Activity Log", self)
        self.log_dock.setFeatures(
            QDockWidget.DockWidgetFeature.DockWidgetMovable
            | QDockWidget.DockWidgetFeature.DockWidgetFloatable
            | QDockWidget.DockWidgetFeature.DockWidgetClosable
        )
        self.log_text = QPlainTextEdit(self.log_dock)
        self.log_text.setReadOnly(True)
        self.log_text.setMaximumBlockCount(1000)
        self.log_dock.setWidget(self.log_text)
        self.addDockWidget(Qt.DockWidgetArea.BottomDockWidgetArea, self.log_dock)
        self.log_dock.setMaximumHeight(160)

    def _build_menu_bar(self) -> None:
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("&File")

        import_act = QAction("Import Dataset...", self)
        import_act.triggered.connect(self._on_import_dataset)
        file_menu.addAction(import_act)

        export_act = QAction("Export Visualization PNG...", self)
        export_act.triggered.connect(self._on_export_png)
        file_menu.addAction(export_act)

        file_menu.addSeparator()

        quit_act = QAction("Quit", self)
        quit_act.setShortcut("Ctrl+Q")
        quit_act.triggered.connect(self.close)
        file_menu.addAction(quit_act)

        view_menu = menu_bar.addMenu("&View")
        view_menu.addAction(self.log_dock.toggleViewAction())

    def _build_status_bar(self) -> None:
        self.statusBar().showMessage("Ready")

    def _connect_signals(self) -> None:
        self.state.log_message.connect(self._append_log)
        self.state.status_message.connect(self.statusBar().showMessage)

    def _append_log(self, msg: str) -> None:
        self.log_text.appendPlainText(msg)

    def _on_import_dataset(self) -> None:
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Import StudyDataset (.json / .npz)",
            "",
            "StudyDataset (*.json *.npz);;All Files (*)",
        )
        if not path:
            return
        try:
            ds = StudyDataset.load(Path(path))
            self.state.set_dataset(ds)
            self.state.emit_log(f"[Workbench] Imported dataset from {path} ({len(ds)} records)")
            self.state.emit_status(f"Loaded dataset ({len(ds)} records)")
        except Exception as exc:
            self.state.emit_log(f"[Workbench] Failed to import dataset: {exc}")
            self.state.emit_status("Dataset import failed")

    def _on_export_png(self) -> None:
        self.tabs.setCurrentWidget(self.viz_tab)
        self.viz_tab.export_png()

    def closeEvent(self, event: QCloseEvent) -> None:
        self.tasks.cancel_all()
        self.tasks.wait_for_done(2000)
        event.accept()


def main() -> int:
    """Launch the UQ-FE Qt 6 Workbench application."""
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    os.environ.setdefault("OMP_NUM_THREADS", "1")

    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    assert isinstance(app, QApplication)
    app.setStyleSheet(_WORKBENCH_QSS)

    win = WorkbenchWindow()
    win.show()
    return int(app.exec())


if __name__ == "__main__":
    raise SystemExit(main())
