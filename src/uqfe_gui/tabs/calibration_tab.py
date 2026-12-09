"""Bayesian Calibration tab for the UQ-FE Qt Workbench."""

from __future__ import annotations

from typing import Any

import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox,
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

from uqfe_gui.canvas import MplCanvas
from uqfe_gui.state import WorkbenchState
from uqfe_gui.workers import TaskManager
from uqkit.calibration import (
    CalibrationProblem,
    GaussianLikelihood,
    LaplaceResult,
    MCMCResult,
    check_empirical_coverage,
    laplace_posterior,
    mcmc_posterior,
    summarize_posterior,
)
from uqkit.space import Parameter, ParameterSpace


class _SurrogateForwardWrapper:
    """Multi-output forward wrapper over selected scalar surrogates."""

    def __init__(
        self,
        surrogates: list[tuple[str, Any]],
        space: ParameterSpace,
        dataset_param_names: list[str] | None = None,
    ) -> None:
        self.surrogates = surrogates
        self.space = space
        self.dataset_param_names = dataset_param_names or list(space.names)

    def _to_model_input(self, theta: np.ndarray) -> np.ndarray:
        x = np.asarray(theta, dtype=np.float64).ravel()
        if self.dataset_param_names == self.space.names:
            return x[None, :]
        full = self.space.to_dict(x)
        row = [float(full.get(name, 0.0)) for name in self.dataset_param_names]
        return np.array([row], dtype=np.float64)

    def __call__(self, theta: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        x_in = self._to_model_input(theta)
        means = np.empty(len(self.surrogates), dtype=np.float64)
        stds = np.zeros(len(self.surrogates), dtype=np.float64)
        for i, (_, surr) in enumerate(self.surrogates):
            try:
                out = surr.predict(x_in, return_std=True)
                if isinstance(out, tuple) and len(out) >= 2:
                    means[i] = float(np.asarray(out[0], dtype=np.float64).ravel()[0])
                    stds[i] = max(0.0, float(np.asarray(out[1], dtype=np.float64).ravel()[0]))
                else:
                    means[i] = float(np.asarray(out, dtype=np.float64).ravel()[0])
            except TypeError:
                out = surr.predict(x_in)
                if isinstance(out, tuple):
                    out = out[0]
                means[i] = float(np.asarray(out, dtype=np.float64).ravel()[0])
        return means, stds


class CalibrationTab(QWidget):
    """Tab for Bayesian parameter calibration (Laplace, Adaptive MH, Ensemble MCMC)."""

    def __init__(
        self,
        state: WorkbenchState,
        tasks: TaskManager,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.state = state
        self.tasks = tasks
        self._synthetic_truth: np.ndarray | None = None
        self._synthetic_names: list[str] = []
        self._last_result: LaplaceResult | MCMCResult | None = None

        self._build_ui()
        self._connect_signals()
        self._refresh_observables()

    def _build_ui(self) -> None:
        root = QHBoxLayout(self)
        splitter = QSplitter(Qt.Orientation.Horizontal)
        root.addWidget(splitter)

        # Left control panel
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)

        # 1. Observables & observations
        obs_group = QGroupBox("Observables && Data")
        obs_layout = QVBoxLayout(obs_group)

        self.obs_table = QTableWidget(0, 4)
        self.obs_table.setHorizontalHeaderLabels(["Use", "Observable", "y_obs", "sigma_obs"])
        header = self.obs_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        obs_layout.addWidget(self.obs_table)

        synth_row = QHBoxLayout()
        self.fine_mesh_check = QCheckBox("Use Fine Mesh FE Solver")
        self.fine_mesh_check.setToolTip(
            "Simulate noisy observations using the fine-mesh FE solver instead of the fitted surrogate."
        )
        self.synth_btn = QPushButton("Generate Synthetic Truth")
        synth_row.addWidget(self.fine_mesh_check)
        synth_row.addWidget(self.synth_btn)
        obs_layout.addLayout(synth_row)

        self.truth_label = QLabel("Synthetic truth: (none)")
        self.truth_label.setWordWrap(True)
        obs_layout.addWidget(self.truth_label)
        left_layout.addWidget(obs_group)

        # 2. Inference settings
        cfg_group = QGroupBox("Calibration Settings")
        cfg_form = QFormLayout(cfg_group)

        self.surr_var_check = QCheckBox("Include Surrogate Variance \u03a3_surr(\u03b8)")
        self.surr_var_check.setChecked(True)
        cfg_form.addRow(self.surr_var_check)

        self.engine_combo = QComboBox()
        self.engine_combo.addItems(["Adaptive MH MCMC", "Ensemble MCMC", "Laplace"])
        cfg_form.addRow("Engine:", self.engine_combo)

        self.chains_spin = QSpinBox()
        self.chains_spin.setRange(2, 32)
        self.chains_spin.setValue(4)
        cfg_form.addRow("Chains / Walkers:", self.chains_spin)

        self.samples_spin = QSpinBox()
        self.samples_spin.setRange(50, 20000)
        self.samples_spin.setSingleStep(100)
        self.samples_spin.setValue(600)
        cfg_form.addRow("Samples / Chain:", self.samples_spin)

        self.burnin_spin = QSpinBox()
        self.burnin_spin.setRange(0, 10000)
        self.burnin_spin.setSingleStep(50)
        self.burnin_spin.setValue(200)
        cfg_form.addRow("Burn-in:", self.burnin_spin)

        self.seed_spin = QSpinBox()
        self.seed_spin.setRange(0, 999999)
        self.seed_spin.setValue(42)
        cfg_form.addRow("Seed:", self.seed_spin)

        self.noise_scale_spin = QDoubleSpinBox()
        self.noise_scale_spin.setRange(1e-6, 10.0)
        self.noise_scale_spin.setDecimals(4)
        self.noise_scale_spin.setValue(0.02)
        self.noise_scale_spin.setToolTip("Default relative noise level for synthetic truth generation.")
        cfg_form.addRow("Synth Rel. Noise:", self.noise_scale_spin)

        left_layout.addWidget(cfg_group)

        # 3. Run button & diagnostics summary
        run_row = QHBoxLayout()
        self.run_btn = QPushButton("Run Calibration")
        self.run_btn.setStyleSheet("font-weight: bold;")
        run_row.addWidget(self.run_btn)
        left_layout.addLayout(run_row)

        self.diag_label = QLabel("Diagnostics: Ready")
        self.diag_label.setWordWrap(True)
        left_layout.addWidget(self.diag_label)

        # Posterior summary table
        self.summary_table = QTableWidget(0, 7)
        self.summary_table.setHorizontalHeaderLabels(
            ["Param", "Mean", "Std", "95% CI Low", "95% CI High", "R-hat", "ESS"]
        )
        self.summary_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        left_layout.addWidget(self.summary_table, stretch=1)

        # Right plot panel
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)

        plot_ctrl = QHBoxLayout()
        plot_ctrl.addWidget(QLabel("Plot View:"))
        self.plot_mode_combo = QComboBox()
        self.plot_mode_combo.addItems(["Marginals & Trace", "2D Pairwise Scatter"])
        plot_ctrl.addWidget(self.plot_mode_combo)
        plot_ctrl.addStretch(1)
        right_layout.addLayout(plot_ctrl)

        self.canvas = MplCanvas(figsize=(7.5, 6.0), dpi=100, with_toolbar=True)
        right_layout.addWidget(self.canvas, stretch=1)

        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        splitter.setSizes([430, 670])

    def _connect_signals(self) -> None:
        self.state.dataset_updated.connect(self._on_dataset_updated)
        self.state.surrogate_updated.connect(self._on_surrogate_updated)
        self.synth_btn.clicked.connect(self._on_generate_synthetic)
        self.run_btn.clicked.connect(self._on_run_calibration)
        self.engine_combo.currentTextChanged.connect(self._on_engine_changed)
        self.plot_mode_combo.currentTextChanged.connect(self._replot_last)

    def _on_engine_changed(self, text: str) -> None:
        is_mcmc = text != "Laplace"
        self.chains_spin.setEnabled(is_mcmc)
        self.burnin_spin.setEnabled(is_mcmc)

    def _on_dataset_updated(self, _dataset: Any) -> None:
        self._refresh_observables()

    def _on_surrogate_updated(self, name: str, _surrogate: Any) -> None:
        if not name.startswith("field:"):
            self._refresh_observables()

    def _refresh_observables(self) -> None:
        prev_state: dict[str, tuple[bool, str, str]] = {}
        for row in range(self.obs_table.rowCount()):
            chk_item = self.obs_table.item(row, 0)
            name_item = self.obs_table.item(row, 1)
            y_item = self.obs_table.item(row, 2)
            s_item = self.obs_table.item(row, 3)
            if name_item is not None:
                prev_state[name_item.text()] = (
                    chk_item.checkState() == Qt.CheckState.Checked if chk_item else True,
                    y_item.text() if y_item else "0.0",
                    s_item.text() if s_item else "0.05",
                )

        names = list(self.state.scalar_surrogates.keys())
        self.obs_table.setRowCount(len(names))
        for row, name in enumerate(names):
            checked, y_txt, s_txt = prev_state.get(name, (True, "0.0", "0.05"))
            if name not in prev_state and self.state.dataset is not None:
                if name in self.state.dataset.scalars:
                    _, y_ok = self.state.dataset.get_valid_scalars(name)
                    if y_ok.size > 0:
                        y_mean = float(np.mean(y_ok))
                        y_std = float(np.std(y_ok))
                        y_txt = f"{y_mean:.6g}"
                        s_txt = f"{max(1e-4, 0.05 * max(abs(y_mean), y_std, 1e-3)):.4g}"

            chk = QTableWidgetItem()
            chk.setFlags(Qt.ItemFlag.ItemIsUserCheckable | Qt.ItemFlag.ItemIsEnabled)
            chk.setCheckState(Qt.CheckState.Checked if checked else Qt.CheckState.Unchecked)
            self.obs_table.setItem(row, 0, chk)

            name_it = QTableWidgetItem(name)
            name_it.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
            self.obs_table.setItem(row, 1, name_it)
            self.obs_table.setItem(row, 2, QTableWidgetItem(y_txt))
            self.obs_table.setItem(row, 3, QTableWidgetItem(s_txt))

    def _resolve_space(self) -> ParameterSpace:
        if self.state.parameter_space is not None and self.state.parameter_space.dim > 0:
            return self.state.parameter_space
        if self.state.dataset is not None and len(self.state.dataset) > 0:
            X = self.state.dataset.X
            params = []
            for j, name in enumerate(self.state.dataset.param_names):
                lo = float(np.min(X[:, j]))
                hi = float(np.max(X[:, j]))
                if hi <= lo:
                    hi = lo + 1.0
                params.append(Parameter(name, "uniform", (lo, hi), role="calibrated"))
            return ParameterSpace(params)
        raise ValueError("No ParameterSpace or StudyDataset available in WorkbenchState.")

    def _selected_observables(self) -> tuple[list[tuple[str, Any]], list[float], list[float]]:
        selected: list[tuple[str, Any]] = []
        y_vals: list[float] = []
        sigmas: list[float] = []
        for row in range(self.obs_table.rowCount()):
            chk = self.obs_table.item(row, 0)
            if chk is None or chk.checkState() != Qt.CheckState.Checked:
                continue
            name = self.obs_table.item(row, 1).text()
            surr = self.state.scalar_surrogates.get(name)
            if surr is None:
                continue
            y_val = float(self.obs_table.item(row, 2).text())
            sigma = float(self.obs_table.item(row, 3).text())
            if sigma <= 0.0 or not np.isfinite(sigma):
                raise ValueError(f"sigma_obs for {name!r} must be positive and finite.")
            selected.append((name, surr))
            y_vals.append(y_val)
            sigmas.append(sigma)
        if not selected:
            raise ValueError("Select at least one fitted scalar surrogate observable.")
        return selected, y_vals, sigmas

    def _on_generate_synthetic(self) -> None:
        try:
            space = self._resolve_space()
            selected, _, _ = self._selected_observables()
        except Exception as exc:
            QMessageBox.warning(self, "Synthetic Truth", str(exc))
            return

        rng = np.random.default_rng(self.seed_spin.value() + 101)
        # Sample a true interior parameter point
        u_true = rng.uniform(0.2, 0.8, size=space.dim)
        theta_true = space.from_unit(u_true)
        rel_noise = float(self.noise_scale_spin.value())
        use_fine = self.fine_mesh_check.isChecked()
        regime = self.state.dataset_regime
        ds_names = (
            list(self.state.dataset.param_names)
            if self.state.dataset is not None and self.state.dataset.param_names
            else list(space.names)
        )

        self.synth_btn.setEnabled(False)
        self.truth_label.setText("Generating synthetic truth...")

        def _worker() -> tuple[np.ndarray, dict[str, tuple[float, float]]]:
            if use_fine:
                from uqfe_adapter.model import SteadyCylinderModel, UnsteadyCylinderModel

                param_dict = space.to_dict(theta_true)
                model = (
                    UnsteadyCylinderModel(level="fine", include_fields=False)
                    if regime == "unsteady"
                    else SteadyCylinderModel(level="fine", include_fields=False)
                )
                res = model(param_dict)
                if res.status.value != "OK":
                    raise RuntimeError(f"Fine mesh solver failed: {res.error_message}")
                raw_vals = {name: float(res.scalars[name]) for name, _ in selected if name in res.scalars}
            else:
                wrapper = _SurrogateForwardWrapper(selected, space, ds_names)
                mean_vec, _ = wrapper(theta_true)
                raw_vals = {name: float(mean_vec[i]) for i, (name, _) in enumerate(selected)}

            obs_out: dict[str, tuple[float, float]] = {}
            for name, val in raw_vals.items():
                sigma = max(1e-5, rel_noise * max(abs(val), 1e-2))
                noisy = float(val + rng.normal(0.0, sigma))
                obs_out[name] = (noisy, sigma)
            return theta_true, obs_out

        def _on_ok(payload: tuple[np.ndarray, dict[str, tuple[float, float]]]) -> None:
            t_vec, obs_out = payload
            self._synthetic_truth = t_vec
            self._synthetic_names = list(space.names)
            for row in range(self.obs_table.rowCount()):
                name = self.obs_table.item(row, 1).text()
                if name in obs_out:
                    y_val, sigma = obs_out[name]
                    self.obs_table.item(row, 2).setText(f"{y_val:.6g}")
                    self.obs_table.item(row, 3).setText(f"{sigma:.4g}")
            truth_str = ", ".join(f"{n}={v:.4g}" for n, v in zip(space.names, t_vec, strict=True))
            src_tag = "fine FE" if use_fine else "surrogate"
            self.truth_label.setText(f"Synthetic truth ({src_tag}): {truth_str}")
            self.state.emit_log(f"[Calibration] Generated synthetic truth ({src_tag}): {truth_str}")

        def _on_err(err: str) -> None:
            self.truth_label.setText("Synthetic truth generation failed.")
            QMessageBox.critical(self, "Synthetic Truth Error", err)

        self.tasks.submit(
            _worker,
            name="synthetic_truth",
            on_result=_on_ok,
            on_error=_on_err,
            on_finished=lambda: self.synth_btn.setEnabled(True),
        )

    def _on_run_calibration(self) -> None:
        try:
            space = self._resolve_space()
            selected, y_vals, sigmas = self._selected_observables()
        except Exception as exc:
            QMessageBox.warning(self, "Calibration Setup Error", str(exc))
            return

        include_surr_var = self.surr_var_check.isChecked()
        engine = self.engine_combo.currentText()
        n_chains = int(self.chains_spin.value())
        n_samples = int(self.samples_spin.value())
        burn_in = int(self.burnin_spin.value())
        seed = int(self.seed_spin.value())
        ds_names = (
            list(self.state.dataset.param_names)
            if self.state.dataset is not None and self.state.dataset.param_names
            else list(space.names)
        )

        self.run_btn.setEnabled(False)
        self.diag_label.setText(f"Running {engine}...")
        self.state.emit_status(f"Running {engine} calibration...")

        def _worker() -> LaplaceResult | MCMCResult:
            wrapper = _SurrogateForwardWrapper(selected, space, ds_names)
            obs_cov = np.array(sigmas, dtype=np.float64) ** 2
            likelihood = GaussianLikelihood(y_obs=y_vals, obs_cov=obs_cov)
            problem = CalibrationProblem(
                space=space,
                forward_model=wrapper,
                likelihood=likelihood,
                include_surrogate_variance=include_surr_var,
            )
            if engine == "Laplace":
                return laplace_posterior(problem, n_starts=5, seed=seed, n_samples=max(n_samples, 500))
            method = "ensemble" if engine == "Ensemble MCMC" else "adaptive_mh"
            return mcmc_posterior(
                problem,
                n_samples=n_samples,
                n_chains=n_chains,
                burn_in=burn_in,
                method=method,
                seed=seed,
            )

        def _on_ok(res: LaplaceResult | MCMCResult) -> None:
            self._last_result = res
            self.state.calibration_result = res
            self._populate_results(res)
            self._plot_results(res)
            self.state.emit_status("Calibration complete.")

        def _on_err(err: str) -> None:
            self.diag_label.setText("Calibration failed.")
            self.state.emit_log(f"[Calibration] Error:\n{err}")
            QMessageBox.critical(self, "Calibration Error", err)

        self.tasks.submit(
            _worker,
            name="calibration",
            on_result=_on_ok,
            on_error=_on_err,
            on_finished=lambda: self.run_btn.setEnabled(True),
        )

    def _populate_results(self, res: LaplaceResult | MCMCResult) -> None:
        summary = summarize_posterior(res.samples, names=res.names, ci_levels=(0.95,))
        ci_low, ci_high = summary.credible_intervals[0.95]

        cov_text = ""
        if self._synthetic_truth is not None and self._synthetic_names == res.names:
            cov = check_empirical_coverage(res.samples, self._synthetic_truth, level=0.95)
            n_cov = int(np.sum(cov.covered))
            cov_text = f" | 95% Truth Coverage: {n_cov}/{len(res.names)}"

        if isinstance(res, MCMCResult):
            diag = res.diagnostics
            max_rhat = float(np.nanmax(diag.r_hat))
            min_ess = float(np.nanmin(diag.ess))
            self.diag_label.setText(
                f"MCMC: max R-hat={max_rhat:.3f} | min ESS={min_ess:.0f} | "
                f"Accept={res.acceptance_rate:.1%}{cov_text}"
            )
            rhat_vals = diag.r_hat
            ess_vals = diag.ess
        else:
            self.diag_label.setText(
                f"Laplace MAP: log-post={res.map_log_posterior:.3f} | "
                f"starts={res.n_starts}{cov_text}"
            )
            rhat_vals = np.full(len(res.names), np.nan)
            ess_vals = np.full(len(res.names), float(res.samples.shape[0]))

        self.summary_table.setRowCount(len(res.names))
        for i, name in enumerate(res.names):
            vals = [
                name,
                f"{summary.mean[i]:.5g}",
                f"{summary.std[i]:.4g}",
                f"{ci_low[i]:.5g}",
                f"{ci_high[i]:.5g}",
                f"{rhat_vals[i]:.3f}" if np.isfinite(rhat_vals[i]) else "N/A",
                f"{ess_vals[i]:.0f}" if np.isfinite(ess_vals[i]) else "N/A",
            ]
            for c, txt in enumerate(vals):
                it = QTableWidgetItem(txt)
                it.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
                self.summary_table.setItem(i, c, it)

        self.state.emit_log(f"[Calibration] {self.diag_label.text()}")

    def _replot_last(self) -> None:
        if self._last_result is not None:
            self._plot_results(self._last_result)

    def _plot_results(self, res: LaplaceResult | MCMCResult) -> None:
        self.canvas.clear()
        fig = self.canvas.figure
        samples = res.samples
        d = samples.shape[1]
        names = res.names
        truth = (
            self._synthetic_truth
            if self._synthetic_truth is not None and self._synthetic_names == names
            else None
        )

        mode = self.plot_mode_combo.currentText()
        if mode == "2D Pairwise Scatter" and d >= 2:
            sub = samples[: min(samples.shape[0], 1500)]
            for i in range(d):
                for j in range(d):
                    ax = fig.add_subplot(d, d, i * d + j + 1)
                    if i == j:
                        ax.hist(samples[:, i], bins=25, density=True, alpha=0.7, color="#2563eb")
                        if truth is not None:
                            ax.axvline(truth[i], color="#dc2626", linestyle="--", linewidth=1.2)
                    elif i > j:
                        ax.scatter(sub[:, j], sub[:, i], s=6, alpha=0.35, color="#1d4ed8")
                        if truth is not None:
                            ax.axvline(truth[j], color="#dc2626", linestyle="--", linewidth=0.9)
                            ax.axhline(truth[i], color="#dc2626", linestyle="--", linewidth=0.9)
                    else:
                        ax.axis("off")
                        continue
                    if i == d - 1:
                        ax.set_xlabel(names[j], fontsize=8)
                    else:
                        ax.set_xticklabels([])
                    if j == 0 and i > 0:
                        ax.set_ylabel(names[i], fontsize=8)
                    elif i != j:
                        ax.set_yticklabels([])
                    ax.tick_params(labelsize=7)
            fig.suptitle("Posterior Pairwise Marginals", fontsize=11)
        else:
            is_mcmc = isinstance(res, MCMCResult)
            n_rows = 2 if is_mcmc else 1
            for j in range(d):
                ax = fig.add_subplot(n_rows, d, j + 1)
                ax.hist(samples[:, j], bins=30, density=True, alpha=0.72, color="#2563eb")
                ax.axvline(res.mean[j], color="#111827", linewidth=1.4, label="mean")
                if truth is not None:
                    ax.axvline(truth[j], color="#dc2626", linestyle="--", linewidth=1.4, label="true")
                ax.set_title(names[j], fontsize=9)
                ax.tick_params(labelsize=7)
                if j == 0:
                    ax.set_ylabel("Density", fontsize=8)
                    ax.legend(fontsize=7)

                if is_mcmc:
                    ax_tr = fig.add_subplot(n_rows, d, d + j + 1)
                    chains = res.chains
                    for c in range(min(chains.shape[0], 8)):
                        ax_tr.plot(chains[c, :, j], alpha=0.6, linewidth=0.8)
                    if truth is not None:
                        ax_tr.axhline(truth[j], color="#dc2626", linestyle="--", linewidth=1.0)
                    ax_tr.set_xlabel("Sample", fontsize=8)
                    ax_tr.tick_params(labelsize=7)
                    if j == 0:
                        ax_tr.set_ylabel("Trace", fontsize=8)
            fig.suptitle("Posterior Marginals & MCMC Traces" if is_mcmc else "Laplace Posterior Marginals", fontsize=11)

        self.canvas.draw()
