# Digest: where to be relevant (Claude Opus, 2026-12-02)

*Sources read:*
- in this folder: DIGEST.md, timeline.html (embedded data), panorama_deux_livres_version_longue.md, TEDLike_pitch_v2.md, the lineage map and the positioning map, the frameEngine examples (LOCA, ICF), model_answers.md (the Gemini answer and mine);
- outside it: `../contextOrchestratorLLM/` (design v1, v2 and addendum, CLAUDE.md, SESSIONS.md, git log).

*Not read:* the two PDFs in full, the build lookback page in full, the frameEngine repo itself, llmgrab, context-curator.

*Caveat:* this is one model reading a corpus partly written by models. Treat it as one reviewer, not a verdict (see §8).

---

## TL;DR

1. **Your sense of the shift is right, and your own book explains it.** Producing things (GUIs, explainers, prose, code scaffolds) has become cheap, and that was the skill you set out to add in 2024. Independent evaluation, framing and validation have become scarce. That is where your senior skills already sit.
2. **The shift also helps your original mission.** Engineers skipped decision theory, value of information and pre-mortems because *eliciting* states, priors and failure modes by hand cost too much. LLMs make elicitation cheap. Making Bayesian decision theory usable is *more* feasible now than in 2024, as long as someone keeps the frame honest.
3. **Your "vague" idea is concrete, and about 70 % of it is already built**, spread over three repos that never meet:
   - frameEngine: the epistemic graph;
   - contextOrchestrator: the context window as versioned, typed segments, plus an A/B rig;
   - llmgrab: capture of real sessions.

   The missing parts are the decision layer (which exists only in your book and postdoc) and an actual measurement.
4. **The main risk is the pattern, not the market.** Every ambitious tool stopped before reaching its research question, because the craft goal shaped the architecture: infrastructure first, the question last.
5. **What I recommend:**
   - Identity: *the person who designs and measures the checks that decide whether a computed or generated result can be trusted*, in technical R&D.
   - Next move: **one experiment that produces data**, not another tool.

---

## 1. The situation

- **Background:** UQ, reliability and decision under uncertainty (PhD at Renault, postdoc on value of information at CentraleSupélec, CEA since 2021).
- **The 2022 book** (written alone, about 723 h) set out the "possible worlds" attitude.
- **The 2024 bet:** turn these ideas into tools, by learning dev and GUI work.
- **Since May 2025:** about 934 measured hours, 57 projects and 10 threads, increasingly built with agents.
- **The 2026 book** took about 30 supervised hours, from ideas that had matured over years.
- **The worry:** the skill you invested in (turning ideas into interactive artifacts) is exactly what agents now do in hours.

## 2. The diagnosis, through your own theory

| Losing value | Gaining value |
|---|---|
| Turning a known method or spec into code, a GUI or prose | **Framing:** choosing variables, objectives and thresholds, and seeing what sits in the "autres choses" |
| Polish as a costly signal of skill (Spence) | **Validation** (posing a problem faithful to reality), which automation barely speeds up, unlike verification |
| Standard stats or applied-maths implementation | Being a **comparator that can be wrong differently**: domain contact (physics, experiments, facilities) that a model's training corpus doesn't share |
| | **Condition 5:** the competence and authority to stop an action |
| | **Reading one layer down:** the code under the generated program, the physics under the number, the LLM mechanics under the agent. Your dev and LLM hours matter *here*, not as production speed |

Your own pitch gives the decision method: don't predict how fast AI moves, pick the reinforced boat. Roles built on production speed are the light boat. Roles where you are the independent comparator in a technical domain hold up across most possible futures.

## 3. What you already have

| Asset | What it is | Status |
|---|---|---|
| Theory of checks (2026 book, arXiv article) | Comparator, five conditions, escape probability, frame as a common cause, the two-axis matrix | Conceptual; "a synthesis awaiting calibration" |
| **frameEngine** | Epistemic dependency graph: EVIDENCED, INFERRED, DERIVED, ASSUMED, UNKNOWN and FRAME; SUPPORTS, ASSUMES, CONTRADICTS and SCOPES; frames as alternative readings of one graph | Paused at phase 6, 351 tests, two hand-coded cases |
| **contextOrchestrator** | Typed, versioned context segments with lineage; reproducible assemblies. Run, Experiment and Evaluator exist **only in the design docs**, not in code | Stopped at M1: about 250 lines of its own code (domain + sqlite) plus the vendored substrate, 56 tests; a craft exercise |
| **llmgrab** | Proxy capture of your own Claude traffic | Working, personal |
| **pyarchAgent** | Hand-written agent layer over Ollama, Anthropic and Mistral | Working; allows **local** models (relevant for CEA material) |
| Book-build method | Specs fixed up front, one vendor writes and the other reviews, isolated readers, a judge tested before trusting it, edits applied by script | Practised, **not written up** ("forefront as practice") |
| Teaching | UQ training at CEA, LADDER, talks, explainers | Repeatedly delivered |

