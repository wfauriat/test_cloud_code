# Agentic Build Lookback: Workflow Companion

**Project:** Owned 2D Finite-Element Flow Solver (`ufe`), Solver-Independent UQ Library (`uqkit`), and Qt 6 Workbench (`uqfe_gui`)  
**Branch:** `uqfe-autom` | **Date:** 2026-12-09 | **Elapsed Build Time:** ~2h 32m (Waves 0 → 6)

---

## 1. What Is Agentic Software Building?

Traditional chat with a Large Language Model (LLM) is a single-turn exchange: you ask a question, the model writes text, and you manually copy, run, debug, and integrate it.

**Agentic coding** wraps the LLM inside an automated **feedback loop** equipped with real engineering tools:

```
  [ Plan / Reason ] ──► [ Read / Write Files ] ──► [ Run Tests & Linters ]
          ▲                                                   │
          └────────────── [ Inspect Output & Fix ] ◄──────────┘
```

Instead of guessing whether code works, the agent executes `pytest`, inspects numerical residuals and convergence orders, checks `ruff` linting, profiles runtime, fixes its own bugs, and commits verified results.

### The Orchestrator / Swarm Pattern
Complex multi-disciplinary systems rarely fit cleanly inside a single linear conversation. In this exercise we used a **hub-and-spoke swarm**:

- **1 Coordinator (Orchestrator)** (`gemini-4-neon-medium`): reads the high-level brief, sets up the environment, defines clean interface contracts between modules, decomposes the build into **waves of disjoint work packages**, monitors worker health and VM resources, runs integrated verification, logs telemetry, pushes commits, and pauses at **human gates** for approval and quota control.
- **15 Ephemeral Specialist Workers** (`gemini-4-hydrogen-medium`, 2–3 running in parallel per wave): each worker starts with a focused brief, owns a strictly disjoint set of files (zero merge conflicts), writes code + unit tests, verifies its own acceptance criteria, reports timestamps/compute/metrics to the coordinator, and is cleanly terminated once its wave gate passes.

### Remote VM Development & Human-in-the-Loop Gating
All development, solver execution, UQ campaigns, headless GUI rendering, and Git pushes ran inside an **isolated remote Linux VM** (Ubuntu 24.04, 2 vCPUs, 7.8 GiB RAM, Python 3.12.16 managed by `uv`). The human supervisor stayed in control throughout via:
1. **Read-back before launch** (confirming scope, branch isolation, and model tier).
2. **Wave-by-wave gates (G1 → G6)** with explicit telemetry, CPU, and token-proxy checkpoints.
3. **Permission-gated model effort** (keeping workers on `gemini-4-hydrogen-medium` throughout).

---

## 2. The Delivered Stack at a Glance

The build produced four cleanly separated Python packages in one `uv`-managed repository:

| Layer | Package | Role | Key Dependencies |
|---|---|---|---|
| **1. Physics & FE Core** | `src/ufe/` | Owned 2D O-grid/multi-block mesh generator, isoparametric curved Taylor–Hood $P_2/P_1$ FE assembly, steady Picard+Newton solver, pre-factored BDF2–AB2 unsteady solver, exact implicit derivatives, ARPACK Hopf linear stability, consistent weak-residual forces, and phase-independent periodic statistics. | `numpy`, `scipy`, `numba` |
| **2. UQ Core** | `src/uqkit/` | Strictly solver-independent UQ library (zero `ufe` imports): parameter spaces, resumable parallel datasets, DoE (MC, LHS, Sobol, Saltelli, Morris), FE mass-matrix-weighted POD, ARD Gaussian Processes, Legendre/Hermite PCE, field surrogates, Sobol/Morris sensitivity, Laplace & MCMC Bayesian calibration (with surrogate variance), and CVaR/SAA/BO robust optimization. | `numpy`, `scipy` |
| **3. Thin Bridge** | `src/uqfe_adapter/` | The *only* module importing both `ufe` and `uqkit`. Exposes picklable, multiprocessing-safe `SteadyCylinderModel` and `UnsteadyCylinderModel` plus FE mass-matrix helpers. | `ufe`, `uqkit` |
| **4. Desktop Workbench** | `src/uqfe_gui/` | Optional PySide6 Qt 6 desktop GUI (6 tabs: Case Studio, Flow Visualizer with unsteady scrubber, DoE/Dataset Manager, Surrogate & SA Explorer, Calibration, Robust Optimization), Dark/Light theme auto-detection, `.npz` single-run save/load, and Unix packaging script. | `PySide6` *(optional `gui` extra)*, `matplotlib` |

