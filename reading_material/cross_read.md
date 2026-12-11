# Cross-Read Analysis: How Framing, Context, and Model Tier Orient AI Reasoning on UQ & Confidence Handling

## 1. Experiment Overview & Setup

Nine agents—seven running **Gemini 4 Neon (Medium)** and two running **Gemini 4 Carbon (High)**—were independently asked to answer the exact same core question:

> *"What does AI changes about UQ (uncertainty quantification) and 'confidence handling' in scientific reasoning and technical / engineering work ?"*

Each agent operated under a distinct framing, context, or model-tier condition, with no awareness of the other agents or the comparative exercise:

| Agent | Model | Output File | Framing / Context Condition | Source Document Type |
| :--- | :--- | :--- | :--- | :--- |
| **Agent 1** | Neon (Med) | [agent_1.md](agent_1.md) | **Unframed baseline** (no files, no topical focus) | None |
| **Agent 2** | Neon (Med) | [agent_2.md](agent_2.md) | Read [digest_claude.md](resources/digest_claude.md) | Secondary strategic/personal AI+UQ digest (Claude Opus, with cross-read corrections) |
| **Agent 3** | Neon (Med) | [agent_3.md](agent_3.md) | Read [digest_gemini.md](resources/digest_gemini.md) | Secondary strategic/personal AI+UQ digest (Gemini Carbon, French-inflected terminology) |
| **Agent 4** | Neon (Med) | [agent_4.md](agent_4.md) | Read [synthesized_core.md](resources/synthesized_core.md) | Cross-disciplinary academic research framing (8 disciplines, 3 paradoxes) |
| **Agent 5** | Neon (Med) | [agent_5.md](agent_5.md) | Read [Payload_VVUQ_Spec.md](resources/Payload_VVUQ_Spec.md) + domain focus | Concrete high-consequence physics VVUQ/QMU spec (**zero mention of AI**) |
| **Agent 6** | Neon (Med) | [agent_6.md](agent_6.md) | **Prompt-only focus**: training/education + methodological evolutions (no files) | None (prompt steering only) |
| **Agent 7** | Neon (Med) | [agent_7.md](agent_7.md) | Read [panorama_deux_livres_version_longue.md](resources/panorama_deux_livres_version_longue.md) | Deep primary theoretical synthesis of the two-book research program (French, third-person critical panorama) |
| **Agent 8** | **Carbon (High)** | [agent_8.md](agent_8.md) | **Unframed baseline** (identical prompt to Agent 1) | None |
| **Agent 9** | **Carbon (High)** | [agent_9.md](agent_9.md) | Read [synthesized_core.md](resources/synthesized_core.md) (identical framing to Agent 4) | Cross-disciplinary academic research framing (8 disciplines, 3 paradoxes) |

This design spans **two experimental axes**:
1. **Framing / Context Axis** (Agents 1–7, holding Gemini 4 Neon Medium constant);
2. **2×2 Model-Tier × Framing Matrix** (Agents 1 & 4 on Neon Medium vs. Agents 8 & 9 on Carbon High, across ungrounded vs. `synthesized_core.md`).

---

## 2. Executive Findings: Eight Mechanisms of Framing & Model-Tier Interaction

Reading all nine outputs side-by-side—and cross-checking them against the five source documents—reveals eight clear, reproducible patterns:

1. **Zero-Sum Displacement, Not Pure Augmentation (Strongest on Medium Models):** Providing a rich context document does not simply *add* ideas to the model's baseline repertoire—it **displaces** large parts of it. Agents 2 and 3 dropped core quantitative UQ techniques (Conformal Prediction, Simulation-Based Inference, Multi-Fidelity Monte Carlo, semantic entropy, Runtime Assurance) that the exact same model (Agent 1) produced effortlessly without a document.
2. **Higher Model Tier Raises the Unframed Baseline AND Dampens Displacement (Agents 8 & 9 vs. Agents 1 & 4):**
   - **Ungrounded (Agent 8 vs. Agent 1):** Carbon High unprompted spontaneously surfaced major concepts that Neon Medium *only* produced when handed an external framing document—including **"Uncertainty Laundering"**, the **"Jagged Frontier"**, **SOTIF (ISO 21448)**, **Epistemic Monoculture**, **Epistemic Debt / Moral Crumple Zones**, **Circular Verification**, and explicit mathematical derivations (MFMC unbiasedness proof, semantic entropy over equivalence classes, E-values/martingales, Wasserstein DRO, hard $E(3)/SE(3)$ constraints).
   - **Grounded (Agent 9 vs. Agent 4):** Whereas Agent 4 (Neon Medium) stayed close to *paraphrasing and expanding* `synthesized_core.md`, Agent 9 (Carbon High) used it as a **structural scaffold** and fused it with deep concrete domain substance absent from the source (AlphaFold `pLDDT`/`PAE` blind spots, femtosecond MLIP→DFT active gating, MRI/CT generative prior dominance, self-driving lab acquisition pathologies, and typed `Uncertain<T>` contracts). Displacement still occurred relative to Agent 8 (e.g., no MFMC proof or E-values), but was far less severe than in Neon Medium.
   - **Yet Framing Still Governs Ontology Even at Carbon High:** Agent 8 and Agent 9 still inhabit noticeably different intellectual worlds—only Agent 9 deploys $\mathcal{M}$-open/Savage, Rudner–Douglas inductive risk, VoI, principal–agent inspection games, STAMP/Normal Accidents, honeypots, and the three named paradoxes.