Two details from the frameEngine examples are worth keeping:
- **The EVIDENCED + ASSUMED pair** under every precondition is your 2022 `A ∩ (…) → B` made into a graph pattern: conditions travel with the claim.
- **The LOCA note asks a better question** than classical fault-tree analysis: "which methodological assumption would, if wrong, most change the verdict," not "which component failure dominates."

## 4. The idea, made precise

> **A session's context window is a frame.** Make it a versioned, typed, epistemically labelled object that can be inspected, diffed at handoffs, tied to a decision, and tested with planted errors.

Your book's concepts become literal in agent work:

| Book concept | In an agent session |
|---|---|
| The frame | What's in context is everything the model can reason with; what's missing produces no error bar |
| Laundering (*blanchiment*) | **Compaction**: a summary drops conditions and caveats |
| Handoff between people | **Subagent brief** |
| Frame as a common cause | **A reviewer given the producer's framing** shares its blind spot |

The full architecture, mapped to what exists:

| Layer | Exists in | Missing |
|---|---|---|
| Capture | llmgrab | — |
| Window as segments with lineage | contextOrchestrator | lineage is 1-to-1 edit history; laundering needs **many-to-1 compression edges** (segments A, B, C → summary S) |
| Epistemic overlay | frameEngine | link from graph nodes to the segments that hold them |
| Decision layer (options, stakes, p* = ΔU/(ΔU+L), value of information) | 2022 book, RESS 2020 | **no code** |
| Measurement (escape rate) | contextOrchestrator design docs only | **everything** (runner, planted-error evaluator) |

The object the floating idea is really about is the **compression edge**. That is where conditions and caveats get dropped: at compaction, in a subagent brief, when ten tool calls become one conclusion. contextOrchestrator's `derived_from` models "persona v2 edited from v1", not "these three segments were compressed into this summary". *(Point from Gemini's digest.)*

**What will become generic, and what stays yours:**
- *Generic soon:* "a DAG or canvas of the context window." Agent vendors and tracing tools are already moving there.
- *Yours:* the epistemic statuses, the decision layer, and *measuring* whether checks work.

**Neighbouring fields to position against.** None of these appears in the corpus, and a reviewer from any of them will ask first. *References are from memory; verify them.*
- **Assurance and safety cases:**
  - GSN, Claims–Arguments–Evidence;
  - Bloomfield & Rushby's *Assurance 2.0* with *defeaters*;
  - eliminative argumentation (CMU SEI);
  - confidence in assurance cases via Dempster–Shafer or subjective logic;
  - "AI safety cases" (e.g. Clymer et al. 2024).

  frameEngine maps onto this almost one to one, and the LOCA example *is* a safety case. This is also a **hiring vocabulary**: nuclear, aerospace, automotive (ISO 26262), and now AI.
- **Simulation VVUQ and model credibility:** Oberkampf & Roy; the ASME V&V standards. Note that V&V 10 is solid mechanics and V&V 20 is CFD and heat transfer, while V&V 40 is specific to medical devices, so don't cite it as a general standard. Your home field, and the natural route for "extend V&V to hybrid physics + ML/LLM workflows".
- **SOTIF (ISO 21448), automotive:** hazards from specification gaps and out-of-scope conditions rather than component faults. That is close to your "out-of-frame" row, written as an industrial standard. *(VVUQ and SOTIF were suggested by Gemini.)*
- **AI oversight:** scalable oversight, debate, AI control, weak-to-strong supervision, self-preference of LLM judges.
- **Safety science:** Reason, Perrow, Leveson (STAMP), automation bias.
- **Design diversity and common cause:** Eckhardt–Lee, Littlewood–Miller, beta-factor models.

## 5. The pattern to manage

The ambitious tools all stopped before their research question:
- frameEngine: paused at phase 6;
- contextOrchestrator: stopped at M1 of 5;
- context-curator: unfinished;
- the canvas: personal use only.

contextOrchestrator shows the mechanism most clearly. Its design explicitly fences off "structure recovery" (what does this window contain?) as research not to be smuggled in. That is your floating idea, scheduled after five milestones of infrastructure. Agents make specs and scaffolds nearly free: about 84 KB of design docs went with two days of code.