*Architectural hygiene*: An automated AST test (`tests/test_smoke.py`) verifies on every run that `ufe` never imports `uqkit`, `uqkit` never imports `ufe`, and zero forbidden CFD/meshing/UQ frameworks (FEniCS, gmsh, PyMC, SALib, scikit-learn in `src/`, etc.) appear anywhere in delivered code.

---

## 3. The Physical Benchmark: DFG Flow Around a Cylinder

The physical anchor is the classic **DFG "flow around a cylinder" benchmark** (Schäfer & Turek, 1996): an incompressible viscous fluid ($\nu = 10^{-3}$) flowing through a 2D channel ($2.2 \times 0.41$) past an off-center circular (or parametrically deformed elliptical) cylinder of diameter $D = 0.1$ centered at $(0.2, 0.2)$.

- **Case 2D-1 (Steady, $\mathrm{Re} = 20$)**: Smooth laminar wake with a closed recirculation bubble behind the cylinder. Validated on four literature quantities ($C_D, C_L, L_a, \Delta p$): **4/4 landed inside the Schäfer & Turek reference intervals** on our `fine` mesh (`C_D = 5.57995`, `C_L = 0.010613`, `L_a = 0.08457`, `Δp = 0.11734`).
- **Case 2D-2 (Periodic Shedding, $\mathrm{Re} = 100$)**: Above a critical Hopf bifurcation (which our ARPACK stability solver pinpointed at $\mathrm{Re}_c = 51.17$, matching unsteady probes in $[45, 55]$), the wake oscillates into a periodic **von Kármán vortex street**.
- **Why it is an ideal UQ testbed**: It combines smooth steady physics, a non-smooth Hopf bifurcation, geometric deformations that would break field comparability unless mesh topology is preserved, and a **phase-shift hazard** where raw instantaneous snapshots defeat surrogates while phase-independent statistics (time mean, TKE, fundamental harmonic amplitude, phase-aligned snapshots) achieve $Q^2 > 0.98$.

---

## 4. Telemetry & Wave-by-Wave Execution Digest

Over **2 hours 32 minutes** of wall-clock time (including human review pauses at every gate), **1 coordinator** orchestrated **15 `gemini-4-hydrogen-medium` workers** across **6 main waves** (plus Wave 0 environment setup and a final GUI dark-mode/save-load polish):

![Wave-by-wave telemetry, compute time, and delivered volume](figures/workflow_timeline_telemetry.png)

| Wave | Scope | Workers | Worker Wall | VM CPU | Outcome |
|---|---|---:|---:|---:|---|
| **W0 (Env)** | `uv` setup, skeletons, isolation tests, telemetry | 0 | — | 0 s | Baseline pushed (`f76e42a`) |
| **W1 (G1)** | O-grid mesh, curved $P_2/P_1$ FEM + MMS, `uqkit` core | 3 | 9.0 min | 3 s | 22 tests pass; MMS orders exact ($L^2 \approx 3.0$, $H^1 \approx 2.0$) |
| **W2 (G2)** | Steady 2D-1, unsteady BDF2-AB2 2D-2, Sobol + MCMC | 3 | 16.5 min | 13.5 min | 36 fast tests; DFG 2D-1 4/4, 2D-2 3/4 on `fine`; Ishigami & conjugate exact |
| **W3 (G3)** | Parametric geometry + adapter, 4-param steady UQ study | 2 | 11.8 min | 3.4 min | 46 fast tests; 80 `campaign` + 12 `fine` truths (94.4% MCMC coverage) |
| **W4 (G4)** | 3-param periodic UQ study + `DESIGN`/`VERIFICATION` docs | 2 | 70.0 min | 83.0 min | 28 `campaign` + 4 `fine` truths; phase-indep $Q^2 \ge 0.98$ vs raw $0.923$ |
| **W5 (G5)** | Stretch: robust opt (CVaR/SAA/BO), implicit derivs + ARPACK $\mathrm{Re}_c$ | 2 | 6.8 min | 1.7 min | 58 fast tests in 80.7 s; FD error $<10^{-5}$; $\mathrm{Re}_c = 51.17$ |
| **W6 (G6)** | PySide6 6-tab Qt GUI, dark/light themes, `.npz` save/load, Unix bundler | 3 | 7.8 min | 0.8 min | 6/6 headless Qt tests; all 6 real tabs verified; `ruff` clean |
| **Total** | **Full end-to-end stack + docs + 11 figures** | **15** | **~117 min worker-wall** | **~102 min CPU** | **~20k lines / ~760 KB** (~190k output-token floor) |

