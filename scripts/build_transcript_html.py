#!/usr/bin/env python3
"""Generate a self-contained HTML transcript of the User<->Coordinator chat, Swarm Board, and Telemetry."""

from __future__ import annotations

import html
import json
from pathlib import Path

import markdown

REPO_ROOT = Path(__file__).resolve().parents[1]
BOARD_PATH = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/"
    "jetski_remote_agents_3p_devbox/21d89469-1c50-4ecb-a636-58d1379cf008/"
    ".system_generated/swarm/board.jsonl"
)
TELEMETRY_PATH = REPO_ROOT / "docs" / "telemetry.jsonl"
OUT_HTML = REPO_ROOT / "docs" / "CONVERSATION_TRANSCRIPT.html"

# Complete User <-> Coordinator dialogue (verbatim user prompts + coordinator responses)
CHAT_TURNS: list[dict[str, str]] = [
    {
        "role": "user",
        "time": "2026-12-09T02:33:30-08:00",
        "text": (
            "I'd like you to try and supervize the following build exercise. I attached coarse specifications "
            "for what to build. i'd like you to orchestrate the build, using a swarm of sub-agents that you "
            "will monitor (use Hydrogen agents on medium, for starters, see if that needs adjustement later, "
            "with my permission / gate). As an addition to what is described in the enclosed specification "
            "document, I want two things : for you to record, and agents reporting to you, timestamps and "
            "token / compute effort all along the building workflow / process, ALSO, regular check from you "
            "against quota consumption and report to me, to gate, that usage does not get out of control "
            "(I may ask you to adjust sub-agents efforts along the way as a result). I started a working "
            "branch for you (uqfe-autom), you have full autonomy on it, you can push to that branch without "
            "restrictions, and without looking or alterating other branches. Start by reading back to me the "
            "instruction, and I will give you the \"go-ahead\".\n\n"
            "Attached files available in the workspace:\n"
            "- `SPEC_HIGH_LEVEL.md`"
        ),
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T02:34:05-08:00",
        "text": (
            "Read back of instructions and `SPEC_HIGH_LEVEL.md` (no files modified or swarm started yet):\n\n"
            "- **Branch**: Work exclusively on `uqfe-autom` (full autonomy to commit/push; do not inspect or alter other branches).\n"
            "- **Two owned Python packages**: `ufe` (2D Navier–Stokes FE solver + own mesh generator reproducing DFG 2D-1 & 2D-2 within Schäfer & Turek 1996 intervals, curved obstacle boundary, fixed-topology geometry parametrisation, phase-independent periodic outputs, config-hash identity, restarts, explicit failure statuses) and `uqkit` (strictly solver-independent UQ library connected only via a thin adapter: parameter spaces, resumable/parallel datasets, DoE, FE mass-matrix-weighted POD, ARD GP, PCE, field surrogates, Sobol/Morris + field Sobol maps, Bayesian calibration with obs + surrogate variance across >=2 engines).\n"
            "- **Swarm & Model Policy**: Start all workers on `gemini-4-hydrogen-medium` (confirmed available); any tier change gated by user.\n"
            "- **Telemetry & Quota Gating**: Record ISO-8601 timestamps, wall-clock, compute, and observable effort metrics at every gate (transparently noting that raw platform billing/token counters are not directly readable from inside the VM).\n"
            "- Waiting for **\"go-ahead\"** to initialize the environment and launch Wave 1."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T02:36:43-08:00",
        "text": "go ahead, ping me after the environement set up with you plan on breaking down work packages to sub agents",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T02:38:00-08:00",
        "text": (
            "### Environment Setup Complete (`uqfe-autom`, commit `f76e42a`)\n\n"
            "- **VM**: 2 vCPUs, 7.8 GiB RAM, Ubuntu 24.04, Python 3.12.16 (`uv`).\n"
            "- **Installed**: `numpy 2.5.5`, `scipy 1.18.1`, `numba 0.68.1`, `matplotlib 3.11.2`, dev-only `pytest`, `ruff`, `scikit-learn` (oracle/baseline only).\n"
            "- **Scaffolding**: `src/ufe/`, `src/uqkit/`, `src/uqfe_adapter/`, AST isolation tests (`tests/test_smoke.py`), `scripts/log_telemetry.py`, `docs/BUILD_LOG.md`, `docs/telemetry.jsonl`.\n"
            "- **Proposed 4-Wave Plan (+ optional G5)** on `gemini-4-hydrogen-medium`:\n"
            "  - **Wave 1 (G1)**: `ufe-mesh`, `ufe-fem`, `uqkit-core` (3 parallel workers)\n"
            "  - **Wave 2 (G2)**: `ufe-steady`, `ufe-unsteady`, `uqkit-sa-cal` (3 parallel workers)\n"
            "  - **Wave 3 (G3)**: `ufe-param-adapter`, `study-steady` (2 parallel workers)\n"
            "  - **Wave 4 (G4)**: `study-unsteady`, `docs-polish` (2 parallel workers)\n"
            "  - **Optional Wave 5 (G5 stretch)**: stability/derivatives, robust opt, multi-fidelity."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T02:39:24-08:00",
        "text": "ok go for wave 1",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T02:40:30-08:00",
        "text": (
            "Wave 1 (Gate G1) launched at `2026-12-09T10:40:27Z` with 3 parallel `gemini-4-hydrogen-medium` workers: "
            "`ufe-mesh`, `ufe-fem`, and `uqkit-core`."
        ),
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T02:45:30-08:00",
        "text": (
            "### Gate G1 Complete — Pushed to `uqfe-autom` (`25bd3ed`)\n\n"
            "- **`ufe-mesh`** (`169s`): O-grid + 3x3 multi-block P2/P1 meshes (`coarse`: 464 tris / 5ms; `campaign`: 1,856 tris / 16ms; `fine`: 7,168 tris), deterministic `topology_hash`, exact curved projection.\n"
            "- **`ufe-fem`** (`148s`): Isoparametric Taylor–Hood P2/P1 (`campaign` assembly `44ms`); MMS Poisson $L^2=2.999, H^1=1.997$; Stokes $u\\ L^2=2.997, H^1=1.997, p\\ L^2=2.011$; curved annulus restores $L^2=3.023, H^1=2.032$ vs straight $2.022/1.500$.\n"
            "- **`uqkit-core`** (`225s`): ParameterSpace, resumable `StudyRunner`, DoE, `WeightedPOD`, ARD GP, PCE ($<10^{-12}$ exact), `FieldSurrogate`, CV metrics.\n"
            "- **Suite**: `22 passed in 5.30s`, `ruff` clean, all 3 Wave 1 workers closed (`0` live)."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T02:47:46-08:00",
        "text": "Ok. Quota consumption is acceptable for now, so let us keep model and effort. Can you report on token use / compute, first before continuing ?",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T02:48:30-08:00",
        "text": (
            "Reported Gate G1 token-proxy & compute metrics:\n\n"
            "- Raw LLM token counters are not exposed inside the VM; observable output-volume floor through G1: **5,036 lines / 182.8 KB** (~45.7k code-output tokens floor).\n"
            "- Cumulative agent-wall: **654 s** (`542 s` workers + `112 s` coordinator); full integrated pytest ran in `5.30 s`.\n"
            "- Upgraded Wave 2+ worker briefs to mandate CPU timing (`user + sys`) and tool-call counts."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T02:49:50-08:00",
        "text": "ok go ahead with wave 2",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T02:51:10-08:00",
        "text": (
            "Wave 2 (Gate G2) launched at `2026-12-09T10:51:07Z` with 3 parallel `gemini-4-hydrogen-medium` workers: "
            "`ufe-steady`, `ufe-unsteady`, and `uqkit-sa-cal`."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T03:04:47-08:00",
        "text": "can you asses ufe-unsteady current status directly ? (without using the board ?) Or can you look at the computation status on the VM to check ?",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T03:05:25-08:00",
        "text": (
            "Checked directly via `swarm status` and VM `ps`: `ufe-unsteady` had finished writing `io.py`, `unsteady.py`, and `test_unsteady_dfg.py` and parked idle without posting to the board. "
            "Kicked off its 4 fast tests (`46.23s` wall, `40.17s` CPU — all 4 passed!), fixed 3 minor `ruff` issues directly, closed all 3 Wave 2 workers, and ran the slow `fine` DFG 2D-2 verification."
        ),
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T03:16:25-08:00",
        "text": (
            "### Gate G2 Complete — Pushed to `uqfe-autom` (`b8eba17`)\n\n"
            "- **Fast suite**: **36 passed, 2 slow deselected in `52.11s`** (`53.75s` CPU), `ruff` clean, `0` live workers.\n"
            "- **DFG 2D-1 (`fine`, 14.08s)**: **4/4 inside S&T 1996** (`C_D=5.57995`, `C_L=0.010613`, `L_a=0.08457`, `Δp=0.11734`); Kovasznay orders exact (`3.05 / 2.00 / 2.05`).\n"
            "- **DFG 2D-2 (`fine`, 331.5s)**: **3/4 inside S&T 1996** (`C_D,max=3.2213`, `St=0.3004`, `Δp=2.4791`); `C_L,max=0.9708` (~1.9% below `0.99`, near-wake mesh resolution; `\"verify\"` level planned for W3).\n"
            "- **UQ SA & Calibration**: Ishigami Sobol all inside 95% CIs; conjugate linear-Gaussian exact recovery via Laplace + MCMC (`R_hat <= 1.0055`, `ESS >= 979`).\n"
            "- **Cumulative**: 8,779 lines / 311.2 KB (~77.8k code-output token floor), `1,534 s` worker-wall, `~811 s` CPU."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T03:21:05-08:00",
        "text": "Ok. Quota consumption is fine, so keep model / effort level. Launch wave 3",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T03:22:25-08:00",
        "text": (
            "Wave 3 (Gate G3) launched at `2026-12-09T11:22:19Z` with 2 parallel `gemini-4-hydrogen-medium` workers: "
            "`ufe-param-adapter` and `study-steady`."
        ),
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T03:32:00-08:00",
        "text": (
            "### Gate G3 Complete — Pushed to `uqfe-autom` (`a6df89f`)\n\n"
            "- **Fast suite**: **46 passed, 2 slow deselected in `52.30s`**, `ruff` clean, `0` live workers.\n"
            "- **`ufe-param-adapter`** (`235s`): All 108 geometry-box corners share 1 identical `topology_hash` (`min_detJ = 2.80e-5 > 0`), phase-independent periodic outputs, multiprocessing-safe `uqfe_adapter`, `\"verify\"` mesh level (`11,840` tris).\n"
            "- **`study-steady`** (`472s`, `116s` CPU): 80/80 Sobol runs on `campaign`, scalar & FE-mass-weighted field $Q^2 \\ge 0.990$, Re=20 similarity to $3.6\\times 10^{-15}$, no-inverse-crime MCMC calibration on 12 `fine` truths (**94.4% empirical coverage**, `R_hat <= 1.028`), 5 figures + `docs/STUDY_STEADY.md`.\n"
            "- **Cumulative**: 10,982 lines / 396.1 KB (~99.0k code floor), `2,241 s` worker-wall, `~1,006 s` CPU."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T03:42:22-08:00",
        "text": "go ahead on wave 4",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T03:43:20-08:00",
        "text": (
            "Wave 4 (Gate G4) launched at `2026-12-09T11:43:14Z` with 2 parallel `gemini-4-hydrogen-medium` workers: "
            "`study-unsteady` and `docs-polish`."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T03:53:56-08:00",
        "text": "has the ufe-unsteady agent stalled ? can you check the VM / CPUs ?",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T03:54:45-08:00",
        "text": (
            "`docs-polish` already finished (`144s`, closed; `README.md`, `DESIGN.md`, `VERIFICATION.md`, `benchmark_scaling.py` — 1.26x 2-worker speedup with `OPENBLAS_NUM_THREADS=1`). "
            "`study-unsteady` is **not stalled**—its script `run_unsteady_study.py` is actively running in the background (`PID 43196`) while the LLM sits parked at 0 tokens."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T04:03:10-08:00",
        "text": "progress check ?",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T04:03:35-08:00",
        "text": (
            "`hopf_probes` completed (`11:54Z`); 2 worker processes pegging both vCPUs (~174% combined CPU) on the main unsteady campaign."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T04:10:57-08:00",
        "text": "can you kill ufe-unsteady if it is stalled in waiting state ?",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T04:11:40-08:00",
        "text": (
            "Checked `ps`: `ufe-unsteady` was already closed at G2, and `study-unsteady` is actively running staged `--stage campaign --campaign-end 14` (2 workers at 98.6% CPU). "
            "Spotted and killed 2 orphaned leftover child workers (`PID 44570/44571`) that were stealing ~83% CPU, giving the active staged run 100% of both vCPUs."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T04:22:32-08:00",
        "text": "progress check ?",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T04:22:55-08:00",
        "text": (
            "`campaign.npz` (9.5 MB) completed at `12:18Z`; currently running `--stage snapshots` (both vCPUs at 98.3% CPU, 0 orphaned processes)."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T04:23:46-08:00",
        "text": "while it finish can you give me a short brief on the next wave ?",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T04:24:10-08:00",
        "text": (
            "Briefed optional **Wave 5 (Gate G5 stretch)** in 3 disjoint packages:\n"
            "1. `ufe-stability-derivs` (Spec S-i: exact implicit Newton derivatives + ARPACK Hopf $\\mathrm{Re}_c$)\n"
            "2. `uqkit-robust-opt` (Spec U-h: mean-std, VaR, CVaR, SAA CRN, owned GP Bayesian Optimization)\n"
            "3. `uqkit-multifidelity` (Spec U-i: MFMC + co-kriging)."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T04:28:24-08:00",
        "text": "could you launch the uqkit-robust-opt sub agent right now ? Will it conflict with anything. Same question for ufe-stability-derivs ? Don't strech to multi-fidelity.",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T04:29:20-08:00",
        "text": (
            "Confirmed zero file conflicts and light CPU footprints; launched both `uqkit-robust-opt` and `ufe-stability-derivs` on `gemini-4-hydrogen-medium` at `12:29:14Z` (skipping multi-fidelity)."
        ),
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T04:34:15-08:00",
        "text": (
            "Both Wave 5 stretch workers completed and closed:\n"
            "- **`uqkit-robust-opt`** (`161s`, 11/11 tests, `ruff` clean): VaR/CVaR, SAA, GP BO (EI/LCB/PI).\n"
            "- **`ufe-stability-derivs`** (`245s`, 5/5 tests, `ruff` clean): implicit derivatives $<10^{-5}$ vs FD; ARPACK Hopf onset `campaign` $\\mathrm{Re}_c = 51.17$, $\\mathrm{St}_c = 0.2629$.\n"
            "- `study-unsteady` now in final `--stage fine`."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T04:40:09-08:00",
        "text": (
            "while the unsteady study finishes, I'd like to discuss further instructions, on top of the original specs. "
            "Just give me the answer in text for now. Do not run anything. Say I wanted to wrap the case runner, "
            "FE solver, a visualisation (flows, steady or unsteady snapshots) renderer, and the UQ driver (for commanding "
            "DoEs, importing existing computation, displaying sensitivity analysis, controling and viewing surrogate "
            "model fit and use, calibration workbench, robust optimization workbench), wrappring all this in a Qt GUI. "
            "Something that I could pull and build / package locally onto a unix machine, to use the GUI as a workbench "
            "for UQ around the DFT case practice and exploration. What would be the specs / plan you would propose (as wave 6)?"
        ),
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T04:40:45-08:00",
        "text": (
            "Proposed **Wave 6 (Qt 6 Workbench)** in text only (no tools run): optional `PySide6>=6.7` (`gui` extra) in `src/uqfe_gui/` preserving core `ufe`/`uqkit` isolation, 6 tabs (Case Studio, Flow Visualizer with unsteady scrubber, DoE/Dataset Manager, Surrogate & SA Explorer, Calibration, Robust Optimization), non-blocking `QThreadPool` workers, headless `QT_QPA_PLATFORM=offscreen` tests, local Unix packaging (`scripts/build_gui_bundle.sh`), split across 3 parallel `gemini-4-hydrogen-medium` workers (`gui-core-viz`, `gui-doe-surr`, `gui-cal-opt-pkg`)."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T04:44:02-08:00",
        "text": "I think study-unsteady finished, check",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T04:44:25-08:00",
        "text": (
            "All CFD stages (`hopf_probes`, `corners_cache`, `campaign`, `snapshots`, `fine_truths`) finished and cached (`12:42Z`); `PID 61474` in final analysis & figure-generation pass."
        ),
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T04:53:25-08:00",
        "text": (
            "### Gates G4 & G5 Complete — Pushed to `uqfe-autom` (`e72d32e`)\n\n"
            "- **Fast suite**: **58 passed, 2 slow deselected in `80.69s`**, `ruff` clean, all 12 workers closed (`0` live).\n"
            "- **`study-unsteady`** (`4,057s` wall / `4,878s` CPU): 28/28 `campaign` `OK`, Hopf probes bracket `Re_c ~ 45–55` (matching ARPACK `51.17`), phase-independent field $Q^2 \\ge 0.98$ vs raw snapshot `0.9227` (5.4x RMSE), MCMC calibration on 4 `fine` truths (75.0% / 83.3% coverage), 6 figures + `docs/STUDY_UNSTEADY.md`.\n"
            "- **Cumulative G0–G5**: 14,273 lines / 541.7 KB + 11 PNGs, `7,423.5 s` logged agent-wall, `6,093.4 s` CPU."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T04:54:45-08:00",
        "text": "yes proceed with wave 6. Keep the telemetry up",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T05:00:45-08:00",
        "text": (
            "### Wave 6 (Qt GUI Workbench) Complete — Pushed to `uqfe-autom` (`d7b3562`)\n\n"
            "- Installed `PySide6 6.12.1` (`gui` extra), scaffolded `state/workers/canvas`, ran 3 parallel `gemini-4-hydrogen-medium` workers (`gui-core-viz` `144s`, `gui-cal-opt-pkg` `152s`, `gui-doe-surr` `174s`), all closed (`0` live).\n"
            "- Verified all 6 real tabs mount headlessly under `QT_QPA_PLATFORM=offscreen`, `6/6` GUI + isolation tests pass (`5.51s`), `ruff` clean, `scripts/build_gui_bundle.sh` + `docs/GUI_GUIDE.md`.\n"
            "- **Grand Total G0–G6**: 15 workers, 19,508 lines / 741.8 KB + 11 PNGs, `8,003.2 s` logged wall, `6,136.4 s` CPU."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T05:06:44-08:00",
        "text": "can you produce a README associated to the GUI, also, it isn't quite legible in dark mode. Can I save a single run (where?) to visualize it in the GUI ?",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T05:09:45-08:00",
        "text": (
            "Pushed (`eafa404`) all three fixes:\n"
            "1. Created `src/uqfe_gui/README.md`.\n"
            "2. Fixed dark-mode legibility with complete high-contrast Dark/Light QSS + OS auto-detect + **View → Theme** live toggle + synchronized Matplotlib `rcParams` + dark text on status badges.\n"
            "3. Added `save_flow_bundle` / `load_flow_bundle` (`Save Run (.npz)...` / `Load Run (.npz)...` in Flow Visualizer and File menu), defaulting to `runs/single_runs/<regime>_<level>.npz`."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T05:17:59-08:00",
        "text": "ok. Can you produce a digest of the telemetry (waves 0 -> 6) as a md in docs/. Then push",
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T05:19:05-08:00",
        "text": "Created `docs/TELEMETRY_DIGEST.md` covering Waves 0 → 6 and pushed (`377ffd8`) to `origin/uqfe-autom`.",
    },
    {
        "role": "user",
        "time": "2026-12-09T05:40:13-08:00",
        "text": (
            "Ok. I consider the build exercise mostly done (even if some refinements could be proposed / interated on, "
            "on the basis of the delivered GUI, yet the base material is there in code). Now I'd like you to produce "
            "the following companion docs. One lookback / review on the agentic build process, another (lightweight), "
            "on theory (DFT case, navier stokes, FE solver, mesh, UQ wrapping, ...) + software architecture or stack "
            "(packaging / API architecture / dependecies, ...) companion. For the first one, can be in markdown rendered "
            "as a PDF, the objective is to describe in sufficiently layman terms the building process or workflow that "
            "produced the current build, including : a short brief on agentic work (loop around a LLM), orchestrator / "
            "swarm setting, dev and test work on a distant VM, and then a brief description of the final stack (FE solver "
            "core, light dependancy on standard maths libraries in python, UQ library wrapper in python, python based Qt GUI), "
            "a DFT case succint description. Also in this workflow companion, the synthetic description of the telemetry "
            "figures, 6 waves, clearly defined task and workpackages, around 2h working, around 15 agents, 1 orchestrator, "
            "etc... Also in this workflow companion, my initial prompt verbatim and the initial specs (and a comment on its "
            "proper curating, breaking down work packages, objectives, verification tests suites, validation target and gates, "
            "...). Also in this workflow companion, a rough assessment of the ground and expertise reach (visual if possible) "
            "this \"automatic build - workflow covers\" : namely, fluid dynamics formulation (based on existing litterature "
            "and workbench case), FE mesh and solver, numerics / mathematics, UQ, including surrogate modeling, sensivity "
            "analysis, robust optimization and calibration), plus LLM driven agentic workflow, code generation and software "
            "design (tests, packaging, ...). That is it for the workflow companion, md then pdf rendered. For the theory / "
            "software stack companion, if you can manage a few equation in md do it, otherwise, latex + rendering in pdf. "
            "You can probably outsource the theory / software companion writting to a subagent with access to the codebase. "
            "Do the workflow companion yourself though."
        ),
    },
    {
        "role": "coordinator",
        "time": "2026-12-09T05:45:50-08:00",
        "text": (
            "Delivered and pushed (`c9faa66`) both companion documents:\n"
            "1. **`docs/WORKFLOW_COMPANION.md` → `docs/WORKFLOW_COMPANION.pdf`** (`419 KB`, WeasyPrint, written by coordinator) with `workflow_timeline_telemetry.png` and `workflow_expertise_reach.png`.\n"
            "2. **`docs/THEORY_AND_ARCHITECTURE.tex` → `docs/THEORY_AND_ARCHITECTURE.pdf`** (`9 pages`, `654 KB`, `pdflatex`, authored by `theory-arch-doc` subagent in `201s`) with `arch_stack_diagram.png`."
        ),
    },
    {
        "role": "user",
        "time": "2026-12-09T05:52:58-08:00",
        "text": "ok good enough. Can you produce the full transcript of the conversation as a html file ?",
    },
]


def _md(text: str) -> str:
    return markdown.markdown(text, extensions=["tables", "fenced_code"])


def build_html() -> None:
    board_msgs: list[dict] = []
    if BOARD_PATH.exists():
        for line in BOARD_PATH.read_text(encoding="utf-8").splitlines():
            if line.strip():
                board_msgs.append(json.loads(line))

    telemetry_rows: list[dict] = []
    if TELEMETRY_PATH.exists():
        for line in TELEMETRY_PATH.read_text(encoding="utf-8").splitlines():
            if line.strip():
                telemetry_rows.append(json.loads(line))

    chat_blocks: list[str] = []
    for idx, turn in enumerate(CHAT_TURNS, 1):
        role = turn["role"]
        label = "User" if role == "user" else "Coordinator (Antigravity)"
        cls = "msg-user" if role == "user" else "msg-coord"
        body_html = _md(turn["text"])
        chat_blocks.append(
            f'<article class="msg {cls}">'
            f'<header><span class="badge">{html.escape(label)}</span>'
            f'<span class="meta">Turn #{idx} · {html.escape(turn["time"])}</span></header>'
            f'<div class="body">{body_html}</div>'
            f"</article>"
        )

    board_agents = sorted({m.get("agent", "unknown") for m in board_msgs})
    filter_btns = ['<button class="fbtn active" onclick="filterBoard(\'ALL\', this)">All</button>']
    for ag in board_agents:
        filter_btns.append(
            f'<button class="fbtn" onclick="filterBoard(\'{html.escape(ag)}\', this)">{html.escape(ag)}</button>'
        )

    board_blocks: list[str] = []
    for m in board_msgs:
        ag = m.get("agent", "unknown")
        seq = m.get("seq", "?")
        tm = m.get("time", "")
        txt = m.get("text", "")
        cls = "board-coord" if ag == "coordinator" else "board-worker"
        board_blocks.append(
            f'<details class="bmsg {cls}" data-agent="{html.escape(ag)}" {"open" if ag != "coordinator" else ""}>'
            f'<summary><span class="seq">#{seq}</span> <span class="badge">{html.escape(ag)}</span> '
            f'<span class="meta">{html.escape(str(tm))} · {len(txt):,} chars</span></summary>'
            f'<div class="body"><pre class="board-pre">{html.escape(txt)}</pre></div>'
            f"</details>"
        )

    telem_trs: list[str] = []
    for r in telemetry_rows:
        telem_trs.append(
            "<tr>"
            f"<td><code>{html.escape(str(r.get('timestamp_utc', '')))}</code></td>"
            f"<td>{html.escape(str(r.get('phase', '')))}</td>"
            f"<td><strong>{html.escape(str(r.get('agent', '')))}</strong></td>"
            f"<td><code>{html.escape(str(r.get('model', '')))}</code></td>"
            f"<td>{html.escape(str(r.get('event', '')))}</td>"
            f"<td class='num'>{float(r.get('wall_seconds') or 0.0):.1f}</td>"
            f"<td class='num'>{float(r.get('cpu_seconds') or 0.0):.1f}</td>"
            f"<td>{html.escape(str(r.get('notes', '')))}</td>"
            "</tr>"
        )

    page = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>UQ-FE Automated Build — Full Conversation &amp; Swarm Transcript</title>
<style>
:root {{
  --bg: #0f172a;
  --surface: #1e293b;
  --surface2: #0b1220;
  --text: #f1f5f9;
  --muted: #94a3b8;
  --border: #334155;
  --accent: #3b82f6;
  --user-bg: #172554;
  --user-border: #3b82f6;
  --coord-bg: #1e293b;
  --coord-border: #10b981;
  --code-bg: #020617;
}}
[data-theme="light"] {{
  --bg: #f8fafc;
  --surface: #ffffff;
  --surface2: #f1f5f9;
  --text: #0f172a;
  --muted: #475569;
  --border: #cbd5e1;
  --accent: #2563eb;
  --user-bg: #eff6ff;
  --user-border: #2563eb;
  --coord-bg: #ffffff;
  --coord-border: #059669;
  --code-bg: #f1f5f9;
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "DejaVu Sans", sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.55;
}}
.topbar {{
  position: sticky;
  top: 0;
  z-index: 10;
  background: var(--surface);
  border-bottom: 1px solid var(--border);
  padding: 12px 20px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}}
.topbar h1 {{
  margin: 0;
  font-size: 1.15rem;
}}
.nav {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
.nav button, .fbtn {{
  background: var(--surface2);
  color: var(--text);
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 6px 12px;
  cursor: pointer;
  font-size: 0.88rem;
}}
.nav button.active, .fbtn.active {{
  background: var(--accent);
  color: #fff;
  border-color: var(--accent);
}}
.container {{
  max-width: 1040px;
  margin: 20px auto 60px auto;
  padding: 0 18px;
}}
.summary-bar {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 12px 16px;
  margin-bottom: 18px;
  font-size: 0.9rem;
  color: var(--muted);
}}
.section {{ display: none; }}
.section.active {{ display: block; }}
.msg {{
  border-radius: 8px;
  border: 1px solid var(--border);
  margin-bottom: 14px;
  padding: 12px 16px;
}}
.msg-user {{
  background: var(--user-bg);
  border-left: 4px solid var(--user-border);
}}
.msg-coord {{
  background: var(--coord-bg);
  border-left: 4px solid var(--coord-border);
}}
.msg header {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
  gap: 10px;
}}
.badge {{
  font-weight: 700;
  font-size: 0.85rem;
  letter-spacing: 0.02em;
}}
.meta {{ font-size: 0.8rem; color: var(--muted); }}
.body p {{ margin: 6px 0; }}
.body ul, .body ol {{ margin: 6px 0; padding-left: 22px; }}
code {{
  font-family: "DejaVu Sans Mono", ui-monospace, SFMono-Regular, monospace;
  font-size: 0.85em;
  background: var(--code-bg);
  padding: 1px 4px;
  border-radius: 4px;
}}
pre {{
  background: var(--code-bg);
  padding: 10px 12px;
  border-radius: 6px;
  overflow-x: auto;
  font-size: 0.83rem;
}}
.board-pre {{
  white-space: pre-wrap;
  word-break: break-word;
  margin: 8px 0 0 0;
}}
.filters {{
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 14px;
}}
.bmsg {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 7px;
  padding: 10px 14px;
  margin-bottom: 10px;
}}
.bmsg.board-worker {{ border-left: 4px solid #10b981; }}
.bmsg.board-coord {{ border-left: 4px solid #6366f1; }}
.bmsg summary {{ cursor: pointer; font-size: 0.9rem; }}
.seq {{ font-family: monospace; color: var(--muted); margin-right: 6px; }}
table {{
  width: 100%;
  border-collapse: collapse;
  font-size: 0.84rem;
  background: var(--surface);
}}
th, td {{
  border: 1px solid var(--border);
  padding: 6px 8px;
  text-align: left;
  vertical-align: top;
}}
th {{ background: var(--surface2); }}
td.num {{ text-align: right; font-family: monospace; }}
</style>
</head>
<body>
<div class="topbar">
  <h1>UQ-FE Automated Build — Full Transcript (<code>uqfe-autom</code>)</h1>
  <div class="nav">
    <button class="active" onclick="showTab('chat', this)">Conversation ({len(CHAT_TURNS)} turns)</button>
    <button onclick="showTab('board', this)">Swarm Board ({len(board_msgs)} msgs)</button>
    <button onclick="showTab('telemetry', this)">Telemetry ({len(telemetry_rows)} events)</button>
    <button onclick="toggleTheme()">Toggle Dark/Light</button>
  </div>
</div>

<div class="container">
  <div class="summary-bar">
    <strong>Branch:</strong> <code>uqfe-autom</code> ·
    <strong>Window:</strong> 2026-12-09 10:33Z – 13:53Z ·
    <strong>Coordinator:</strong> <code>gemini-4-neon-medium</code> ·
    <strong>Workers:</strong> 16 × <code>gemini-4-hydrogen-medium</code> (Waves 1–6 + Theory Companion) ·
    <strong>Note:</strong> Includes all verbatim user prompts, coordinator gate summaries, the complete raw 35-message swarm board (briefs + worker reports), and full JSONL telemetry.
  </div>

  <section id="tab-chat" class="section active">
    {"".join(chat_blocks)}
  </section>

  <section id="tab-board" class="section">
    <div class="filters">{"".join(filter_btns)}</div>
    {"".join(board_blocks)}
  </section>

  <section id="tab-telemetry" class="section">
    <table>
      <thead>
        <tr>
          <th>Timestamp (UTC)</th><th>Phase</th><th>Agent</th><th>Model</th>
          <th>Event</th><th>Wall (s)</th><th>CPU (s)</th><th>Notes</th>
        </tr>
      </thead>
      <tbody>
        {"".join(telem_trs)}
      </tbody>
    </table>
  </section>
</div>

<script>
function showTab(name, btn) {{
  document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
  document.getElementById('tab-' + name).classList.add('active');
  document.querySelectorAll('.nav button').forEach(b => b.classList.remove('active'));
  if (btn) btn.classList.add('active');
}}
function filterBoard(agent, btn) {{
  document.querySelectorAll('.fbtn').forEach(b => b.classList.remove('active'));
  if (btn) btn.classList.add('active');
  document.querySelectorAll('.bmsg').forEach(el => {{
    el.style.display = (agent === 'ALL' || el.dataset.agent === agent) ? '' : 'none';
  }});
}}
function toggleTheme() {{
  const root = document.documentElement;
  root.setAttribute('data-theme', root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
}}
</script>
</body>
</html>
"""
    OUT_HTML.write_text(page, encoding="utf-8")
    print(f"Wrote {OUT_HTML} ({OUT_HTML.stat().st_size:,} bytes, {len(CHAT_TURNS)} turns, {len(board_msgs)} board msgs, {len(telemetry_rows)} telemetry rows)")


if __name__ == "__main__":
    build_html()
