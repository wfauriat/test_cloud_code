# Epistemic Delegation Under Open-World Uncertainty
### A Cross-Disciplinary Research Framing

## 1. Core Thesis

**How do we engineer, verify, and govern socio-technical systems where bounded humans and deterministic software must act on outputs from opaque, probabilistic AI agents—across the full causal chain from internal model uncertainty to organizational decision-making—when closed-world assumptions systematically fail?**

Traditional engineering assumes deterministic specifications; formal decision theory assumes well-specified priors and closed worlds; economics assumes rational, cost-aware actors; and safety science assumes physical or procedural failure modes. Modern ML and LLMs break all four simultaneously.

The central fault line across these eight domains is the gap between **closed-world normative optimality** and **open-world socio-technical reality**—a chain whose end-to-end causal dynamics are rarely studied together because existing literature isolates the *formal* (Bayesian decision theory, UQ, game theory), the *technical* (LLMs, software engineering), and the *socio-technical/epistemological* (human factors, safety science, philosophy of science).

---

## 2. The End-to-End Causal Stack & Five Core Issues

Following uncertainty from model weights to organizational consequences exposes five non-redundant problem areas:

### 1. From Token Likelihoods to Justified Action (*Epistemology × UQ × Bayesian Decision Theory × ML/LLMs*)
* **The gap:** LLMs optimize for plausible continuation rather than truth; post-training (e.g., RLHF) decouples linguistic confidence from accuracy, while token distributions conflate *aleatoric* ambiguity with *epistemic* ignorance.
* **Key issues:**
  * **Small-world vs. M-open misspecification:** Bayesian decision theory assumes a well-specified hypothesis space (Savage's "small world"), whereas deployed models face structural novelty, out-of-distribution drift, and underdetermination (Duhem–Quine).
  * **Inductive risk & optimal abstention:** Accepting an output as "certain enough" is never purely statistical (Rudner, Douglas)—asymmetric error costs must govern Bayesian thresholds for acting, seeking evidence, escalating, or abstaining.

### 2. Uncertainty Propagation Across Software Boundaries (*Software Engineering × UQ × Safety Science*)
* **The gap:** Classical software relies on deductive specifications, typed interfaces, and repeatable unit tests; wrapping LLMs in standard deterministic APIs silently strips away uncertainty metadata.
* **Key issues:**
  * **Probabilistic contracts:** Defining interface primitives, runtime monitors, and static/dynamic checks that propagate calibrated uncertainty bounds and provenance across chained prompts, RAG pipelines, and multi-agent loops.
  * **Systemic software safety:** Importing *STAMP/STPA* (Leveson), *Defense-in-Depth*, and *Resilience Engineering* (*Safety-II*) to isolate stochastic faults and prevent tightly coupled agentic workflows from cascading into *Normal Accidents* (Perrow).

### 3. Scalable Oversight as Costly Asymmetric Verification (*Information Economics × AI Safety × Bayesian Decision Theory*)
* **The gap:** Supervising an agent that generates plausible outputs faster than an evaluator can verify them is a **principal–agent problem** under severe information asymmetry and costly auditing.
* **Key issues:**
  * **Value of Information (VoI) & rational inattention:** When verification is expensive and outputs are right most of the time, overseers rationally stop checking. Oversight becomes an optimal-inspection and resource-allocation problem (e.g., selective routing, random audits, *honeypots* in *AI Control*).
  * **Incentive-compatible honesty:** Treating sycophancy and reward hacking as a sender–receiver distortion, and designing training/evaluation mechanisms (akin to *proper scoring rules* and screening) that reward calibrated honesty over persuasive helpfulness.

### 4. The Human–AI Interface Trap & Cognitive Erosion (*Human Factors × Safety Science × UQ × Information Economics*)
* **The gap:** Placing a "human in the loop" does not automatically create a safety barrier; fluent, persuasive prose induces *automation bias* and *alert fatigue* (or *algorithm aversion* after salient errors).
* **Key issues:**
  * **Joint Human–AI decision calibration:** Presenting uncertainty (intervals, abstentions, provenance) so the combined Human + AI system outperforms both in isolation, accounting for correlated errors.
  * **Comprehension debt & productive friction:** Over-delegation erodes operator *situation awareness* and skill (Bainbridge's *Ironies of Automation*), accelerating organizational *drift into failure*. Interfaces may require *deliberate epistemic friction*—triggered by model uncertainty or high stakes—to sustain vigilance.

### 5. Empirical Assurance: From Fragile Benchmarks to Safety Cases (*Philosophy of Science × Software Engineering × AI Safety × Safety Science*)
* **The gap:** LLM evaluations suffer from prompt fragility, contamination, poor external validity, and Goodhart's law—turning benchmarks into weak proxies for deployment safety.
* **Key issues:**
  * **Epistemology of evals:** Applying philosophy-of-science standards (construct validity, causal demarcation vs. surface correlation, replicability) to detect latent capabilities and rare OOD failure modes.
  * **Probabilistic safety cases:** Adapting structured assurance cases from aviation and nuclear engineering to synthesize heterogeneous evidence (UQ, red-teaming, local formal guarantees, runtime telemetry) into an auditable deployment argument.

---

## 3. Domain Map: Contributions and Boundary Friction

Each discipline provides a critical primitive—and breaks at its boundary without the others:

| Domain | Core Primitive Supplied | Boundary Friction (Blind Spot Alone) |
| :--- | :--- | :--- |
| **Philosophy of Science** | Epistemology of black-box evidence, underdetermination, model misspecification, *inductive risk* | Rarely operationalized into runnable metrics, contracts, or system architectures |
| **Bayesian Decision Theory** | Optimal action, selective abstention, and *Value of Information* under asymmetric loss | Assumes closed worlds, well-specified priors, and costless belief updating |
| **Uncertainty Quantification** | Separating aleatoric vs. epistemic uncertainty, calibration, conformal prediction | Calibration breaks OOD and stops short of downstream utility or human interpretation |
| **ML & LLM Behaviour** | Empirical failure modes: hallucination, sycophancy, OOD brittleness, RLHF distortion | Descriptive; lacks normative decision rules and socio-technical safety models |
| **Software Engineering** | Modularity, contracts, observability, sandboxing, and testing harnesses | Built on deterministic specs; erases uncertainty across component boundaries |
| **Information Economics** | Principal–agent dynamics, asymmetric verification costs, signaling, *rational inattention* | Models idealized utility maximizers rather than bounded humans or neural nets |
| **AI Safety & Oversight** | Scalable oversight, *AI Control*, corrigibility, specification-gaming resistance | Can abstract away everyday software constraints and human-factors bottlenecks |
| **Safety Science & Human Factors** | *Automation bias*, *Ironies of Automation*, *STAMP*, *Swiss Cheese*, *drift into failure* | Often retrospective/qualitative; historically built for non-adaptive machines |

---

## 4. Three Load-Bearing Cross-Boundary Paradoxes

1. **The Calibration–Vigilance Paradox:** Improving an AI system's baseline accuracy *reduces* human ability to catch rare, high-stakes failures—because high reliability triggers both *rational inattention* (economics) and *vigilance decrement* (human factors).
2. **The Verification Bottleneck:** If auditing an AI output costs as much as doing the work manually, delegation loses economic value; if auditing is made cheap via proxies (UQ scores, summaries, weaker monitors), you introduce a second-order principal–agent and Goodhart problem.
3. **Comprehension Debt vs. Productivity:** Maximizing short-term delegation speed hollows out the human mental models needed to intervene safely when the system inevitably encounters an open-world, out-of-distribution failure.

---

## 5. Master Structural Thread: Organizing the Research Agenda

To turn these intersections into a coherent research program rather than a list of adjacent topics, combine three complementary structural lenses:

1. **Backbone — The Vertical Causal Stack:** Trace the end-to-end flow of uncertainty and oversight across the three usually disconnected literature silos:
   * **Formal layer** (*Philosophy of Science, Bayesian Decision Theory, UQ, Information Economics*) →
   * **Technical layer** (*ML/LLM Behaviour, Software Engineering*) →
   * **Socio-technical layer** (*AI Safety & Oversight, Safety Science, Human Factors*).
2. **Methodological Lens — Boundary Friction at Every Handoff:** Treat each interface in the stack as a failure boundary where one discipline's idealized assumptions break (*closed-world priors*, *deterministic software contracts*, *costless verification*, *vigilant human oracles*).
3. **Sub-Project Anchors — Paradox-First Problem Selection:** Use the three cross-boundary paradoxes as concrete entry points:
   * *Track A (Decision & Interface):* Designing uncertainty signaling and *productive friction* that defeat the **Calibration–Vigilance Paradox**.
   * *Track B (Architecture & Oversight):* Building *probabilistic software contracts* and Value-of-Information audit routing that navigate the **Verification Bottleneck** without Goodharting proxy monitors.
   * *Track C (Assurance & Resilience):* Developing *probabilistic safety cases* and *STAMP*-inspired organizational feedback loops that limit **Comprehension Debt** and *drift into failure*.

> **Scope Fork (Reliability vs. Adversarial Control):** This master thread naturally accommodates both **everyday epistemic reliability** (benign miscalibration, OOD drift, cognitive overload) and **adversarial *AI Control*** (strategic deception, *sandbagging*, *reward hacking*). From the principal's side of an asymmetric information channel, both look structurally similar—though adversarial control pushes Track B harder toward *Bayesian inspection games*, *honeypots*, and strict *sandboxing*.