In your own words, **production outran evaluation**: nothing faced an outside comparator, meaning a user, a reader or data. The fix is a rule, not more willpower:

- **The research question comes first, and infrastructure is throwaway.**
- **No dashboard before a result exists.**
- **Each project gets a stopping date and one outside reader before any second iteration.**
- **Keep "learning a craft" and "answering a question" as separate projects.**

## 6. Recommendations, ranked

1. **Identity: epistemic engineer, V&V for AI-assisted technical work.**
   - The person who designs how AI-produced analyses get checked: verification-status conventions, where to put the locks, provenance, escape-rate audits.
   - It uses the expert stats/UQ and senior engineering levels, holds up as models improve, and fits CEA now and industrial R&D later.
   - Possible umbrella line (FR, for CV, LinkedIn and the site): *« Ingénieur-chercheur incertitudes & IA de confiance : je conçois les outils et les contrôles qui disent quand on peut se fier à un résultat calculé ou généré. »*
   - It's compatible with both CV variants (A: industrial R&D, B: applied AI).

2. **The measurement experiment (the flagship, next 6 weeks).**
   - *Material:* a short, **unclassified** technical analysis in your domain (e.g. the Ballistic UQ case).
   - *Planted errors:*
     - **in-frame:** calculation, unit or parameter errors;
     - **out-of-frame:** an omitted factor or an unstated assumption.
   - *Reviewer conditions:*
     1. same model, with the producer's framing;
     2. same model, given the bare problem;
     3. another vendor, bare problem;
     4. same model, forced through the frameEngine schema: list every claim as EVIDENCED, plus the ASSUMED bridges it rests on. This tests your *remedy*, not only your diagnosis. *(Suggested by Gemini.)*
     5. a human who forms an estimate first, then the model. Even 2–3 colleagues help: the book's claim is that this is the real cross-check.
   - *Scoring:* the detection rate for each planted error **and the false-alarm rate**. Your book's point about PPV and alarm fatigue needs both. Both are deterministic, so no LLM judge is needed.
   - *Prediction (from your two-axis matrix):* in-frame errors get caught at some rate. Out-of-frame errors rarely do, and less often when the reviewer shares the producer's framing. Condition 4 should do better on out-of-frame errors if the schema really turns latent knowledge into explicit assumptions.
   - *Rig:* import pyarchAgent's `agentAPI/` into a flat script that logs to `.jsonl`, with Ollama for local runs. Keep contextOrchestrator's "vary one thing, N trials" discipline, but **don't finish its M2–M5 to get a rig**: they don't exist in code, and building them is the detour this plan avoids.
   - *Why:* it turns the book's central claim into data, it's falsifiable, and it can be published as an arXiv note or workshop paper. It also positions you against AI oversight, the gap flagged on your positioning map.

3. **The decision slice in frameEngine (one day).**
   - Add to the ICF case one decision node (go / rehearse again / add a diagnostic, with stakes and the threshold) and a value-of-information ranking over the ASSUMED and UNKNOWN leaves.
   - It answers the chief designer's real question, *which check is worth doing before the shot?*
   - It also gets around the saturation of min-propagation: when everything is ASSUMED, the root stops discriminating.
   - Give each ASSUMED leaf three fields:
     - a coarse failure-rate tier, i.e. volatility or track record (e.g. 10⁻³ routine, 10⁻¹ historically volatile);
     - whether a pre-decision check exists, and what it costs;
     - how likely that check is to catch a failure.
     
     Together with the stakes, that gives an expected-value-of-sample-information ranking over checks. This is your RESS 2020 work applied directly. Subjective Logic can be set aside for this slice.
   - Write it as a standalone script (plus at most a single-file HTML view) that reads the JSON. Don't reopen the 34k-line frameEngine repo for this.

4. **Write up the book build as a method** (2–4 pages, blog or arXiv): the clearest evidence you have of human–agent hybrid work, and it already exists.

5. **One positioning section** mapping the five conditions and frameEngine onto assurance cases, AI oversight and safety science. It serves the book, the paper and job interviews alike.

6. **Five market conversations** with R&D, safety or certification, and AI governance people, ideally around Clermont. Show the essay plus results from #2 or #3. The question: is "the person who decides when an AI-produced result can be trusted" a role you would hire for, or do you only hire "AI engineers"?

