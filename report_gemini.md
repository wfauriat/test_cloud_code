# Telemetry Digest (Waves 0 → 6)

Consolidated record of wall-clock timestamps, VM compute (CPU), swarm worker effort, and code/documentation output volume across the full automated build on branch `uqfe-autom`.

> **Measurement Note on Tokens**: Raw platform LLM billing/token counters are not exposed inside the VM. Output-token figures below (`Est. Output Floor = delivered_bytes / 4`) represent a **lower bound** on completion tokens written to disk and exclude prompt context, reasoning tokens, and intermediate tool I/O. Full machine-readable event records live in [`docs/telemetry.jsonl`](telemetry.jsonl) and narrative notes in [`docs/BUILD_LOG.md`](BUILD_LOG.md).

---

## 1. Executive Summary (Waves 0 → 6)

| Metric | Value |
|---|---|
| Branch & Commit Range | `uqfe-autom` (`b7d03b8` → `eafa404`, 7 build commits) |
| Total Calendar Window (UTC) | `2026-12-09T10:36:58Z` → `2026-12-09T13:09:34Z` (**2h 32m 36s** elapsed, incl. human gates) |
| VM Hardware | 2 vCPUs, 7.8 GiB RAM, Ubuntu 24.04, Python 3.12.16 (`uv`) |
| Coordinator Model | `gemini-4-neon-medium` |
| Swarm Worker Model | `gemini-4-hydrogen-medium` (unchanged across all waves per user gate) |
| Total Swarm Workers Spawned | **15** (all cleanly terminated at wave gates; `0` live) |
| Aggregated Logged Agent-Wall | **8,098.2 s** (`6,996.2 s` workers + `1,102.0 s` coordinator) |
| Aggregated Logged VM CPU Time | **6,142.4 s** (**~1.71 CPU-hours**, ~79% spent in `study-unsteady`) |
| Delivered Code + Docs Volume | **~20,000 lines / ~760 KB** (+ 11 PNG figures, `uv.lock` excluded) |
| Est. Code/Doc Output Token Floor | **~190k tokens** *(code/docs written to disk only)* |
| Final Verification Status | **58 fast physics/UQ tests** (`80.69s`) + **6 headless Qt GUI tests** (`5.62s`), `ruff` clean |

---

## 2. Per-Wave Breakdown

| Wave / Gate | UTC Window | Commit | Workers (`hydrogen-medium`) | Worker Wall (s) | Coord Wall (s) | Logged CPU (s) | Net Insertions (git) | Key Deliverables |
|---|---|---|---:|---:|---:|---:|---:|---|
| **W0 (G0-env)** | `10:36:58Z` – `10:37:46Z` | `f76e42a` | 0 | 0.0 | 42.0 | 0.0 | +1,404 *(incl. `uv.lock`)* | `uv` env, package skeletons, isolation tests, telemetry logger |
| **W1 (G1)** | `10:40:12Z` – `10:45:22Z` | `25bd3ed` | 3 | 542.0 | 70.0 | 3.0 | +4,824 | DFG O-grid mesh (`ufe-mesh`), isoparametric $P_2/P_1$ FEM + MMS (`ufe-fem`), `uqkit` core (`uqkit-core`) |
| **W2 (G2)** | `10:50:54Z` – `11:16:13Z` | `b8eba17` | 3 | 992.0 *(session)* / 670.5 *(logged)* | 525.0 | 808.4 | +3,753 | Steady NS + DFG 2D-1 (`ufe-steady`), BDF2-AB2 unsteady + DFG 2D-2 (`ufe-unsteady`), Sobol/Morris/MCMC (`uqkit-sa-cal`) |
| **W3 (G3)** | `11:22:09Z` – `11:31:46Z` | `a6df89f` | 2 | 707.0 | 110.0 | 201.0 | +2,237 | Parametric geometry + `uqfe_adapter` (`ufe-param-adapter`), 4-param steady UQ study + 5 figs (`study-steady`) |
| **W4 (G4)** | `11:43:14Z` – `12:53:09Z` | `e72d32e` | 2 | 4,201.0 | 125.0 | 4,978.0 | +3,319 *(W4+W5)* | 3-param unsteady UQ study + 6 figs (`study-unsteady`), `README`/`DESIGN`/`VERIFICATION` + scaling (`docs-polish`) |
| **W5 (G5 stretch)** | `12:29:13Z` – `12:33:38Z` | `e72d32e` | 2 | 406.0 | 25.0 | 103.0 | *(in W4+W5)* | Robust opt / CVaR / BO (`uqkit-robust-opt`), implicit Newton derivs + ARPACK Hopf $\mathrm{Re}_c$ (`ufe-stability-derivs`) |
| **W6 (G6 GUI)** | `12:56:25Z` – `13:00:32Z` | `d7b3562` | 3 | 469.7 | 110.0 | 43.0 | +5,352 | PySide6 6-tab Qt workbench (`gui-core-viz`, `gui-doe-surr`, `gui-cal-opt-pkg`), headless tests, Unix bundler |
| **W6-polish** | `13:06:44Z` – `13:09:34Z` | `eafa404` | 0 | 0.0 | 95.0 | 6.0 | +525 | Dark/Light theme auto-detect + toggle, single-run `.npz` save/load (`runs/single_runs/`), `src/uqfe_gui/README.md` |

*(Note: In W2, `uqkit-sa-cal` logged pytest wall `9.5s` in `telemetry.jsonl` while its full worker session spanned `331s` (`10:51:07Z`–`10:56:38Z`); both are noted for transparency.)*

---

## 3. Per-Worker Detail Table

