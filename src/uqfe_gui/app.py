"""Main Qt 6 Workbench window and entry point for the UQ-FE Studio."""

from __future__ import annotations

import importlib
import os
import sys
from pathlib import Path

import matplotlib as mpl
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QActionGroup, QCloseEvent, QPalette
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

_LIGHT_QSS = """
QMainWindow, QWidget {
    background-color: #f4f6f9;
    color: #0f172a;
}
QTabWidget::pane {
    border: 1px solid #cbd5e1;
    background: #ffffff;
    border-radius: 4px;
}
QTabBar::tab {
    background: #e2e8f0;
    color: #1e293b;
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
    color: #0f172a;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    margin-top: 8px;
    padding-top: 10px;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 4px;
    color: #0f172a;
}
QLabel, QCheckBox, QRadioButton {
    color: #0f172a;
    background: transparent;
}
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QPlainTextEdit, QTextEdit, QTableWidget, QListWidget {
    background-color: #ffffff;
    color: #0f172a;
    border: 1px solid #94a3b8;
    border-radius: 3px;
    padding: 3px 5px;
    selection-background-color: #2563eb;
    selection-color: #ffffff;
}
QHeaderView::section {
    background-color: #e2e8f0;
    color: #0f172a;
    padding: 4px 6px;
    border: 1px solid #cbd5e1;
    font-weight: 600;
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
    color: #64748b;
}
QMenuBar, QMenu {
    background-color: #f4f6f9;
    color: #0f172a;
}
QMenu::item:selected {
    background-color: #2563eb;
    color: #ffffff;
}
QStatusBar {
    background-color: #e2e8f0;
    color: #0f172a;
}
QProgressBar {
    border: 1px solid #94a3b8;
    border-radius: 3px;
    text-align: center;
    color: #0f172a;
    background-color: #ffffff;
}
QProgressBar::chunk {
    background-color: #2563eb;
}
"""

_DARK_QSS = """
QMainWindow, QWidget {
    background-color: #0f172a;
    color: #f1f5f9;
}
QTabWidget::pane {
    border: 1px solid #334155;
    background: #1e293b;
    border-radius: 4px;
}
QTabBar::tab {
    background: #1e293b;
    color: #cbd5e1;
    padding: 7px 14px;
    margin-right: 2px;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
    font-weight: 500;
}
QTabBar::tab:selected {
    background: #334155;
    color: #f8fafc;
    font-weight: 600;
    border-bottom: 2px solid #3b82f6;
}
QGroupBox {
    font-weight: 600;
    color: #f1f5f9;
    border: 1px solid #334155;
    border-radius: 5px;
    margin-top: 8px;
    padding-top: 10px;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 4px;
    color: #e2e8f0;
}
QLabel, QCheckBox, QRadioButton {
    color: #f1f5f9;
    background: transparent;
}
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QPlainTextEdit, QTextEdit, QTableWidget, QListWidget {
    background-color: #0b1220;
    color: #f8fafc;
    border: 1px solid #475569;
    border-radius: 3px;
    padding: 3px 5px;
    selection-background-color: #3b82f6;
    selection-color: #ffffff;
}
QComboBox QAbstractItemView {
    background-color: #1e293b;
    color: #f8fafc;
    selection-background-color: #3b82f6;
    selection-color: #ffffff;
}
QTableWidget {
    gridline-color: #334155;
    alternate-background-color: #162033;
}
QHeaderView::section {
    background-color: #1e293b;
    color: #f1f5f9;
    padding: 4px 6px;
    border: 1px solid #334155;
    font-weight: 600;
}
QPushButton {
    padding: 5px 12px;
    border: 1px solid #475569;
    border-radius: 4px;
    background-color: #1e293b;
    color: #f8fafc;
}
QPushButton:hover {
    background-color: #334155;
}
QPushButton#primaryButton {
    background-color: #2563eb;
    color: #ffffff;
    border: 1px solid #3b82f6;
    font-weight: 600;
}
QPushButton#primaryButton:hover {
    background-color: #3b82f6;
}
QPushButton:disabled {
    background-color: #1e293b;
    color: #64748b;
    border-color: #334155;
}
QMenuBar, QMenu {
    background-color: #0f172a;
    color: #f1f5f9;
}
QMenu::item:selected {
    background-color: #2563eb;
    color: #ffffff;
}
QDockWidget::title {
    background: #1e293b;
    color: #f1f5f9;
    padding: 4px;
}
QStatusBar {
    background-color: #1e293b;
    color: #e2e8f0;
}
QProgressBar {
    border: 1px solid #475569;
    border-radius: 3px;
    text-align: center;
    color: #f8fafc;
    background-color: #0b1220;
}
QProgressBar::chunk {
    background-color: #3b82f6;
}
"""


def detect_system_theme(app: QApplication) -> str:
    """Detect whether the desktop environment is using dark or light mode."""
    try:
        hints = app.styleHints()
        if hasattr(hints, "colorScheme"):
            scheme = hints.colorScheme()
            if scheme == Qt.ColorScheme.Dark:
                return "dark"
            if scheme == Qt.ColorScheme.Light:
                return "light"
    except Exception:
        pass
    win_color = app.palette().color(QPalette.ColorRole.Window)
    return "dark" if win_color.lightness() < 128 else "light"