*Key operational insight*: Nearly **80% of VM CPU time** was genuine unsteady CFD simulation inside `study-unsteady`, during which the worker sat parked at **zero LLM token burn**. Meanwhile, all 14 pure-engineering workers completed in **2.4–8.1 minutes** each on `gemini-4-hydrogen-medium` with zero model escalations.

---

## 5. Initial Prompt, Specification, and Why Curation Mattered

### 5.1 User's Initial Prompt (Verbatim)

> I'd like you to try and supervize the following build exercise. I attached coarse specifications for what to build. i'd like you to orchestrate the build, using a swarm of sub-agents that you will monitor (use Hydrogen agents on medium, for starters, see if that needs adjustement later, with my permission / gate). As an addition to what is described in the enclosed specification document, I want two things : for you to record, and agents reporting to you, timestamps and token / compute effort all along the building workflow / process, ALSO, regular check from you against quota consumption and report to me, to gate, that usage does not get out of control (I may ask you to adjust sub-agents efforts along the way as a result). I started a working branch for you (uqfe-autom), you have full autonomy on it, you can push to that branch without restrictions, and without looking or alterating other branches. Start by reading back to me the instruction, and I will give you the "go-ahead".

### 5.2 Summary of the Attached Specification (`SPEC_HIGH_LEVEL.md`)

The attached 171-line brief (`SPEC_HIGH_LEVEL.md`, v1.1) intentionally avoided prescribing internal algorithms ("architecture, algorithms and work organisation are left to the builder"), while establishing **hard, testable constraints**:

- **Goal (§1)**: Two owned Python packages (`ufe` and `uqkit`) connected by a thin adapter, culminating in steady and periodic end-to-end UQ studies on the DFG cylinder.
- **Ground Rules (§2)**: Strict ownership (no FEniCS, gmsh, PyMC, SALib, etc.), strict package independence (`ufe` $\not\leftrightarrow$ `uqkit`), single-workstation budget, config-hash reproducibility, explicit failure statuses ("failures are data"), fast test suite (< 2 min), `ruff` clean.
- **Normative Physics (§3)**: Exact channel geometry, boundary conditions, QoI definitions, and Schäfer & Turek (1996) reference intervals for 2D-1 and 2D-2.
- **Required vs Stretch Capabilities (§4)**, **Acceptance Targets (§5)** (MMS orders, curved-boundary restoration, Kovasznay, Taylor–Green, Ishigami Sobol, conjugate linear-Gaussian posterior, no-inverse-crime calibration against a finer mesh), **Known Hazards (§6)** (phase shift, Hopf bifurcation, mesh topology, CFL blow-up, accuracy budget), **9 Open Questions (§7)**, **Deliverables (§8)**, and **Suggested Gates G1–G5 (§10)**.

### 5.3 Why Proper Curation Made the Difference

A common failure mode in autonomous AI coding is giving an agent a vague prompt ("build a CFD solver and UQ library") and hoping for the best. The reason this 15-agent build converged cleanly on the first pass across 6 waves comes directly from how the brief and orchestration were curated:

1. **Outcome-driven, not micro-managed**: Specifying *measurable mathematical invariants* (MMS order 3/2, Ishigami Sobol inside 95% CIs, conjugate posterior recovery, no-inverse-crime coverage) gave agents objective self-verification oracles while leaving them free to pick fast, well-matched algorithms (e.g., pre-factored BDF2–AB2 and topology-preserving O-grid blocks).
2. **Explicit hazard callouts**: Naming the phase-shift, Hopf-bifurcation, and mesh-topology traps up front prevented wasted waves building naive Delaunay remeshers or instantaneous-snapshot surrogates.
3. **Hard architectural boundaries encoded as tests**: Translating "no cross-imports, no forbidden libraries" into `tests/test_smoke.py` in Wave 0 made compliance automatic across all 15 workers.
4. **Disjoint work packages + explicit data contracts**: Fixing the `Mesh` $P_2/P_1$ node-ordering contract in Wave 1 and `WorkbenchState`/`MplCanvas` in Wave 6 allowed 2–3 workers to build in parallel with zero merge conflicts.
5. **Staged gates & resource hygiene**: Pausing at every gate let the human verify numerical results, control quota, tune BLAS threading (`OPENBLAS_NUM_THREADS=1`), and steer scope (adding the Qt GUI in Wave 6 while skipping multi-fidelity in Wave 5).