| # | Wave | Worker | Model | Start (UTC) | End (UTC) | Session Wall (s) | Logged CPU (s) | Tool Calls | Primary Output |
|---:|---|---|---|---|---|---:|---:|---:|---|
| 1 | W1 | `ufe-mesh` | `hydrogen-medium` | `10:40:12Z` | `10:43:01Z` | 169 | 0.0* | — | `geometry.py`, `mesh.py`, `test_mesh.py` (8 tests) |
| 2 | W1 | `ufe-fem` | `hydrogen-medium` | `10:40:27Z` | `10:42:55Z` | 148 | 0.0* | — | `elements.py`, `assembly.py`, `bc.py`, `test_fem_mms.py` (5 tests) |
| 3 | W1 | `uqkit-core` | `hydrogen-medium` | `10:40:28Z` | `10:44:13Z` | 225 | 3.0 | — | `space/dataset/doe/pod.py`, `surrogates/*`, `test_uqkit_core.py` (7 tests) |
| 4 | W2 | `ufe-steady` | `hydrogen-medium` | `10:50:54Z` | `10:54:00Z` | 176 | 19.3 | ~19 | `qoi.py`, `steady.py`, `test_steady_dfg.py` (DFG 2D-1 4/4) |
| 5 | W2 | `uqkit-sa-cal` | `hydrogen-medium` | `10:51:07Z` | `10:56:38Z` | 331 | 7.9 | ~16 | `sensitivity.py`, `calibration.py`, `test_uqkit_sa_cal.py` (6 tests) |
| 6 | W2 | `ufe-unsteady` | `hydrogen-medium` | `10:50:54Z` | `10:59:00Z` | ~485 | 40.2 | — | `io.py`, `unsteady.py`, `test_unsteady_dfg.py` (BDF2-AB2) |
| 7 | W3 | `ufe-param-adapter` | `hydrogen-medium` | `11:22:09Z` | `11:26:01Z` | 235 | 25.0 | ~23 | `parametric.py`, `periodic_stats.py`, `uqfe_adapter/model.py` |
| 8 | W3 | `study-steady` | `hydrogen-medium` | `11:22:10Z` | `11:30:02Z` | 472 | 116.0 | ~21 | `run_steady_study.py` (80 `campaign` + 12 `fine`), `STUDY_STEADY.md`, 5 PNGs |
| 9 | W4 | `docs-polish` | `hydrogen-medium` | `11:43:14Z` | `11:45:47Z` | 144 | 25.0 | 30 | `README.md`, `DESIGN.md`, `VERIFICATION.md`, `benchmark_scaling.py` |
| 10 | W4 | `study-unsteady` | `hydrogen-medium` | `11:43:14Z` | `12:50:51Z` | 4,057 | 4,878.0 | ~32 | `run_unsteady_study.py` (28 `campaign` + snapshots + 4 `fine`), `STUDY_UNSTEADY.md`, 6 PNGs |
| 11 | W5 | `uqkit-robust-opt` | `hydrogen-medium` | `12:29:13Z` | `12:31:54Z` | 161 | 20.0 | 18 | `optimization.py`, `test_uqkit_opt.py` (11 tests) |
| 12 | W5 | `ufe-stability-derivs` | `hydrogen-medium` | `12:29:13Z` | `12:33:31Z` | 245 | 83.0 | 21 | `derivatives.py`, `stability.py`, `test_stability_derivs.py` (5 tests) |
| 13 | W6 | `gui-core-viz` | `hydrogen-medium` | `12:56:25Z` | `12:58:49Z` | 144 | 6.0 | 28 | `app.py`, `case_tab.py`, `viz_tab.py` |
| 14 | W6 | `gui-cal-opt-pkg` | `hydrogen-medium` | `12:56:36Z` | `12:59:06Z` | 152 | 18.5 | 30 | `calibration_tab.py`, `optimization_tab.py`, `test_gui_headless.py`, `build_gui_bundle.sh`, `GUI_GUIDE.md` |
| 15 | W6 | `gui-doe-surr` | `hydrogen-medium` | `12:56:36Z` | `12:59:30Z` | 174 | 12.5 | 36 | `doe_tab.py`, `surrogate_sa_tab.py` |

*\*W1 workers `ufe-mesh` and `ufe-fem` did not wrap pytest in CPU timing (`1.06s` and `3.82s` wall respectively); CPU timing was mandated from W2 onward.*

---

## 4. Operational & Compute Observations

1. **Model Efficiency (`gemini-4-hydrogen-medium`)**: Every single code-writing worker (14 of 15 workers excluding the CFD-compute-bound `study-unsteady`) completed in **2.4 – 8.1 minutes** with zero retries or escalations, making `hydrogen-medium` an effective cost/quality baseline throughout the entire build.
2. **Compute Dominance**: **79.4%** of total VM CPU (`4,878 s` / `6,142 s`) was pure physics compute inside `study-unsteady` (28 `campaign` unsteady solves + snapshots + 4 `fine` unsteady truths on 2 vCPUs). During those long CFD stages, the worker remained parked at **0 LLM tokens**.
3. **Parallelism Hygiene on 2 vCPUs**:
   - Setting `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` eliminated BLAS thread oversubscription in `ProcessPoolExecutor` (lifting 2-worker speedup from `1.01×` to `1.26×` on the shared 2-vCPU VM).
   - Cleaning up 2 orphaned child processes (`PID 44570/44571`) during W4 recovered ~83% CPU for the active staged campaign.
4. **Orchestration Pattern**: Disjoint file ownership + pre-defined shared interface contracts (`Mesh` P2/P1 layout in W1, `WorkbenchState`/`TaskManager`/`MplCanvas` in W6) prevented merge conflicts across all 6 waves and enabled immediate first-pass integration.
