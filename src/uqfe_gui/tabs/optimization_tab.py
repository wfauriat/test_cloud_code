"""Robust & Bayesian Optimization tab for the UQ-FE Qt Workbench."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)
from scipy import optimize as sp_optimize

from uqfe_gui.canvas import MplCanvas
from uqfe_gui.state import WorkbenchState
from uqfe_gui.workers import TaskManager
from uqkit.optimization import (
    BayesOptResult,
    RiskMeasure,
    RobustOptResult,
    _sample_sobol_box,
    _sample_uncertain_qmc,
    compute_risk,
    empirical_cvar,
    empirical_var,
    robust_bayesian_optimize,
    robust_saa_optimize,
)
from uqkit.space import Parameter, ParameterSpace


class _SurrogateObjectiveWrapper:
    """Adapter mapping active-space inputs ``(n, space.dim)`` to a scalar surrogate."""

    def __init__(
        self,
        surrogate: Any,
        space: ParameterSpace,
        dataset_param_names: list[str] | None = None,
        maximize: bool = False,
    ) -> None:
        self.surrogate = surrogate
        self.space = space
        self.dataset_param_names = dataset_param_names or list(space.names)
        self.sign = -1.0 if maximize else 1.0
        self._active_names = list(space.names)
        self._fixed_defaults = {
            p.name: float(p.default if p.default is not None else 0.0)
            for p in space.parameters
            if p.role == "fixed"
        }

    def _expand_batch(self, x_active: np.ndarray) -> np.ndarray:
        arr = np.asarray(x_active, dtype=np.float64)
        if arr.ndim == 1:
            arr = arr[None, :]
        if self.dataset_param_names == self._active_names:
            return arr
        n = arr.shape[0]
        idx_map = {name: i for i, name in enumerate(self._active_names)}
        full = np.empty((n, len(self.dataset_param_names)), dtype=np.float64)
        for j, name in enumerate(self.dataset_param_names):
            if name in idx_map:
                full[:, j] = arr[:, idx_map[name]]
            else:
                full[:, j] = self._fixed_defaults.get(name, 0.0)
        return full

    def predict_raw(self, x_active: np.ndarray) -> np.ndarray:
        x_in = self._expand_batch(x_active)
        try:
            out = self.surrogate.predict(x_in, return_std=False)
        except TypeError:
            out = self.surrogate.predict(x_in)
        if isinstance(out, tuple):
            out = out[0]
        return np.asarray(out, dtype=np.float64).ravel()

    def __call__(self, x_active: np.ndarray) -> np.ndarray:
        return self.sign * self.predict_raw(x_active)


@dataclass
class _OptBundle:
    """Combined robust optimization result, nominal comparison, and scenario samples."""

    result: RobustOptResult | BayesOptResult
    design_names: list[str]
    x_robust: np.ndarray
    x_nominal: np.ndarray
    y_robust: np.ndarray
    y_nominal: np.ndarray
    metrics_robust: dict[str, float]
    metrics_nominal: dict[str, float]
    convergence: np.ndarray
    maximize: bool
    solver_label: str


class OptimizationTab(QWidget):
    """Tab for robust SAA and Bayesian optimization under uncertainty."""

    def __init__(
        self,
        state: WorkbenchState,
        tasks: TaskManager,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.state = state
        self.tasks = tasks
        self._last_bundle: _OptBundle | None = None

        self._build_ui()
        self._connect_signals()
        self._refresh_objectives()
        self._refresh_space_table()

    def _build_ui(self) -> None:
        root = QHBoxLayout(self)
        splitter = QSplitter(Qt.Orientation.Horizontal)
        root.addWidget(splitter)

        # Left control panel
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)

        # 1. Objective & Parameter Roles
        obj_group = QGroupBox("Objective && Parameter Roles")
        obj_layout = QVBoxLayout(obj_group)

        obj_form = QFormLayout()
        self.obj_combo = QComboBox()
        obj_form.addRow("Objective Surrogate:", self.obj_combo)

        self.direction_combo = QComboBox()
        self.direction_combo.addItems(["Minimize", "Maximize"])
        obj_form.addRow("Direction:", self.direction_combo)
        obj_layout.addLayout(obj_form)

        self.role_table = QTableWidget(0, 3)
        self.role_table.setHorizontalHeaderLabels(["Parameter", "Role", "Bounds / Default"])
        header = self.role_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        obj_layout.addWidget(self.role_table)
        left_layout.addWidget(obj_group)

        # 2. Risk & Solver Settings
        cfg_group = QGroupBox("Risk Measure && Solver")
        cfg_form = QFormLayout(cfg_group)

        self.risk_combo = QComboBox()
        self.risk_combo.addItems(["cvar", "var", "mean_std", "mean"])
        cfg_form.addRow("Risk Measure:", self.risk_combo)

        self.alpha_spin = QDoubleSpinBox()
        self.alpha_spin.setRange(0.50, 0.999)
        self.alpha_spin.setSingleStep(0.01)
        self.alpha_spin.setDecimals(3)
        self.alpha_spin.setValue(0.95)
        cfg_form.addRow("Quantile \u03b1 (VaR/CVaR):", self.alpha_spin)

        self.kappa_spin = QDoubleSpinBox()
        self.kappa_spin.setRange(0.0, 10.0)
        self.kappa_spin.setSingleStep(0.25)
        self.kappa_spin.setDecimals(2)
        self.kappa_spin.setValue(1.0)
        cfg_form.addRow("Weight \u03ba (mean+\u03ba\u00b7std):", self.kappa_spin)

        self.solver_combo = QComboBox()
        self.solver_combo.addItems(
            [
                "SAA (CRN Sobol)",
                "Bayesian Optimization (EI)",
                "Bayesian Optimization (LCB)",
                "Bayesian Optimization (PI)",
            ]
        )
        cfg_form.addRow("Solver:", self.solver_combo)

        self.scenarios_spin = QSpinBox()
        self.scenarios_spin.setRange(8, 4096)
        self.scenarios_spin.setSingleStep(32)
        self.scenarios_spin.setValue(128)
        cfg_form.addRow("CRN Scenarios:", self.scenarios_spin)

        self.budget_spin = QSpinBox()
        self.budget_spin.setRange(2, 200)
        self.budget_spin.setValue(15)
        cfg_form.addRow("BO Iterations / Restarts:", self.budget_spin)

        self.seed_spin = QSpinBox()
        self.seed_spin.setRange(0, 999999)
        self.seed_spin.setValue(42)
        cfg_form.addRow("Seed:", self.seed_spin)

        left_layout.addWidget(cfg_group)

        # 3. Run button & readout
        self.run_btn = QPushButton("Run Optimization")
        self.run_btn.setStyleSheet("font-weight: bold;")
        left_layout.addWidget(self.run_btn)

        self.readout_label = QLabel("Optimal Design: (not run)")
        self.readout_label.setWordWrap(True)
        left_layout.addWidget(self.readout_label)

        self.comp_table = QTableWidget(0, 3)
        self.comp_table.setHorizontalHeaderLabels(["Metric", "Nominal Design", "Robust Design"])
        self.comp_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        left_layout.addWidget(self.comp_table, stretch=1)

        # Right plot panel
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        self.canvas = MplCanvas(figsize=(7.5, 6.0), dpi=100, with_toolbar=True)
        right_layout.addWidget(self.canvas, stretch=1)

        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        splitter.setSizes([430, 670])

    def _connect_signals(self) -> None:
        self.state.space_updated.connect(self._on_space_updated)
        self.state.surrogate_updated.connect(self._on_surrogate_updated)
        self.run_btn.clicked.connect(self._on_run_optimization)

    def _on_space_updated(self, _space: Any) -> None:
        self._refresh_space_table()

    def _on_surrogate_updated(self, name: str, _surrogate: Any) -> None:
        if not name.startswith("field:"):
            self._refresh_objectives()

    def _refresh_objectives(self) -> None:
        curr = self.obj_combo.currentText()
        self.obj_combo.clear()
        names = list(self.state.scalar_surrogates.keys())
        self.obj_combo.addItems(names)
        if curr and curr in names:
            self.obj_combo.setCurrentText(curr)

    def _refresh_space_table(self) -> None:
        space = self.state.parameter_space
        if space is None:
            self.role_table.setRowCount(0)
            return
        params = space.parameters
        self.role_table.setRowCount(len(params))
        has_design = any(p.role == "design" for p in params)
        for row, p in enumerate(params):
            name_it = QTableWidgetItem(p.name)
            name_it.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
            self.role_table.setItem(row, 0, name_it)

            role_cb = QComboBox()
            role_cb.addItems(["design", "uncertain", "fixed"])
            if p.role in ("design", "uncertain", "fixed"):
                role_cb.setCurrentText(p.role)
            elif not has_design and row == 0:
                role_cb.setCurrentText("design")
                has_design = True
            else:
                role_cb.setCurrentText("uncertain")
            self.role_table.setCellWidget(row, 1, role_cb)

            lo, hi = p.bounds
            info = f"[{lo:.4g}, {hi:.4g}] (def={p.default:.4g})"
            info_it = QTableWidgetItem(info)
            info_it.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
            self.role_table.setItem(row, 2, info_it)

    def _build_opt_space(self) -> ParameterSpace:
        base_space = self.state.parameter_space
        if base_space is None or len(base_space.parameters) == 0:
            raise ValueError("No ParameterSpace available in WorkbenchState.")

        updated_params: list[Parameter] = []
        for row, p in enumerate(base_space.parameters):
            cb = self.role_table.cellWidget(row, 1)
            role = cb.currentText() if isinstance(cb, QComboBox) else p.role
            if role not in ("design", "uncertain", "fixed"):
                role = "uncertain"
            updated_params.append(
                Parameter(
                    name=p.name,
                    distribution=p.distribution,
                    params=dict(p._dist_params),
                    role=role,  # type: ignore[arg-type]
                    default=p.default,
                )
            )
        opt_space = ParameterSpace(updated_params)
        if not any(p.role == "design" for p in opt_space.active_parameters):
            raise ValueError("Mark at least one parameter as 'design' before running optimization.")
        for p in opt_space.active_parameters:
            if p.role == "design":
                lo, hi = p.bounds
                if not np.isfinite(lo) or not np.isfinite(hi):
                    raise ValueError(
                        f"Design parameter {p.name!r} must have finite bounds (uniform or truncnormal)."
                    )
        return opt_space

    def _on_run_optimization(self) -> None:
        obj_name = self.obj_combo.currentText()
        if not obj_name or obj_name not in self.state.scalar_surrogates:
            QMessageBox.warning(self, "Optimization", "Select a fitted scalar surrogate objective.")
            return
        surrogate = self.state.scalar_surrogates[obj_name]

        try:
            opt_space = self._build_opt_space()
        except Exception as exc:
            QMessageBox.warning(self, "Optimization Setup Error", str(exc))
            return

        maximize = self.direction_combo.currentText() == "Maximize"
        risk: RiskMeasure = self.risk_combo.currentText()  # type: ignore[assignment]
        alpha = float(self.alpha_spin.value())
        kappa = float(self.kappa_spin.value())
        solver_label = self.solver_combo.currentText()
        n_scenarios = int(self.scenarios_spin.value())
        budget = int(self.budget_spin.value())
        seed = int(self.seed_spin.value())
        ds_names = (
            list(self.state.dataset.param_names)
            if self.state.dataset is not None and self.state.dataset.param_names
            else [p.name for p in opt_space.parameters]
        )

        self.run_btn.setEnabled(False)
        self.readout_label.setText(f"Running {solver_label}...")
        self.state.emit_status(f"Running {solver_label} on {obj_name}...")

        def _worker() -> _OptBundle:
            wrapper = _SurrogateObjectiveWrapper(
                surrogate=surrogate,
                space=opt_space,
                dataset_param_names=ds_names,
                maximize=maximize,
            )

            if solver_label == "SAA (CRN Sobol)":
                res: RobustOptResult | BayesOptResult = robust_saa_optimize(
                    wrapper,
                    opt_space,
                    risk=risk,
                    kappa=kappa,
                    alpha=alpha,
                    n_scenarios=n_scenarios,
                    n_restarts=max(2, min(budget, 12)),
                    seed=seed,
                )
                x_robust = res.x_opt
                hist_vals = np.array([h["risk"] for h in res.history], dtype=np.float64)
                if maximize:
                    hist_vals = -hist_vals
            else:
                acq_map = {
                    "Bayesian Optimization (EI)": "ei",
                    "Bayesian Optimization (LCB)": "lcb",
                    "Bayesian Optimization (PI)": "pi",
                }
                acq = acq_map[solver_label]
                res = robust_bayesian_optimize(
                    wrapper,
                    opt_space,
                    risk=risk,
                    kappa_risk=kappa,
                    alpha=alpha,
                    n_scenarios=n_scenarios,
                    n_iter=budget,
                    acq=acq,  # type: ignore[arg-type]
                    seed=seed,
                )
                x_robust = res.x_best
                hist_vals = -res.y_hist if maximize else res.y_hist.copy()

            # Compute convergence curve (best-so-far)
            if hist_vals.size > 0:
                conv = np.maximum.accumulate(hist_vals) if maximize else np.minimum.accumulate(hist_vals)
            else:
                conv = np.array([0.0], dtype=np.float64)

            # Evaluate Nominal vs Robust over identical CRN uncertain scenarios
            active = opt_space.active_parameters
            design_idx = [i for i, p in enumerate(active) if p.role == "design"]
            uncertain_idx = [i for i, p in enumerate(active) if p.role == "uncertain"]
            design_params = [active[i] for i in design_idx]
            uncertain_params = [active[i] for i in uncertain_idx]
            design_names = [p.name for p in design_params]
            design_bounds = [(float(p.bounds[0]), float(p.bounds[1])) for p in design_params]
            lows = np.array([b[0] for b in design_bounds], dtype=np.float64)
            highs = np.array([b[1] for b in design_bounds], dtype=np.float64)

            # Nominal deterministic optimization at uncertain defaults
            nom_template = np.empty((1, opt_space.dim), dtype=np.float64)
            for i in uncertain_idx:
                nom_template[0, i] = float(active[i].default)

            def _nom_obj(xd: np.ndarray) -> float:
                x_row = nom_template.copy()
                x_row[0, design_idx] = np.clip(xd, lows, highs)
                return float(wrapper(x_row)[0])

            starts = [0.5 * (lows + highs)]
            if len(design_bounds) > 0:
                extra = _sample_sobol_box(design_bounds, n=4, seed=seed)
                starts.extend(extra[k] for k in range(extra.shape[0]))
            x_nom = starts[0]
            best_nom = float("inf")
            for s0 in starts:
                opt_nom = sp_optimize.minimize(_nom_obj, s0, method="L-BFGS-B", bounds=design_bounds)
                if float(opt_nom.fun) < best_nom:
                    best_nom = float(opt_nom.fun)
                    x_nom = np.clip(np.asarray(opt_nom.x, dtype=np.float64), lows, highs)

            # CRN scenario matrix on physical objective
            if uncertain_params:
                u_scen = _sample_uncertain_qmc(uncertain_params, n_scenarios=n_scenarios, seed=seed)
            else:
                u_scen = np.empty((1, 0), dtype=np.float64)

            def _eval_scenarios(xd: np.ndarray) -> np.ndarray:
                x_mat = np.empty((u_scen.shape[0], opt_space.dim), dtype=np.float64)
                if uncertain_idx:
                    x_mat[:, uncertain_idx] = u_scen
                x_mat[:, design_idx] = xd[None, :]
                return wrapper.predict_raw(x_mat)

            y_rob = _eval_scenarios(x_robust)
            y_nom = _eval_scenarios(x_nom)

            def _metrics(y: np.ndarray) -> dict[str, float]:
                y_risk_in = -y if maximize else y
                r_val = compute_risk(y_risk_in, risk=risk, kappa=kappa, alpha=alpha)
                return {
                    "risk": float(-r_val if maximize else r_val),
                    "mean": float(np.mean(y)),
                    "std": float(np.std(y, ddof=1 if y.size > 1 else 0)),
                    "var": float(empirical_var(y, alpha=alpha)),
                    "cvar": float(empirical_cvar(y, alpha=alpha)),
                }

            return _OptBundle(
                result=res,
                design_names=design_names,
                x_robust=x_robust,
                x_nominal=x_nom,
                y_robust=y_rob,
                y_nominal=y_nom,
                metrics_robust=_metrics(y_rob),
                metrics_nominal=_metrics(y_nom),
                convergence=conv,
                maximize=maximize,
                solver_label=solver_label,
            )

        def _on_ok(bundle: _OptBundle) -> None:
            self._last_bundle = bundle
            self.state.optimization_result = bundle.result
            self._populate_results(bundle)
            self._plot_results(bundle)
            self.state.emit_status("Optimization complete.")

        def _on_err(err: str) -> None:
            self.readout_label.setText("Optimization failed.")
            self.state.emit_log(f"[Optimization] Error:\n{err}")
            QMessageBox.critical(self, "Optimization Error", err)

        self.tasks.submit(
            _worker,
            name="optimization",
            on_result=_on_ok,
            on_error=_on_err,
            on_finished=lambda: self.run_btn.setEnabled(True),
        )

    def _populate_results(self, bundle: _OptBundle) -> None:
        rob_str = ", ".join(
            f"{n}={v:.5g}" for n, v in zip(bundle.design_names, bundle.x_robust, strict=True)
        )
        nom_str = ", ".join(
            f"{n}={v:.5g}" for n, v in zip(bundle.design_names, bundle.x_nominal, strict=True)
        )
        self.readout_label.setText(
            f"Robust x*: {rob_str}\nNominal x0: {nom_str}\n"
            f"Evaluations: {bundle.result.n_evals}"
        )

        rows = [
            ("Risk", "risk"),
            ("Mean", "mean"),
            ("Std", "std"),
            ("VaR", "var"),
            ("CVaR", "cvar"),
        ]
        self.comp_table.setRowCount(len(rows))
        for r, (label, key) in enumerate(rows):
            items = [
                label,
                f"{bundle.metrics_nominal[key]:.6g}",
                f"{bundle.metrics_robust[key]:.6g}",
            ]
            for c, txt in enumerate(items):
                it = QTableWidgetItem(txt)
                it.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
                self.comp_table.setItem(r, c, it)

        self.state.emit_log(
            f"[Optimization] ({bundle.solver_label}) Robust x*=[{rob_str}], "
            f"Risk={bundle.metrics_robust['risk']:.5g} vs Nominal={bundle.metrics_nominal['risk']:.5g}"
        )

    def _plot_results(self, bundle: _OptBundle) -> None:
        self.canvas.clear()
        fig = self.canvas.figure

        ax1 = fig.add_subplot(1, 2, 1)
        iters = np.arange(1, bundle.convergence.size + 1)
        ax1.plot(iters, bundle.convergence, marker="o", markersize=3, linewidth=1.6, color="#2563eb")
        ax1.set_xlabel("Evaluation")
        ax1.set_ylabel("Best-so-far Objective / Risk")
        ax1.set_title("Optimization Convergence")
        ax1.grid(True, alpha=0.3)

        ax2 = fig.add_subplot(1, 2, 2)
        if bundle.y_robust.size > 1:
            ax2.hist(
                bundle.y_nominal,
                bins=20,
                density=True,
                alpha=0.45,
                color="#9ca3af",
                label="Nominal",
            )
            ax2.hist(
                bundle.y_robust,
                bins=20,
                density=True,
                alpha=0.65,
                color="#2563eb",
                label="Robust",
            )
        else:
            ax2.axvline(bundle.y_nominal[0], color="#6b7280", linestyle="--", label="Nominal")
            ax2.axvline(bundle.y_robust[0], color="#2563eb", linewidth=2.0, label="Robust")
        ax2.axvline(
            bundle.metrics_robust["mean"],
            color="#111827",
            linewidth=1.3,
            linestyle="-",
            label="Robust Mean",
        )
        ax2.axvline(
            bundle.metrics_robust["cvar"],
            color="#dc2626",
            linewidth=1.3,
            linestyle="--",
            label="Robust CVaR",
        )
        ax2.set_xlabel(self.obj_combo.currentText() or "Objective")
        ax2.set_ylabel("Density")
        ax2.set_title("Risk Distribution (CRN Scenarios)")
        ax2.legend(fontsize=8)
        ax2.grid(True, alpha=0.3)

        fig.suptitle(f"{bundle.solver_label} — Nominal vs Robust", fontsize=11)
        self.canvas.draw()