**Park:**
- pure dev or data engineering as a target role (most exposed);
- the full context-console product (bidirectional coupling, red-team agents per node, dashboards) until #2 and #3 have produced something;
- new curricula or explainers, unless they serve #1.

**Keep, as support:** teaching judgment (UQ training, talks). It builds on the rest and opens doors inside organisations.

## 7. An 8-week plan with stopping points

| Weeks | Work | Done when | Stop or rethink if |
|---|---|---|---|
| 1 | Decision slice on ICF (#3); pick the experiment material; write the error list and the prediction **before** running anything | Value-of-information ranking shown; protocol fits on one page | The protocol needs new infrastructure beyond about 2 days |
| 2–4 | Run the experiment (#2): 5 conditions × N trials, local and cloud (human condition as feasible) | Detection table by error class × condition | No real effect *and* no clear lesson: write that up as a negative result, don't extend |
| 2–8 | Five conversations (#6), in parallel | Notes on how each person reacted | Nobody recognises the role: rethink the framing, not the skills |
| 5–6 | Write-up: results + positioning section (#5) | Draft read by one outside reader (safety/certification engineer or CEA colleague) | — |
| 7–8 | Book-build method note (#4); update the CV and the portfolio site (which stops at May 2026, so all of Jun–Nov is missing) with the umbrella line and real results | Both published | — |

## 8. Questions only you can answer

1. Can the experiment run at CEA with colleagues as reviewers, on unclassified material, or does it stay a solo setup?
2. Near term: are you after a salaried anchor (Clermont first), or also weighing independent consulting or research?
3. When you picture the context console, who is at the screen: a single analyst steering an investigation, or a team auditing a high-stakes decision? (They lead to different tools: context-curator versus frameEngine.)
4. What is the real cost-benefit of moving around Clermont versus a remote-first role, given that the target lane is narrower than "data engineer"?

## 9. Caveats on this digest

- **The agreement between Gemini and Claude is weak evidence.** Both read the same LLM-written summaries, and both missed assurance cases and the contents of the repos until they were pointed out. That's the "single lender" case from your book. Your best comparators are a safety or certification engineer and a CEA colleague, not another model.
- **The literature references above are from memory.** Verify them before citing.
- **Market claims are untested.** None of the market statements here (which roles exist around Clermont, how employers read the profile) has been checked. The conversations in #6 are there to do that.

## 10. Cross-read with Gemini's digest (`digest_gemini.md`)

**Corrections I accepted and folded in above:**
- contextOrchestrator's Run / Experiment / Evaluator are **design only**, not code. I had laundered "designed" into "ready rig" myself. This is also noted as an erratum in `model_answers.md`.
- The relevant data structure is the **many-to-1 compression edge**, not 1-to-1 version lineage.
- Experiment: the **schema-forced elicitation** condition and the **false-alarm rate** were added.
- Decision slice: **three explicit fields per ASSUMED leaf** feeding a value-of-information ranking, in a standalone script.
- **VVUQ** and **SOTIF** added as neighbouring vocabularies; **portfolio site** update added.

**Where I differ from Gemini, or would check its claims:**
- **The independence note is overstated.** Gemini's digest says it was written without reading `digest_claude.md`, but it did read `model_answers.md`, which already contained my comments: both slices, assurance cases, the stall diagnosis. Most of the convergence is adoption, not independent confirmation. Treat the two digests as one line of reasoning reviewed twice, not two witnesses.
- **"Subjective Logic caused the leaf-test bugs"** isn't what the ICF JSON says. Its note cites a leaf-handling bug (Finding 1) that changed how nodes were decomposed. It doesn't blame Subjective Logic. Setting SL aside for the slice is still reasonable.
- **ASME V&V 40** is the medical-device standard; for engineering, cite V&V 10 and V&V 20.
- **"The ICF elicitation solves the salience-omission problem"** is a hypothesis, not a result. The volatile assumptions the LLM surfaced (mix, LPI, symmetry) are textbook NIF failure modes, so out-of-frame for the case but in-frame for the literature. That's exactly why condition 4 belongs in the experiment.
- **"Your SWE apprenticeship already succeeded"** is judged from about 250 lines plus a vendored substrate. Plausible, but it's encouragement, not evidence a recruiter would accept.
- **Michelin** is named again as a target in Gemini's digest; it's still untested.

**Agreed by both, and worth keeping:**
- the identity: a senior modelling and UQ engineer who builds and governs AI tools, not a mid-level dev;
- the anti-stall rules;
- the order: decision slice → escape-rate experiment → surface the work and test the market;
- **an outside reader before any second iteration.**
