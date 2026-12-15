# Cross-read: this build (`uqfe_claude`) vs the sibling build (`uqfe`, branch `autom-build`)

Written by the coordinator of this build after reading the sibling paper (`../uqfe/docs/paper/main_v3.tex`) and its
telemetry digest (`../uqfe/docs/TELEMETRY_DIGEST.md`). Nothing was changed in the sibling repository.

**Scope:** both builds started from the **identical** brief: `SPEC_HIGH_LEVEL.md` v1.1, 170 lines, byte-identical
apart from trailing whitespace. The same supervisor drove both. They differ in platform, model family, hardware,
instrumentation and process. This is therefore a second sample (n = 2) of the experiment the paper describes, but
not a controlled replication: several factors changed at once (§6).

---

## 1. Set-up

| | Sibling (`autom-build`, paper) | This build (`uqfe_claude`) |
|---|---|---|
| Platform | Google Antigravity, web UI, cloud VM | Claude Code CLI on the local workstation |
| Coordinator | `gemini-4-neon-medium` | Claude Opus 5.5, effort medium |
| Workers | `gemini-4-hydrogen-medium` | Claude Sonnet 5.5, effort medium (verified per request in transcripts) |
| Hardware | 2 vCPU, 7.8 GiB | 10 cores / 20 threads, 16 GB (≈ the spec's "workstation") |
| Workers spawned | 15, in 6 waves of 2–3 | 18 (17 tasks + 1 web check), up to 7 concurrent, mean 3.2 |
| Telemetry | Agent-written JSONL (28 events); tokens **estimated** | Harness hooks + transcripts; tokens and cost **measured**; CPU estimated three ways |
| Wall clock | 2 h 32 min (to GUI polish) | 3 h 51 min to G4; 4 h 09 min including GUI, snapshot feature and reporting |
| Human messages | 18 | 27 prompts, about a third of them status checks |

## 2. Outcomes against the same acceptance contract

| Spec item | Sibling | This build |
|---|---|---|
| MMS / curved / Kovasznay / Taylor–Green orders | all met | all met: TH 3/2/2; isoparametric 2.03 → 3.04; Kovasznay 3/2/2; TG → 2.01 |
| DFG 2D-1 on the finest level | 4/4 inside | 4/4 inside on all three levels (level 2: C_D rel. err. 2e-6 vs Nabh) |
| **DFG 2D-2 on the finest level** | **3/4**: C_L,max 0.9708 < 0.99 (accepted at gate) | **4/4** on level 2 at dt = 1/200 and 1/400 |
| Finest mesh | `fine` 7,168 triangles | level 2: 26,158 triangles (3.6× more) |
| Campaign-level C_L,max | about −30 % bias, excluded from calibration | −2.3 % against the finest level (0.969) |
| Steady study | 4 parameters, 80 runs, Q² ≥ 0.990, coverage 94.4 % (12 truths) | 5 parameters, up to 512 training runs plus a test set, Q² ≥ 0.9999, coverage 0.96 at 95 % (24 truths) |
| Unsteady study | 3 parameters, 28 runs, peak/RMS lift Q² 0.29 / 0.07, coverage on 4 truths | 4 parameters incl. geometry, 160 runs, all scalars and fields Q² ≥ 0.9994, coverage on 10 truths |
| Phase hazard | raw snapshot Q² 0.923 vs ≥ 0.98 phase-independent | instantaneous C_L / v′ Q² ≈ 0, **reconstructed** from stored t_periodic and St, not from solver snapshots |
| Onset Re_c | 51.17 (campaign mesh), bracketed by DNS at 45 / 55 | 48.98 (level 0) / 48.99 (level 1), DNS at 44–58; map over the 5-D box: 36.6–76.3 |
| Stretch goals (S-i, U-h, U-i) | derivatives, stability, robust optimisation (CVaR, SAA, BO) | Newton + stability only; no derivatives, no optimisation (deferred), no multi-fidelity |
| GUI (out of spec scope) | 6 tabs incl. optimisation | 5 tabs; service layer without Qt; adjustable runners; read-only ops log; snapshot animation added in-build |
| Fast suite | 58 + 6 GUI tests, 81 s | 227 tests (1 skip), 85 s |
| Python LOC (src / tests / scripts) | 14.7 k / 2.6 k / 1.8 k | 15.7 k / 4.3 k / 4.3 k (GUI 9.2 k of src) |

**Main difference:** this build met the one acceptance criterion the sibling missed (2D-2 on the finest level). The
paper's hypothesis (insufficient near-wake resolution) is consistent with it: the same code family passes with
3.6× more triangles, while our campaign level shows the same C_L,max shortfall (0.969 vs the sibling's 0.971 on
`fine`). Resolution was affordable here only because the hardware had 10× more cores.

## 3. Effort, tokens, CPU

| | Sibling | This build |
|---|---|---|
| Output tokens | ≈ 0.7 M (0.5–0.9 M), **estimate** | **1.19 M measured** (coordinator 213 k, workers 973 k) |
| Gross input tokens | ≈ 8.5 M (6–12 M), estimate | 152.9 M total incl. 147.7 M cache reads; fresh input 2.2 k |
| LLM cost | not available | **$45.83** (coordinator 37 %, workers 63 %) |
| CPU | 1.7 CPU-h logged (79 % in the unsteady study) | ≈ 46 CPU-h machine-wide; 26.4 core-h in recorded solver runs (≈ 17 in the unsteady study) |
| Compute-bound share | W4: 70 min of a 2.5 h build | G3/G4: 9–12 busy solver cores for about 1.5 h; CPU and RAM were the binding constraint |

- **Token estimate.** The sibling's token estimate was within a factor of about 2 of what this build measured:
  0.7 M against 1.19 M output tokens, for a broader scope here.
- **Input figure.** The sibling's "gross input" figure is not comparable with transcript totals: cache reads
  dominate the measured input by two orders of magnitude.
- **A₀ factor (paper §V).** With T_wall = 3.85 h (to G4) instead of 2.54 h, A₀ drops by about 1.5×. The paper's
  conclusion that review time T_rev dominates A₁ and A₂ is unchanged. This build has more code to review
  (≈ 24 k Python lines, of which 9 k is GUI), so its A₁ and A₂ would be slightly lower.
- **Amdahl remark.** About 27× more CPU-hours bought the finest-level 2D-2 pass and larger study designs. The
  paper's Amdahl remark becomes the main story once hardware allows it: here, wall time was set by solver compute
  and memory, and by the human scope cuts made to save it.

## 4. Process observations: what reproduced, what differed

**What reproduced (supports the paper's RQ2 claims):**
- **Interface-first decomposition with disjoint ownership.** The coordinator froze the contracts (Mesh, Model,
  DFGConfig, workbench stubs) before each parallel wave. The result was again zero merge conflicts and no
  API-mismatch rework, with up to 4–5 concurrent workers per wave instead of 2–3.
- **Architecture as tests.** The import-isolation test of G0 was extended to the GUI layering (services without Qt,
  ui without the core packages) and kept every wave honest.
- **The oracle-rich spec and the named hazards** led both builds to the same design: P2/P1 isoparametric, O-grid,
  BDF2, phase-independent outputs, a finer-mesh calibration truth, and the onset analysis.
- **Supervisor checks on the machine.** In both runs the supervisor's liveness and resource checks surfaced
  problems the agents did not report:
  - sibling: orphaned processes using 83 % of the CPU;
  - here: load 31 on 20 threads, swap at 3.1/4 GB, and two never-ending watcher loops.

  The paper's recommendation G4 ("inspect the machine, not only agent reports") is confirmed.

**What differed:**
- **Silent parking.** The sibling's workers parked silently (4 of 15). Here no worker parked, but two ended with
  self-perpetuating background shell loops: one checked a `pgrep -f` pattern that matched its own command line,
  the other waited for a log line that never came. They kept the agents in "waiting on background work" for up to
  3.5 h at about 0 CPU. Same symptom class ("liveness is silent"), different mechanism.
- **Mid-run re-specification.** Messages to running agents let scope change without respawning: three cuts of the
  periodic study, two of the onset task, and a new feature in T17. Each was logged as a versioned spawn. The
  sibling's protocol re-scoped at gates instead.
- **Defects caught in the build versus after it.** Here a downstream worker found a real silent bug *during* the
  build through a science-level check: the steady cache key omitted U_max, which put a Sobol index for ν at 0.97
  instead of 0.26. The sibling's escaped defects were found after the build, through use. This supports the
  paper's §VI-B point that external, physically meaningful checks catch what self-written unit tests miss: this
  bug passed every unit test and was found by a dimensional-analysis and sensitivity sanity check.
- **Concurrency limits.** With 10 cores, worker concurrency was capped by RAM and CPU contention, not by the
  protocol. The two resource incidents (oversubscription from multi-threaded BLAS in pool workers, and memory
  growth from reused pool workers) have no counterpart on the 2-vCPU VM.

## 5. The paper's escaped-defect classes, checked against this build

None of these was audited here; they are the obvious next checks.

| Sibling defect (paper Table VI) | Status here |
|---|---|
| Automatic time step diverged at Re = 100 (GUI default path) | Not tested in the GUI. `run_unsteady` defaults to dt = 1/200, scaled by 1.5/U_max: an accuracy-driven rule, stable at dt = 0.01 on level 0 at Re 100. The GUI's default unsteady run went through the real solver only in T17's tests, with relaxed periodicity tolerances. **To check by hand: one default 2D-2 run from the Case tab.** |
| Docs advertising missing features | Not audited. `WORKBENCH.md` was written from real offscreen screenshots of every tab, which limits but does not exclude drift. |
| MCMC R̂ test fails in a fresh environment | Not tested in a fresh environment (same `uv.lock`, one machine). |
| Mnemonics or rendering issues in GUI labels | Not inspected; headless tests only, plus your manual session. |
| Vacuous GUI test skips without Qt | Partly mitigated: the `gui` extra is installed and the full suite runs Qt tests (1 skip, a deliberate fallback). The skip-as-failure rule (paper G2) is **not** enforced. |

## 6. What this second sample does and does not tell the paper

**Supports:**
- **Feasibility (RQ1) reproduces across platform and model family.** A second, independent swarm built the same
  verified stack from the same 170-line brief, and this time met every DFG acceptance interval.
- **The RQ2 enablers reappear unchanged.** Oracles, architecture as tests, frozen interfaces and gates are again
  where the human leverage sits. The model tier was again never raised (Sonnet workers at medium effort).
- **Concrete numbers for the paper's estimates.**
  - Tokens are now measured. The paper's "estimate, not billed" caveat now has a cross-check: the sibling's
    0.7 M output estimate is the right order of magnitude.
  - CPU-hours are measured, in three ways.

**Does not establish:**
- **Not a controlled replication.** Platform, model family, hardware (×10 cores), instrumentation, supervisor
  experience (this was the supervisor's second run) and scope (GUI requested earlier; optimisation deferred) all
  changed together. The improvements cannot be attributed to any one factor. The most plausible single cause of
  the 2D-2 pass is the compute budget, which allowed a 3.6× finer mesh.
- **Fewer stretch goals.** This build delivered fewer stretch goals than the sibling, so "more complete" holds
  only for the core contract, not for the whole scope.
- **No expert review here either.** T_rev remains hypothetical, so the paper's A₁/A₂ argument is neither
  strengthened nor weakened.

**Possible uses in a revision** (suggestions only):
- Add this run as a second sample in §IV/§VI ("n = 2, different platform/model/hardware"). It speaks directly to
  future-work item (i), replication and variance.
- Use the in-build cache-key bug as a counterpart to Table VI: a silent defect that the gates *did* catch, through
  a downstream science-level check rather than a unit test.
- Add the "self-perpetuating watcher loop" as a second liveness failure mode alongside silent parking.
- Report hardware as a first-order factor in §V: the compute-bound fraction and the achievable verification level
  both scaled with cores.

## 7. Pointers in this repository
- `telemetry/report.md` (with `CPU.md` and `ANALYSIS.md`), `telemetry/digest.html`: tokens, cost, CPU, transcript digest.
- `docs/VERIFICATION.md`, `docs/STUDY_STEADY.md`, `docs/STUDY_UNSTEADY.md`, `docs/ONSET.md`, `docs/BUILD_LOG.md`.
- `telemetry/specs/`: every worker spec and re-spec, versioned.