def apply_theme(app: QApplication, theme: str) -> None:
    """Apply high-contrast Qt stylesheet and matching Matplotlib colors (``dark`` or ``light``)."""
    is_dark = theme.lower() == "dark"
    app.setStyleSheet(_DARK_QSS if is_dark else _LIGHT_QSS)
    if is_dark:
        mpl.rcParams.update(
            {
                "figure.facecolor": "#1e293b",
                "axes.facecolor": "#0f172a",
                "savefig.facecolor": "#1e293b",
                "text.color": "#f1f5f9",
                "axes.labelcolor": "#e2e8f0",
                "axes.edgecolor": "#64748b",
                "xtick.color": "#cbd5e1",
                "ytick.color": "#cbd5e1",
                "grid.color": "#334155",
                "legend.facecolor": "#1e293b",
                "legend.edgecolor": "#475569",
            }
        )
    else:
        mpl.rcParams.update(
            {
                "figure.facecolor": "#ffffff",
                "axes.facecolor": "#ffffff",
                "savefig.facecolor": "#ffffff",
                "text.color": "#0f172a",
                "axes.labelcolor": "#0f172a",
                "axes.edgecolor": "#334155",
                "xtick.color": "#1e293b",
                "ytick.color": "#1e293b",
                "grid.color": "#cbd5e1",
                "legend.facecolor": "#ffffff",
                "legend.edgecolor": "#cbd5e1",
            }
        )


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

    def __init__(self, parent: QWidget | None = None, *, theme: str | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("UQ-FE Workbench — Navier-Stokes & Uncertainty Quantification")
        self.resize(1360, 860)

        app = QApplication.instance()
        self._theme = theme or (
            detect_system_theme(app) if isinstance(app, QApplication) else "light"
        )

        self.state = WorkbenchState(self)
        self.tasks = TaskManager()

        self._build_tabs()
        self._build_log_dock()
        self._build_menu_bar()
        self._build_status_bar()
        self._connect_signals()

        self.state.emit_log(f"[Workbench] UQ-FE Workbench initialized (theme={self._theme}).")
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
        self.tabs.addTab(self.doe_tab, "3. DoE && Dataset")
        self.tabs.addTab(self.surrogate_tab, "4. Surrogate && SA")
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

        save_run_act = QAction("Save Single Run (.npz)...", self)
        save_run_act.setShortcut("Ctrl+S")
        save_run_act.triggered.connect(self._on_save_single_run)
        file_menu.addAction(save_run_act)

        load_run_act = QAction("Load Single Run (.npz)...", self)
        load_run_act.setShortcut("Ctrl+O")
        load_run_act.triggered.connect(self._on_load_single_run)
        file_menu.addAction(load_run_act)

        file_menu.addSeparator()

        import_act = QAction("Import Campaign Dataset...", self)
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

        theme_menu = view_menu.addMenu("Theme")
        theme_group = QActionGroup(self)
        theme_group.setExclusive(True)

        self.dark_theme_act = QAction("Dark Mode", self, checkable=True)
        self.light_theme_act = QAction("Light Mode", self, checkable=True)
        self.dark_theme_act.setChecked(self._theme == "dark")
        self.light_theme_act.setChecked(self._theme != "dark")
        theme_group.addAction(self.dark_theme_act)
        theme_group.addAction(self.light_theme_act)
        theme_menu.addAction(self.dark_theme_act)
        theme_menu.addAction(self.light_theme_act)

        self.dark_theme_act.triggered.connect(lambda: self.set_theme("dark"))
        self.light_theme_act.triggered.connect(lambda: self.set_theme("light"))

    def set_theme(self, theme: str) -> None:
        """Switch between high-contrast ``dark`` and ``light`` themes at runtime."""
        self._theme = theme
        app = QApplication.instance()
        if isinstance(app, QApplication):
            apply_theme(app, theme)
        self.dark_theme_act.setChecked(theme == "dark")
        self.light_theme_act.setChecked(theme != "dark")
        # Refresh active canvases with updated Matplotlib rcParams
        for canvas_attr in ("mesh_canvas", "field_canvas", "strip_canvas"):
            for tab in (self.case_tab, self.viz_tab):
                canvas = getattr(tab, canvas_attr, None)
                if canvas is not None:
                    canvas.figure.set_facecolor(mpl.rcParams["figure.facecolor"])
                    canvas.draw()
        self.state.emit_log(f"[Workbench] Switched theme to {theme} mode.")

    def _build_status_bar(self) -> None:
        self.statusBar().showMessage("Ready")

    def _connect_signals(self) -> None:
        self.state.log_message.connect(self._append_log)
        self.state.status_message.connect(self.statusBar().showMessage)

    def _append_log(self, msg: str) -> None:
        self.log_text.appendPlainText(msg)

    def _on_save_single_run(self) -> None:
        self.viz_tab.save_run()

    def _on_load_single_run(self) -> None:
        self.tabs.setCurrentWidget(self.viz_tab)
        self.viz_tab._on_load_npz()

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
    theme = detect_system_theme(app)
    apply_theme(app, theme)

    win = WorkbenchWindow(theme=theme)
    win.show()
    return int(app.exec())


if __name__ == "__main__":
    raise SystemExit(main())