---

## 6. Expertise & Ground Coverage Assessment

The automated workflow spanned six distinct scientific and software-engineering disciplines simultaneously—work that typically requires coordination across CFD specialists, numerical analysts, UQ statisticians, and desktop software engineers:

![Cross-disciplinary expertise reach and delivered footprint](figures/workflow_expertise_reach.png)

| Discipline | Concrete Ground Covered in This Build | Verification Evidence |
|---|---|---|
| **Fluid Dynamics & Benchmark Physics** | Incompressible Navier–Stokes channel flow, steady wake recirculation, Hopf bifurcation to von Kármán shedding, dimensional Reynolds similarity, consistent traction forces. | DFG 2D-1 (4/4 S&T intervals), 2D-2 (3/4 on `fine`, `verify` level added), $\mathrm{Re}=20$ similarity to $3.6\times 10^{-15}$. |
| **FE Meshing & Curved Discretization** | Owned topology-preserving O-grid + 3×3 multi-block triangulation, exact analytic curved $P_2$ boundary projection, `detJ > 0` quality validation across 108 geometry corners. | Identical `topology_hash` under deformation; curved annulus restores $L^2 = 3.02$ / $H^1 = 2.03$ vs straight $2.02 / 1.50$. |
| **Numerical Mathematics & Stability** | Isoparametric Taylor–Hood $P_2/P_1$ assembly, Picard+Newton quadratic convergence, pre-factored BDF2–AB2, exact implicit parametric derivatives, shift-invert ARPACK generalized eigenproblem. | Poisson/Stokes/Kovasznay MMS orders exact; Taylor–Green $O(\Delta t^2)$; implicit derivs $<10^{-5}$ vs FD; $\mathrm{Re}_c = 51.17$. |
| **UQ: Surrogates & Sensitivity** | Canonical parameter spaces, Sobol/LHS/Saltelli/Morris DoE, FE mass-matrix-weighted POD, anisotropic ARD GP (Cholesky LML), Legendre/Hermite PCE, field surrogates, per-node field Sobol maps. | PCE exact $<10^{-12}$; $W$-POD optimal; Ishigami Sobol inside 95% CIs; steady field $Q^2 > 0.999$, unsteady phase-indep $Q^2 \ge 0.98$. |
| **UQ: Calibration & Robust Optimization** | Likelihood with $\Sigma_{\text{obs}} + \Sigma_{\text{surr}}(\theta)$, Laplace + Adaptive MH + Goodman–Weare MCMC ($\hat{R}$, ESS), cross-fidelity no-inverse-crime studies, VaR/CVaR, SAA (CRN), GP Bayesian Optimization (EI/LCB/PI). | Exact conjugate posterior recovery ($\hat{R} \le 1.0055$); steady calibration 94.4% coverage on 12 `fine` truths; Forrester/Branin BO convergence. |
| **Agentic Orchestration & Software Engineering** | 6-wave swarm decomposition, remote VM execution, `uv` packaging, strict import isolation, resumable parallel runners, 64 automated tests, `ruff` hygiene, PySide6 6-tab Qt workbench (dark/light themes, `.npz` persistence, Unix bundler). | 58 fast physics/UQ tests + 6 headless Qt tests green; `ruff` clean; full chronological & JSONL telemetry on `uqfe-autom`. |

### Honest Limitations & Natural Next Iterations
- **DFG 2D-2 $C_{L,\max}$ on `fine`**: Reached `0.9708` (~1.9% below `[0.99, 1.01]`); the `"verify"` mesh level (`11,840` tris) is wired and ready to run on a multi-core workstation to close that last 1.9%.
- **GUI Refinement**: The 6-tab Qt workbench provides a complete, dark-mode-ready interactive foundation with single-run `.npz` save/load and campaign import, ready for iterative UX polish based on hands-on desktop use.
- **Unbilled Token Visibility**: Exact billed LLM tokens remain platform-side; our JSONL telemetry captures all directly observable compute, wall-clock, tool-call, and code-output proxies.