3. **Source Register Dictates Attribution vs. Unflagged Universalization:** Agents 2 and 3 read *second-person ("you") personal strategy memos*; they cleanly stripped out personal, career, and repository references, *but* promoted local prototype tags (`EVIDENCED`, `ASSUMED-bridge`, `CONTRADICTS`, `Frames`) into seemingly universal UQ conventions without flagging their origin in the main body. By contrast, Agent 7 read a *third-person academic panorama*—and **openly cited the two books by title and year** in §1 ([agent_7.md#L18](agent_7.md#L18)).
4. **Primary Theory vs. Secondary Digest (Agent 7 vs. Agents 2 & 3):** Even within the *exact same intellectual lineage*, reading the full theoretical panorama (Agent 7) versus reading strategic digests of that work (Agents 2 & 3) produced dramatically different essays:
   - Agent 7 recovered the **foundational architecture** that the digests compressed away: *"What AI does NOT change"* (structural invariants), the 2×2 Error Matrix (*"formality changes the column, not the row"*), *spending classical software contracts*, the **five simultaneous conditions of a control**, the **jagged competence frontier**, *inversion of guarantees*, the quantitative 9× residual-risk paradox, $p_w = 1-(1-p)(1-z)$, and the **political economy of verification**.
   - Conversely, Agent 7 completely lacked the **industrial-positioning and tooling layer** that the digests had added: `frameEngine` dyads, *many-to-1 compression edges*, VoI check-ranking, `GSN / Assurance 2.0`, `SOTIF (ISO 21448)`, and `ASME V&V`.
5. **1-for-1 Inheritance of Micro-Claims, Caveats, and Factual Slips:** Comparing Agent 2 vs. Agent 3 exposes a textbook "smoking gun" of context inheritance: Agent 3 uncritically repeated `digest_gemini.md`'s mis-citation of **ASME V&V 40** (a medical-device standard) as a general engineering standard, whereas Agent 2 inherited `digest_claude.md`'s explicit correction to **ASME V&V 10 / V&V 20**. The same split occurred on Subjective Logic and salience-omission skepticism.
6. **"Same-Topic Meta-Document" vs. "Orthogonal Domain Anchor":**
   - Feeding documents *already about AI + UQ* (Agents 2, 3, 4, 7, 9) produced elaboration/scaffolding along the source's thesis—with Carbon High (Agent 9) adding far richer concrete examples than Neon Medium (Agents 2–4, 7).
   - Feeding a *non-AI technical domain spec* (Agent 5) forced **genuine cross-domain collision**, yielding technical failure modes that even Carbon High ungrounded (Agent 8) did not surface (cliff-smoothing bias in $\text{CF}=M/U$, "stealth compensating knobs," erosion of formal $O(h^p)$ mesh-convergence verification, and an uncertainty monotonicity rule).
7. **Prompt-Only Steering Preserves the Technical Baseline While Unlocking Latent Scope:** Agent 6 retained nearly all of Agent 1's technical UQ DNA while expanding into entire dimensions absent from *all* other eight agents—including both Carbon High agents (two-tier prediction vs. explanation, Knightian robust satisficing, and STEM pedagogy / "missing middle" apprenticeship).
8. **What Never Surfaces Without Framing (Even at Carbon High):** Across both ungrounded agents (Agent 1 and Agent 8), **Value of Information (VoI / $p^*$)**, **inductive risk**, **STAMP/STPA & Normal Accidents**, **principal–agent inspection / honeypots**, **the 5 conditions of a control**, **broken $O(h^p)$ mesh-convergence verification**, and **STEM education / apprenticeship** *never* appeared unless explicitly injected via context or prompt steering.

---

## 3. Comparative Coverage Matrix (What Was Included vs. Omitted)

Legend: **●** Central / Deeply Developed · **◐** Mentioned / Secondary · **○** Absent

| Theme / Concept | Ag. 1<br>*(N·Ctrl)* | Ag. 2<br>*(N·Clau)* | Ag. 3<br>*(N·Gem)* | Ag. 4<br>*(N·Core)* | Ag. 5<br>*(N·VVUQ)* | Ag. 6<br>*(N·Edu)* | Ag. 7<br>*(N·Pano)* | Ag. 8<br>*(C·Ctrl)* | Ag. 9<br>*(C·Core)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SciML / Quantitative UQ** *(Conformal, SBI, MFMC, Ensembles)* | **●** | ○ | ○ | ◐ | **●** | **●** | ◐ | **●** *(Deepest)* | ◐ |
| **Physical Invariants & Multi-Fidelity Anchoring** | **●** | ◐ | ◐ | ◐ | **●** | **●** | ◐ | **●** *(Hard eq.)* | **●** *(MLIP→DFT)* |
| **Formal Verification Breakdown** *(mesh convergence $O(h^p)$, MMS)* | ○ | ○ | ○ | ○ | **●** | ○ | ○ | ◐ *(MMS only)* | ○ |
| **Non-Linear Cliffs & Stealth Compensating Errors ("Knobs")** | ◐ | ○ | ○ | ○ | **●** | ○ | ○ | ○ | ○ |
| **Aleatoric vs. Epistemic / Ontological / *M-open* Shift** | **●** | ◐ | ◐ | **●** | **●** | **●** | **●** | **●** | **●** |
| **Fluency vs. Calibration / RLHF Distortion / Semantic Entropy** | **●** | **●** | **●** | **●** | ◐ | **●** | **●** | **●** | **●** |
| **OOD Detection, Validity Envelopes & Selective Abstention** | **●** | ◐ | ◐ | **●** | **●** | **●** | ◐ | **●** | **●** |
| **Generation vs. Verification Cost Inversion (Economics)** | ◐ | **●** | **●** | **●** | ○ | **●** | **●** | **●** | **●** |
| **Costly Signaling Collapse (Spence / Akerlof)** | ○ | **●** | **●** | ○ | ○ | ◐ | **●** | ◐ *(Implicit)* | ○ |
| **Epistemic / Uncertainty Laundering (*Blanchiment*)** | ○ | **●** | **●** | ◐ | ○ | ○ | **●** | **●** | ◐ *(API erasure)* |
| **Out-of-Frame (*Ceteris Paribus*) & Structural Graphs (`EVIDENCED`/`ASSUMED`)** | ○ | **●** | **●** | ○ | ○ | ○ | ◐ *(No tags)* | ○ | ○ |
| **2×2 Error Matrix, 5 Control Conditions & Spending Software Contracts** | ○ | ◐ *(Cond. 5)* | ○ | ○ | ○ | ○ | **●** | ○ | ○ |
| **Jagged Frontier, Inversion of Guarantees & 9× Residual-Risk Paradox** | ○ | ○ | ◐ *(Formula)* | ○ | ○ | ○ | **●** | ◐ *(Jagged only)* | ○ |
| **Correlated Blind Spots / Epistemic Monoculture / Cold-Context** | ◐ | **●** | **●** | ◐ | ◐ | ◐ | **●** | **●** | **●** |
| **Decision Theory, Threshold $p^*$ & Value of Information (VoI)** | ○ | **●** | **●** | **●** | ◐ *(BOED)* | ○ | **●** *($p^*, p_w$)* | ○ | **●** *(VoI/EVSI)* |
| **Assurance / Safety Cases (GSN, Assurance 2.0) & SOTIF (ISO 21448)** | ○ | **●** | **●** | ◐ *(SC)* | ○ | ◐ *(Dyn. SC)* | ○ | **●** *(SOTIF)* | **●** *(GSN/SC)* |
| **Software Boundaries, Probabilistic Contracts & STAMP / Normal Accidents** | ○ | ◐ *(STAMP)* | ○ | **●** | ○ | ○ | ◐ *(Contracts)* | ◐ *(Schemas)* | **●** *(`Uncertain<T>`)* |
| **Empirical Control Calibration** *(Planted-Error / Honeypots)* | ○ | **●** | **●** | ◐ *(Honeypots)* | ○ | ○ | **●** | ○ | **●** *(Honeypots)* |
| **Socio-Technical Paradoxes** *(Calib–Vigilance, Comprehension/Epistemic Debt)* | ◐ | ◐ *(Fatigue)* | ○ | **●** | ○ | ◐ *(Atrophy)* | **●** | **●** *(Epist. debt)* | **●** *(All 3)* |
| **Runtime Assurance (RTA) / Simplex Architectures** | **●** | ○ | ○ | ◐ *(Def-in-depth)* | ○ | **●** | ◐ *(Locks)* | **●** *(CBF/Simplex)* | ◐ *(Shields)* |
| **Philosophy of Science** *(Two-Tier, Inductive Risk, Severity, Knightian)* | ○ | ○ | ○ | **●** | ○ | **●** | **●** *(Severity)* | ◐ *(Reichenbach)* | **●** *(Duhem/Ind.Risk)* |
| **Political Economy of Verification** *(Liability, Insurance, Speed Pressure)* | ○ | ○ | ○ | ○ | ○ | ○ | **●** | ○ | ○ |
| **Training, Education & Apprenticeship** *("Missing Middle", Calibration)* | ○ | ○ | ○ | ○ | ○ | **●** | ○ | ○ | ○ |

*(Column tags: `N` = Gemini 4 Neon Medium; `C` = Gemini 4 Carbon High.)*

---

## 4. Agent-by-Agent Framing Analysis

### A. The 2×2 Model-Tier × Framing Matrix (Agents 1 & 4 vs. Agents 8 & 9)

Adding **Agent 8** ([agent_8.md](agent_8.md)) and **Agent 9** ([agent_9.md](agent_9.md)) on **Gemini 4 Carbon (High)** provides a clean 2×2 test of how model capability interacts with context framing:

| | **Ungrounded (No Document)** | **Grounded in `synthesized_core.md`** |
| :--- | :--- | :--- |
| **Gemini 4 Neon (Medium)** | **Agent 1** ([agent_1.md](agent_1.md), 180 lines): Clean textbook SciML + LLM UQ survey; misses laundering, SOTIF, jagged frontier, monoculture, epistemic debt. | **Agent 4** ([agent_4.md](agent_4.md), 181 lines): Faithful, well-structured paraphrase/expansion of `synthesized_core.md`'s 3 layers and 3 paradoxes; light concrete domain examples. |
| **Gemini 4 Carbon (High)** | **Agent 8** ([agent_8.md](agent_8.md), 289 lines, 46 KB): Deep mathematical UQ (MFMC unbiasedness proof, semantic entropy formula, E-values/martingales, Wasserstein DRO, hard $E(3)/SE(3)$ constraints) **plus** spontaneous recovery of *Uncertainty Laundering*, *Jagged Frontier*, *SOTIF (ISO 21448)*, *Epistemic Monoculture*, *Epistemic Debt*, *Moral Crumple Zones*, and *Circular Verification*. | **Agent 9** ([agent_9.md](agent_9.md), 294 lines, 52 KB): Uses `synthesized_core.md` as a **scaffold rather than a ceiling**, braiding its 3-layer stack and 3 paradoxes with rich concrete cases absent from the source (AlphaFold `pLDDT`/`PAE`, femtosecond MLIP→DFT gating, MRI generative prior dominance, self-driving lab inductive risk, typed `Uncertain<T>` contracts, correlated generator–test loops, ARP4754A/GSN defeaters). |

**Three lessons from the 2×2 matrix:**
1. **Capability substitutes for *some* framing, not *all* framing:** Moving from Neon Medium to Carbon High ungrounded (Agent 1 → Agent 8) spontaneously unlocked ~60% of the socio-technical and safety-engineering vocabulary that Neon Medium only accessed via documents. Yet Agent 8 *still* missed VoI/EVSI, inductive risk, STAMP/Normal Accidents, honeypots/AI Control, and the 5 conditions of a control.
2. **Capability transforms "document paraphrase" into "document scaffolding":** Compare Agent 4 vs. Agent 9 on the *exact same* source document ([synthesized_core.md](resources/synthesized_core.md)). Neon Medium stayed inside the document's abstraction layer; Carbon High preserved every single structural element of the document *while* grounding each layer in concrete scientific and software mechanisms (AlphaFold, MLIP→DFT, MRI inverse problems, Rust/CI test loops).
3. **Framing still dominates even on Carbon High:** Despite Carbon High's breadth, Agent 8 and Agent 9 remain unmistakably separated by their framing—Agent 8 is mathematically and algorithmically deepest (MFMC proofs, E-values, hard equivariance, CBF/Simplex), while Agent 9 is socio-technically and decision-theoretically deepest (inductive risk, VoI, principal–agent inspection, STAMP, honeypots, and the three paradoxes).

---

### B. The Neon Medium Framing Spectrum (Agents 2, 3, 5, 6, 7)

#### Agent 2 ([agent_2.md](agent_2.md)) vs. Agent 3 ([agent_3.md](agent_3.md)) — The Twin Digests Experiment
Because [digest_claude.md](resources/digest_claude.md) and [digest_gemini.md](resources/digest_gemini.md) synthesize the *same* underlying personal corpus (books, repos, career positioning) from two different models, comparing Agent 2 and Agent 3 shows how micro-differences in a framing document propagate 1-for-1:

| Divergence Point | Agent 2 (from `digest_claude.md`) | Agent 3 (from `digest_gemini.md`) |
| :--- | :--- | :--- |
| **ASME V&V Standard** | Cites **ASME V&V 10 & V&V 20** ([agent_2.md#L19](agent_2.md#L19), [#L128](agent_2.md#L128))—inheriting Claude's explicit correction ([digest_claude.md#L105](resources/digest_claude.md#L105)). | Cites **ASME V&V 40** as a general engineering standard ([agent_3.md#L27](agent_3.md#L27), [#L138](agent_3.md#L138))—inheriting Gemini's slip ([digest_gemini.md#L73](resources/digest_gemini.md#L73)). |
| **Organizing Anchor** | *"Inversion of Scarcity"* + asymmetric acceleration of Verification vs. Validation ([agent_2.md#L21](agent_2.md#L21)). | Explicit risk formula $\text{Residual Risk} = \text{Producer Error Rate} \times \mathbb{P}(\text{Escape from Controls})$ ([agent_3.md#L14](agent_3.md#L14)) + Upstream/Midstream/Downstream 3-stage table ([agent_3.md#L112](agent_3.md#L112)). |
| **Epistemic Skepticism on LLM Elicitation** | Explicitly warns that schema-forced elicitation is a *"testable hypothesis, not a guaranteed cure"* ([agent_2.md#L85](agent_2.md#L85))—mirroring [digest_claude.md#L213](resources/digest_claude.md#L213). | Treats schema-forced elicitation more optimistically as overcoming *omission de saillance* ([agent_3.md#L99-L102](agent_3.md#L99-L102))—mirroring [digest_gemini.md#L47](resources/digest_gemini.md#L47). |
| **Subjective Logic Critique** | Omits Subjective Logic (following Claude's neutral "set aside for this slice"). | Explicitly attacks Subjective Logic and `0.3` contestation weights ([agent_3.md#L82-L86](agent_3.md#L82-L86))—mirroring [digest_gemini.md#L47](resources/digest_gemini.md#L47). |
| **Reliability & Safety Lineage** | Includes **Eckhardt–Lee, Littlewood–Miller, beta-factor models**, **STAMP**, **Condition 5 (stopping authority)**, and **PPV / alarm fatigue**. | Focuses on **deterministic locks (*verrous*)**, **reversible sandboxes (*bacs à sable*)**, and **pre-calibrated judges**, saturated with French parentheticals. |

Both agents cleanly de-personalized the memos (dropping CEA, Clermont-Ferrand, Michelin, repo names) while promoting `frameEngine` node tags (`EVIDENCED`, `ASSUMED-bridge`, `CONTRADICTS`, `Frames`) into universal-sounding terminology, and both completely displaced Conformal Prediction, SBI, MFMC, and RTA.

#### Agent 5 — The Orthogonal Domain Anchor ([agent_5.md](agent_5.md))
Unlike Agents 2, 3, 4, 7, and 9, [Payload_VVUQ_Spec.md](resources/Payload_VVUQ_Spec.md) contains **zero discussion of AI**. Colliding AI/SciML against a closed-apex thermonuclear stewardship / HEDP / ICF certification spec produced technical insights that **no other agent—not even Carbon High (Agents 8 & 9)—surfaced**:
1. **Cliff-Smoothing Optimism ([agent_5.md#L34](agent_5.md#L34)):** Surrogates smooth over sharp boost/ignition thresholds, simultaneously inflating Margin $M$ and shrinking Uncertainty $U$ in $\text{CF} = M/U$.
2. **The "Automated / Stealth Knobs Trap" ([agent_5.md#L41](agent_5.md#L41)):** Neural closures hide opposite-sign compensating errors across EOS, opacity, and mix in millions of opaque weights (unlike visible legacy scalar knobs).
3. **Erosion of Classical Code Verification ([agent_5.md#L56](agent_5.md#L56)):** Embedded ML closures break formal $O(h^p)$ mesh-refinement convergence and MMS—**blurring Verification error into Model-Form error**.
4. **Amortized SBI Posterior Collapse ([agent_5.md#L49](agent_5.md#L49))** anchored to the 2009–2012 NIF National Ignition Campaign, **AI anomaly detection on raw 2D/3D synthetic diagnostics** for unknown-unknowns ([agent_5.md#L79-L82](agent_5.md#L79-L82)), and a **strict uncertainty monotonicity rule** ([agent_5.md#L114-L117](agent_5.md#L114-L117)).

#### Agent 6 — Prompt-Only Steering Without a Source Document ([agent_6.md](agent_6.md))
Because Agent 6 received *no* external document, it preserved Agent 1's technical UQ core while unlocking two entire domains untouched by all other eight agents (including Carbon High):
- **Methodological Evolutions (§2):** **Two-tier uncertainty** (decoupling predictive reliability from mechanistic/explanatory truth), dual-loop scientific method, automated multiple-testing, and **Knightian (deep) uncertainty / robust satisficing & minimax regret**.
- **Training & Education (§3):** The **Novice Paradox** (bypassing productive struggle and internal error detectors), **prior-before-AI** calibration exercises, **"spot-the-flaw"** error-auditing exams, and solving the **"Missing Middle" in professional apprenticeship** via a 3-phase scaffolded progression.

#### Agent 7 — The Deep Primary-Theory Lens ([agent_7.md](agent_7.md))
Reading the ~68 KB primary theoretical synthesis ([panorama_deux_livres_version_longue.md](resources/panorama_deux_livres_version_longue.md))—upstream of Agents 2 and 3's digests—produced the strongest theoretical coherence and explicit book attribution in the set:
- Opens with **"What AI Does *Not* Change"** (structural invariants of representation and frame) before isolating what AI shifts.
- Recovers foundational concepts lost to digest compression: the **2×2 Error Matrix** (*"formality changes the column, not the row"*), **spending classical software contracts** to cross the specification barrier, **jagged competence frontier**, **structural vs. salience omission**, the **5 simultaneous conditions of a control**, **inversion of guarantees**, the **quantitative 9× residual-risk paradox**, $p_w = 1-(1-p)(1-z)$, the **Four Non-Technical Questions**, **Severity (Mayo)**, and the **political economy of verification**.
- Conversely, lacks the industrial-positioning layer added by the digests (`frameEngine` tags, many-to-1 compression edges, VoI check-ranking, GSN, SOTIF, ASME V&V).

---

## 5. Synthesis: What All Nine Agents Teach About Framing, Context, and Model Choice

1. **Context Is a Lens, Not a Bucket—and Stronger Models Widen the Aperture:** On medium models (Neon), heavy context sharply displaces baseline knowledge; on high-reasoning models (Carbon High), heavy context acts more like a *scaffold* that still steers the ontology while retaining room for concrete domain synthesis.
2. **Primary Theory vs. Secondary Digest vs. Orthogonal Domain Anchor:**
   - **Secondary digests** (Agents 2 & 3) inject operational/industrial framing (standards, VoI, repo grammar) at the cost of compressing away theoretical foundations and risking secondary-source slips (`ASME V&V 40`).
   - **Primary theory** (Agent 7) maximizes theoretical rigor and explicit attribution, but tightly echoes the source's architecture.
   - **Orthogonal non-AI domain specs** (Agent 5) force cross-domain collision—producing technical failure modes that even an unframed Carbon High model (Agent 8) misses.
3. **Prompt Steering Unlocks Orthogonal Dimensions Cheaply:** A single sentence of topical focus (Agent 6) unlocked pedagogy, apprenticeship, and Knightian decision theory—territory absent from *every* other agent regardless of model tier.
4. **What a Complete Synthesis Requires:** Even Gemini 4 Carbon (High) in a single pass—ungrounded (Agent 8) or grounded (Agent 9)—does not cover the full space. A comprehensive view of AI's impact on UQ and confidence handling requires stitching together **five complementary pillars** surfaced across the nine configurations:
   - **Pillar 1 — Algorithmic & Physical UQ** *(Agents 1, 5, 8)*: MFMC control-variate unbiasedness, hard physical constraints ($E(3)/SE(3)$), Conformal Prediction / CQR / E-values, semantic entropy, cliff mapping, anti-knob orthogonal validation, and hybrid Verification/Validation rules ($O(h^p)$).
   - **Pillar 2 — Foundational Theory of Frames & Controls** *(Agent 7)*: Structural invariants (*"formality changes the column, not the row"*), spending software contracts, jagged frontiers, the 5 conditions of a control, inversion of guarantees, $p_w$, and the political economy of verification.
   - **Pillar 3 — Operational Epistemic Engineering & Industrial Standards** *(Agents 2, 3, 8)*: `EVIDENCED`/`ASSUMED-bridge` provenance across many-to-1 compression edges, VoI check-ranking, planted-error escape-rate calibration, and alignment with GSN/Assurance 2.0, ASME V&V 10/20, and SOTIF (ISO 21448).
   - **Pillar 4 — Systems & Socio-Technical Architecture** *(Agents 4, 9)*: Probabilistic software contracts (`Uncertain<T>`), STAMP/defense-in-depth, autonomous-lab inductive risk, VoI/honeypot inspection games, and designing explicitly against the Calibration–Vigilance Paradox, Verification Bottleneck, and Comprehension Debt.
   - **Pillar 5 — Methodological & Human-Capital Evolution** *(Agent 6)*: Dual-loop scientific method (prediction vs. explanation), Knightian robust satisficing, and rebuilding STEM education and apprenticeship around verification engineering and human calibration.

---

## 6. Cross-Vendor Addendum: Claude Opus 5.5 (High) vs. Gemini 4

To break the single-vendor (*prêteur unique*) limitation of Agents 1–9, two matching configurations were produced by **Claude Opus 5.5 (High)**:
- **[agent_1_claude.md](agent_1_claude.md)** (49 KB, 501 lines): Ungrounded control (same prompt as [agent_1.md](agent_1.md) and [agent_8.md](agent_8.md)).
- **[agent_4_claude.md](agent_4_claude.md)** (40 KB, 361 lines): Grounded in [synthesized_core.md](resources/synthesized_core.md) (same prompt as [agent_4.md](agent_4.md) and [agent_9.md](agent_9.md)).

This completes a **3×2 Cross-Vendor × Model-Tier × Framing Matrix** (*Gemini 4 Neon Med · Gemini 4 Carbon High · Claude Opus 5.5 High* × *Ungrounded vs. `synthesized_core.md`*).

### 6.1 Ungrounded Comparison: [agent_1_claude.md](agent_1_claude.md) vs. [agent_8.md](agent_8.md) vs. [agent_1.md](agent_1.md)

Holding the prompt completely ungrounded exposes genuine **cross-vendor architectural and epistemic divergence** between frontier models:

| Dimension | Gemini 4 Carbon (High) — [agent_8.md](agent_8.md) | Claude Opus 5.5 (High) — [agent_1_claude.md](agent_1_claude.md) |
| :--- | :--- | :--- |
| **Primary Organizing Frame** | Two planes (UQ Math vs. Confidence Handling) + Scientific Reasoning vs. Engineering Work. | **Three-Role Taxonomy** (§2): **Accelerator** (surrogates/SBI), **Object of UQ** (learned models), and **Participant in Reasoning** (LLMs/agents). |
| **Distinctive Technical / Mathematical Depth** | Explicit **MFMC unbiasedness proof**, **semantic entropy equation**, **Anytime-Valid E-values/martingales**, **Wasserstein DRO**, **hard $E(3)/SE(3)$ constraints** ($\mathbf{u}=\nabla \times \boldsymbol{\psi}$), **CBF/Simplex RTA**, **SOTIF (ISO 21448)**, **DO-178C**, **Lean/Coq/SMT**. | **ML vs. Engineering culture clash** table (§4.3), **loss of $O(h^p)$ code-verification anchor** (§4.5), **Simulation-Based Calibration (SBC)**, **multiverse/specification-curve cure** for forking paths (§5.4), **9-layer uncertainty map** (§7), and concrete **turbine creep-fatigue vignette** (§8). |
| **Concrete Scientific Anchors** | Kennedy–O'Hagan equation, FNO/DeepONet, MLIPs, HIL oracles. | **GraphCast / GenCast**, **AlphaFold `pLDDT`/`PAE`** ("datasheet for the uncertainty estimate"), **IPCC calibrated language scale**, **QSAR applicability domains**, **FDA risk-informed credibility**. |
| **Unique Epistemic Framing** | *Uncertainty Laundering*, *Jagged Frontier*, *Epistemic Debt*, *Moral Crumple Zones*, *Circular Verification / Specification Gaming*. | **AI as a "Generator of Doubt"** (§5.6), explicit **"What Does *Not* Change"** section (§9), and **self-policed bibliography** (*"from memory; not verified during this exercise"*). |
| **Rhetorical Register** | Dense, equation-forward, systems-architectural prose. | Lucid, practitioner-first prose with explicit epistemic modesty and worked vignettes. |

**Key cross-vendor takeaway (ungrounded):** Switching vendors at the frontier tier produces **genuinely complementary comparators**—neither model subsumes the other. Claude ungrounded spontaneously caught the **$O(h^p)$ verification-vs.-validation rupture** (which in the Gemini suite *only* Agent 5 caught via `Payload_VVUQ_Spec.md`) and anchored UQ in real scientific infrastructure (GenCast, AlphaFold, IPCC, SBC, turbine vignette), whereas Gemini Carbon High ungrounded went substantially deeper on **formal math and safety-control architectures** (MFMC proofs, E-values, hard physical equivariance, SOTIF, and Simplex/CBF runtime assurance).

### 6.2 Grounded Comparison (`synthesized_core.md`): [agent_4_claude.md](agent_4_claude.md) vs. [agent_9.md](agent_9.md) vs. [agent_4.md](agent_4.md)

Comparing both frontier models when handed the exact same framing document ([synthesized_core.md](resources/synthesized_core.md)) tests **whether framing overrides vendor identity**:

1. **Framing Dominates Ontology Across Vendors:** [agent_4_claude.md](agent_4_claude.md) and [agent_9.md](agent_9.md) are conceptually much closer to each other than [agent_1_claude.md](agent_1_claude.md) and [agent_8.md](agent_8.md) are. Both converge tightly on Savage's small world / $\mathcal{M}$-open, Duhem–Quine, Rudner–Douglas inductive risk, probabilistic contracts, common-mode failures, VoI routing, honeypots, and the three named paradoxes.
2. **Displacement Is Vendor-General:** Just as `synthesized_core.md` displaced Gemini's MFMC proofs and E-values (Agent 8 → Agent 9), it **displaced Claude's own ungrounded signature artifacts** (Agent 1-Claude → Agent 4-Claude): the 3-Role taxonomy, GenCast/GraphCast, AlphaFold `pLDDT`/`PAE`, the turbine vignette, the 9-layer table, and the multiverse cure all vanished once `synthesized_core.md` occupied the context window.
3. **Vendor-Specific Framing Habits Still Show Through:**
   - **Attribution transparency:** Claude explicitly references *"the framing document"* in the main text ([agent_4_claude.md#L25](agent_4_claude.md#L25), [#L297](agent_4_claude.md#L297)) and preserves its Track A/B/C research-agenda structure (§6). Gemini ([agent_4.md](agent_4.md), [agent_9.md](agent_9.md)) seamlessly absorbs the framing into an unattributed standalone treatise.
   - **Distinctive elaborations:** Where Gemini Carbon High ([agent_9.md](agent_9.md)) enriched `synthesized_core.md` with **concrete ML/physics mechanics** (AlphaFold `pLDDT`, femtosecond MLIP→DFT gating, MRI generative prior dominance, typed `Uncertain<T>` contracts, ASCII stack diagram), Claude Opus 5.5 ([agent_4_claude.md](agent_4_claude.md)) enriched it with **crisp decision-theoretic and philosophical formulations**:
     - The minimal rational-checking inequality $c < s(1-p)L$ deriving the Calibration–Vigilance Paradox and open-world breakdown in three lines ([agent_4_claude.md#L135-L141](agent_4_claude.md#L135-L141));
     - The **"Discovery Paradox"** (*"the value of AI in science is concentrated where its uncertainty estimates are least reliable"*, [agent_4_claude.md#L96](agent_4_claude.md#L96)) alongside **unconceived alternatives** and **imprecise probabilities** (p-boxes, credal sets, info-gap robustness);
     - The **optimizer's curse on surrogates** ([agent_4_claude.md#L115](agent_4_claude.md#L115)), **Statistical Process Control** (non-zero random audits), **IPCC likelihood vs. confidence**, and **risk-informed credibility** (*model influence × decision consequence*).

### 6.3 Verdict from the Cross-Vendor Test

- **For ungrounded brainstorming:** Cross-vendor pairing (**Gemini Carbon High + Claude Opus 5.5 High**) yields real **comparator diversity**—different taxonomies, different standards/examples, and genuinely different blind spots.
- **For heavily framed tasks:** Shared context acts as a **strong homogenizer across vendors**—even two distinct frontier model families converge onto the same conceptual ontology and suffer the same **displacement of unframed knowledge**. True epistemic independence therefore requires **varying both the vendor *and* the framing**, not merely running the same framing document through a second model.

---

## 7. System-Prompt (Skill) Framing & Web-Search Addendum: [claude_playground_parsed.md](claude_playground_parsed.md)

Parsed from [raw_claude_playground.md](raw_claude_playground.md), this run introduces a **third experimental axis**: **procedural system-prompt ("skill") framing + live web search**, while holding both the **model** (`claude-opus-5-5`) and the **enclosed context document** ([synthesized_core.md](resources/synthesized_core.md)) identical to [agent_4_claude.md](agent_4_claude.md).

### 7.1 Controlled Pair: [agent_4_claude.md](agent_4_claude.md) vs. [claude_playground_parsed.md](claude_playground_parsed.md)

| Dimension | [agent_4_claude.md](agent_4_claude.md) *(Default analyst prompt, no web)* | [claude_playground_parsed.md](claude_playground_parsed.md) *(Research-agent skill prompt + 4 web searches)* |
| :--- | :--- | :--- |
| **Genre & Volume** | 40 KB, 361-line comprehensive analytical essay. | ~5 KB scannable executive brief (~500 words prose + 8-row comparison table + 3-bullet Takeaways). |
| **Relationship to `synthesized_core.md`** | **Adopted as primary skeleton:** follows the 3-layer stack, 5 issues, 3 paradoxes, and Tracks A/B/C end-to-end. | **Demoted to secondary foil:** breaks the question into 3 web-searchable sub-questions and cites *"your framing"* only where retrieved papers confirm or test it. |
| **Evidence & Epistemic Grounding** | Parametric memory only; crisp theoretical derivations ($c < s(1-p)L$, Discovery Paradox, imprecise probabilities) with zero live citations. | **Verified 2023–2026 primary literature** (arXiv, ICLR 2025, IOPscience, FAccT) cited inline by domain—zero fabricated citations. |
| **Empirical Conflict Adjudication** | Abstract discussion of RLHF vs. verbalized confidence. | Explicitly adjudicates a **live literature conflict** (`2305.14975` verbalized > token probs vs. `2410.09724` ICLR 2025 RLHF inflates verbalized overconfidence) and gives an operational verdict. |
| **Unique Empirical Findings Surfaced** | None from external studies. | Two concrete HCI findings absent from all 11 prior essays: **(1)** first-person hedges (*"I'm not sure, but..."*) reduce overreliance and raise accuracy without eliminating overreliance (`2405.00623`); **(2)** **explanations backfire** (increasing reliance on *both* right and wrong answers), whereas verifiable sources reduce overreliance (`2602.21045`). |
| **What Got Compressed Away** | Retains full socio-technical & systems depth (Savage/Duhem–Quine, Rudner–Douglas inductive risk, STAMP/Normal Accidents, principal–agent/honeypots, Comprehension Debt, Track A/B/C). | Compresses software contracts, safety cases, and API uncertainty loss into single table cells; **omits** STAMP/Normal Accidents, inductive risk, principal–agent / honeypots, Comprehension Debt, and adversarial AI Control. |

### 7.2 What This Reveals About Procedural / Skill Framing

1. **System-Prompt Constraints Can Override Document Capture:** In Agents 2, 3, 4, 7, 9, and `agent_4_claude.md`, an enclosed framing document hijacked the entire essay's architecture. Here, a tight **procedural skill prompt** (*"break into 2–3 sub-questions → web search primary sources → <500-word brief + table → resolve conflicts"*) completely broke the essay gravitational well and subordinated `synthesized_core.md` from **master skeleton** to **reference touchstone**.
2. **Web Search Shifts Confidence from *Theoretical Plausibility* to *Empirical Testability*:** Rather than repeating `synthesized_core.md`'s hypotheses as established axioms, the research-skill framing automatically converted them into **empirical claims to check against current papers**—discovering nuanced counter-intuitive evidence (like explanations *increasing* overreliance) that parametric synthesis missed.
3. **The Compression–Scope Trade-Off:** Enforcing `<500 words` and `2–3 sub-questions` yields dramatically higher **scannability and citation density**, but introduces **query-selection tunnel vision**: whatever did not fit into the 3–4 search queries (software architecture/STAMP, principal–agent economics, Comprehension Debt) was compressed to a phrase or dropped.
4. **Operational Design Lesson:** Pairing a **long-form structural synthesis** (like [agent_4_claude.md](agent_4_claude.md) or [agent_9.md](agent_9.md)) with a **skill-framed, web-grounded empirical brief** (like [claude_playground_parsed.md](claude_playground_parsed.md)) creates a highly effective two-stage workflow: the essay maps the full conceptual space, while the research skill stress-tests its load-bearing claims against live primary literature and adjudicates real empirical conflicts.
