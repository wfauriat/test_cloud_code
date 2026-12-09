# Build Log

Tracks timestamps, compute/agent effort, architectural decisions, failures, and gate checkpoints on branch `uqfe-autom`.

## Environment
- Date initialized: 2026-12-09T10:36:58Z
- VM hardware: 2 vCPU, 7.8 GiB RAM, Ubuntu 24.04, Python 3.12.16, `uv` environment
- Branch: `uqfe-autom`
- Swarm worker baseline model: `gemini-4-hydrogen-medium` (changes gated by user)

## Chronological Log

| Timestamp (UTC) | Phase | Agent | Model | Wall (s) | Notes |
|---|---|---|---|---:|---|
| 2026-12-09T10:36:58Z | G0-env | coordinator | coordinator | 42 | Inspected VM, initialized `uv` project, package skeletons (`ufe`, `uqkit`, `uqfe_adapter`), isolation tests, and telemetry logger. |
| 2026-12-09T10:40:27Z | G1 | coordinator | coordinator | 35 | Launched Wave 1: `ufe-mesh`, `ufe-fem`, `uqkit-core` on `gemini-4-hydrogen-medium`. |
| 2026-12-09T10:43:01Z | G1 | ufe-mesh | gemini-4-hydrogen-medium | 169 | Built topology-preserving DFG O-grid/multi-block P2/P1 mesh generator (coarse/campaign/fine) + curved projection + unit square/annulus generators (8 tests). |
| 2026-12-09T10:42:55Z | G1 | ufe-fem | gemini-4-hydrogen-medium | 148 | Built isoparametric P2/P1 Taylor-Hood elements, assembly, BCs, and MMS suite (Poisson L2=2.999/H1=1.997, Stokes u L2=2.997/H1=1.997/p L2=2.011, curved annulus L2=3.023 vs straight 2.022). |
| 2026-12-09T10:44:13Z | G1 | uqkit-core | gemini-4-hydrogen-medium | 225 | Built ParameterSpace, resumable StudyDataset/Runner, DoE, WeightedPOD, ARD GP, PCE, FieldSurrogate, CV metrics (7 tests). |
| 2026-12-09T10:45:02Z | G1-gate | coordinator | coordinator | 35 | Integrated check passed (`ufe-mesh` + `ufe-fem` assemble campaign mesh in 44ms), 22/22 tests passed in 5.30s, `ruff` clean, Wave 1 workers closed. |
| 2026-12-09T10:51:07Z | G2 | coordinator | coordinator | 35 | Launched Wave 2: `ufe-steady`, `ufe-unsteady`, `uqkit-sa-cal` on `gemini-4-hydrogen-medium`. |
| 2026-12-09T10:54:00Z | G2 | ufe-steady | gemini-4-hydrogen-medium | 176 | Steady Picard+Newton solver + consistent weak-residual QoIs (`cpu=19.3s`, ~19 tool calls). Kovasznay orders `u_L2=3.053/u_H1=1.997/p_L2=2.050`. DFG 2D-1 fine hits all 4 S&T 1996 intervals (`C_D=5.57995, C_L=0.010613, L_a=0.084565, dp=0.117342`). |
| 2026-12-09T10:56:43Z | G2 | uqkit-sa-cal | gemini-4-hydrogen-medium | 331 | Sobol+bootstrap CIs, Morris, field Sobol maps, Laplace + adaptive MH/ensemble MCMC calibration with surrogate variance (`cpu=7.9s`, ~16 tool calls). Ishigami & conjugate linear-Gaussian exact recovery (`R_hat<=1.0055`). |
| 2026-12-09T10:59:00Z | G2 | ufe-unsteady | gemini-4-hydrogen-medium | 485 | Pre-factored BDF2-AB2 unsteady solver, config-hash & exact restart checkpoints, blow-up detection, Taylor-Green O(dt^2), DFG 2D-2 (4/4 fast tests pass in 46.2s, `cpu=40.2s`). Parked without board post; coordinator fixed 3 ruff items. |
| 2026-12-09T11:15:30Z | G2-gate | coordinator | coordinator | 490 | Full fast suite 36/36 passed in 52.11s (`cpu=53.7s`), `ruff` clean, Wave 2 workers closed. DFG 2D-2 `fine` (`331.5s`, `cpu=687s`) hit 3/4 S&T intervals (`C_D,max=3.2213, St=0.3004, dp=2.4791`); `C_L,max=0.9708` (~1.9% below 0.99, needs tighter near-wake resolution / `verify` level). |
| 2026-12-09T11:22:19Z | G3 | coordinator | coordinator | 35 | Launched Wave 3: `ufe-param-adapter` and `study-steady` on `gemini-4-hydrogen-medium`. |
| 2026-12-09T11:26:01Z | G3 | ufe-param-adapter | gemini-4-hydrogen-medium | 235 | Parametrised geometry/inflow (`108/108` corners identical `topology_hash`, `min_detJ=2.80e-5`), phase-independent periodic outputs, multiprocessing-safe `uqfe_adapter`, `"verify"` mesh level (`11,840` tris), 20/20 tests in 8.93s (`cpu=25.0s`, ~23 tool calls). |
| 2026-12-09T11:30:02Z | G3 | study-steady | gemini-4-hydrogen-medium | 472 | End-to-end 4-param steady UQ study: 80/80 Sobol runs on `campaign`, scalar+field $Q^2 \ge 0.990$, Re=20 similarity to $3.6\times 10^{-15}$, no-inverse-crime MCMC calibration on 12 `fine` truths (94.4% coverage, $\hat{R}\le 1.028$), 5 figures + `docs/STUDY_STEADY.md` (`cpu=116.0s`, ~21 tool calls). |
| 2026-12-09T11:31:30Z | G3-gate | coordinator | coordinator | 75 | Full fast suite passed (46/46 in 52.30s), `ruff` clean, Wave 3 workers closed, pushed to `uqfe-autom` (`a6df89f`). |
| 2026-12-09T11:43:14Z | G4 | coordinator | coordinator | 35 | Launched Wave 4: `study-unsteady` and `docs-polish` on `gemini-4-hydrogen-medium`. |
| 2026-12-09T11:45:47Z | G4 | docs-polish | gemini-4-hydrogen-medium | 144 | Delivered `README.md`, `docs/DESIGN.md` (all 9 open questions), `docs/VERIFICATION.md`, and `scripts/benchmark_scaling.py` (1 vs 2 worker speedup 1.26x with `OPENBLAS_NUM_THREADS=1`; `cpu=25.0s`, 30 tool calls). |
| 2026-12-09T12:29:14Z | G5 | coordinator | coordinator | 25 | Launched Wave 5 stretch (user-approved subset): `uqkit-robust-opt` and `ufe-stability-derivs` on `gemini-4-hydrogen-medium` (no multi-fidelity). |
| 2026-12-09T12:31:54Z | G5 | uqkit-robust-opt | gemini-4-hydrogen-medium | 161 | Delivered `src/uqkit/optimization.py` (mean-std, VaR, CVaR, SAA CRN, GP BO EI/LCB/PI) + `tests/test_uqkit_opt.py` (11/11 passed, `cpu=20.0s`, 18 tool calls). |
| 2026-12-09T12:33:31Z | G5 | ufe-stability-derivs | gemini-4-hydrogen-medium | 245 | Delivered `src/ufe/derivatives.py` (exact implicit sensitivities `<1e-5` vs FD) & `src/ufe/stability.py` (ARPACK Hopf onset `campaign` `Re_c=51.17`, `St_c=0.2629`) + `tests/test_stability_derivs.py` (5/5 passed, `cpu=83.0s`, 21 tool calls). |
| 2026-12-09T12:50:51Z | G4 | study-unsteady | gemini-4-hydrogen-medium | 4057 | End-to-end 3-param periodic UQ study: 28/28 `campaign` runs `OK`, Hopf probes bracket `Re_c ~ 45-55`, phase-independent field $Q^2 \ge 0.98$ vs raw snapshot `0.923` (5.4x RMSE), Re=100 similarity verified, no-inverse-crime MCMC calibration on 4 `fine` truths (75.0%/83.3% coverage), 6 figures + `docs/STUDY_UNSTEADY.md` (`cpu=4878s`, ~32 tool calls). |
| 2026-12-09T12:52:00Z | G4-G5-gate | coordinator | coordinator | 90 | Final integrated fast test suite (58/58 in 80.69s) + `ruff` clean, all 12 swarm workers closed (`0` live), pushed Gate G4+G5 commit (`e72d32e`). |
| 2026-12-09T12:56:39Z | G6 | coordinator | coordinator | 75 | Added `PySide6 6.12.1` optional `gui` extra + `uqfe-gui` entrypoint, scaffolded `src/uqfe_gui/{state,workers,canvas}.py`, launched Wave 6 (`gui-core-viz`, `gui-doe-surr`, `gui-cal-opt-pkg`) on `gemini-4-hydrogen-medium`. |
| 2026-12-09T12:58:49Z | G6 | gui-core-viz | gemini-4-hydrogen-medium | 144 | Built `CaseStudioTab`, `FlowVisualizerTab` (steady + unsteady scrubber/strip-charts), and 6-tab `WorkbenchWindow` (`app.py`); headless Qt + `ruff` clean (`cpu=6.0s`, 28 tool calls). |
| 2026-12-09T12:59:06Z | G6 | gui-cal-opt-pkg | gemini-4-hydrogen-medium | 152 | Built `CalibrationTab`, `OptimizationTab`, `tests/test_gui_headless.py` (6/6 passed in 6.26s), `scripts/build_gui_bundle.sh`, and `docs/GUI_GUIDE.md` (`cpu=18.5s`, 30 tool calls). |
| 2026-12-09T12:59:30Z | G6 | gui-doe-surr | gemini-4-hydrogen-medium | 174 | Built `DoEDatasetTab` (import/export `runs/*` + campaign runner) and `SurrogateSensitivityTab` (GP/PCE/FieldSurrogate CV, live slider explorer, Sobol/Morris + 2D field Sobol maps); headless smoke + `ruff` clean (`cpu=12.5s`, 36 tool calls). |
| 2026-12-09T13:00:10Z | G6-gate | coordinator | coordinator | 35 | Verified all 6 real tabs mount in `WorkbenchWindow` under `QT_QPA_PLATFORM=offscreen`, 6/6 GUI+isolation tests passed in 5.51s, `ruff` clean, all Wave 6 workers closed (`0` live), pushed to `uqfe-autom`. |