---

## 7. Workload and AI Compression

At the close of the build, the supervisor asked for a candid back-of-the-envelope estimate of both LLM token consumption and equivalent human engineering effort:

### 7.1 Supervisor's Question (Verbatim)

> last thing. Two rough estimates. What would be your estimate on token use overall (orchestrator + agents), tokens in and tokens out, wild guess if any ? How much time do you think it would take a hardened professionnal to build something of this reach / breadth (professional in dev, or in stats or in physics, not all three at the same time, or could be ?) another wild guess ? How about a young PhD student ? Try to give your best guess, even if it is necessarily imprecise.

### 7.2 Rough Token Consumption Estimate (Coordinator + 16 Workers)

Anchored to our measured telemetry (16 ephemeral workers + 1 coordinator, ~400 total tool calls, ~20k lines / ~760 KB written to disk):

| Bucket | Rough Range | Best Guess | Basis / Notes |
|---|---:|---:|---|
| **Tokens Out** *(code + docs + reasoning + tool calls)* | **500k – 900k** | **~700k** | ~190k output-token floor on disk (`760 KB / 4`), multiplied by ~3–4× for `medium`-effort reasoning tokens, tool-call payloads, board messages, and edits. |
| **Tokens In (gross, across all turns)** | **6M – 12M** | **~8.5M** | 16 workers (~20–25 turns each, avg ~20k context → ~6.5M) + coordinator (~60 turns, growing context → ~2.0M). |
| **Tokens In (uncached / net new)** | **1.0M – 1.8M** | **~1.3M** | Typically 80–90% of multi-turn input is prompt-cache hits; short-lived ephemeral workers kept per-turn context compact and prevented quadratic context growth. |

*(During the ~80 minutes of heavy unsteady CFD compute in Wave 4, the worker sat parked at **0 tokens**.)*

### 7.3 Equivalent Human Build Time (Same Reach, From Scratch)

Building ~20k lines of owned, verified code across 4 distinct stacks (curved $P_2/P_1$ FEM + O-grid mesher + ARPACK stability; owned GP/PCE/POD/Sobol/MCMC/CVaR/BO; two cross-fidelity UQ studies; 6-tab Qt 6 GUI + docs/PDFs) without external FE or UQ libraries:

| Profile (Solo, Full-Time ~40 h/wk) | Rough Calendar Estimate | Effort (Hours) | Why |
|---|---:|---:|---|
| **Hardened "unicorn" generalist** *(fluent in FEM/CFD, UQ/Bayes, and Python/Qt)* | **6 – 10 weeks** | ~250 – 400 h | Knows every algorithm cold, so zero literature ramp-up—purely bounded by writing, debugging, testing, running studies, and wiring Qt. |
| **Hardened specialist in 1 of the 3 pillars** *(senior CFD dev, OR UQ statistician, OR software/GUI engineer)* | **3 – 6 months** | ~450 – 900 h | Fast in their home pillar (~2–3 weeks), while the other two pillars require real ramp-up and subtle debugging (isoparametric Jacobians, weak-residual unsteady forces, ARD GP Cholesky stability, MCMC tuning, PySide6 threading/QSS). |
| **3-person specialist team** *(1 CFD + 1 UQ + 1 Software/GUI)* | **3 – 5 weeks** | ~350 – 600 person-h | Parallelized like our swarm, with normal human interface and integration overhead. |
| **Young PhD student** *(solid math, still learning production FEM, UQ software, and GUI engineering)* | **6 – 12 months** | ~800 – 1,500+ h | Essentially a full first-year/mid-PhD software artifact—especially if encountering curved-boundary, phase-shift, or inverse-crime traps without a pre-curated hazard list. |

### 7.4 Compression Perspective & Practitioner Sanity Check

That ~50–100× wall-clock compression applies specifically to **well-posed, literature-grounded scientific software construction** backed by a cleanly curated specification and objective verification tests. A human specialist or PhD student also builds deep intuition, invents methods beyond textbook literature, and owns long-term production edge cases—whereas here the swarm turned a crisp brief into a verified, interactive workbench in a single afternoon (~2.5 hours). The supervisor—a Senior UQ practitioner with mid-level software design experience and general scientific (non-CFD) training—noted that these order-of-magnitude estimates align closely with practical experience.

