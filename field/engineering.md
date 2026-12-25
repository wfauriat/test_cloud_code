# Engineering

## 1. The field in brief

Engineering is the discipline of making things that do not yet exist do what is needed, reliably enough and at a price someone will pay. An engineer asks what should be built, whether it will work, and how one can know that before people depend on it.

The object may be a bridge, a reactor, a chip, a program or a supply network. What engineers share is a predicament: they must commit to one design, with incomplete knowledge, under limits of money, time, material and law, and then answer for what it does. Specifications, models, margins, tests and standards all manage that predicament.

## 2. How the field is organised

I looked at four orderings.

- **By branch.** Wikipedia's *Engineering* starts from the traditional civil, mechanical, electrical and chemical disciplines, and treats newer specialties as combinations. The *Outline of engineering* also leads with branches, then lists shared concepts alphabetically. I took from it that economics, risk, quality, tolerance and measurement recur whatever the branch.
- **By phase of work.** *Engineering design process* runs from requirements through conceptual, preliminary and detailed design to production. I depart from it because it describes the work, not the knowledge behind it.
- **By system and life cycle.** *Systems engineering* organises around the whole, its interfaces and its life from need to disposal. I take the life-cycle view from it.
- **By philosophical question.** The Stanford Encyclopedia's *Philosophy of Technology* separates technology as knowledge, as design, as artifacts, and as an ethical and political matter. I borrow most from this one.

My own cut is by **the job a piece of engineering knowledge does**:

1. **Framing**: turning needs into requirements and criteria.
2. **Synthesis**: proposing an arrangement that might meet them.
3. **Analysis**: predicting its behaviour with models.
4. **Assurance**: justifying confidence through margins, tests, redundancy and standards.
5. **Realisation and care**: making, operating, maintaining and retiring it.
6. **Responsibility**: deciding who bears risk, who answers, who has a say.

These are not strict stages; work loops among them, and analysis often reopens framing.

The main rival is the branch cut, and it has a good reason behind it: branches follow the physical phenomenon exploited (loads, heat, fields, reactions, computation), and deep competence is specific to it. A second rival cuts by scale: component, device, system, infrastructure. Going up, the dominant difficulty changes from physics to coordination.

## 3. Main questions

1. **What exactly is needed?** Clients describe wishes, symptoms or solutions. Turning these into testable requirements is never fully settled.
2. **How does one get from a function to a form?** Function does not determine structure. Many forms can serve one purpose.
3. **How can one predict the behaviour of something unbuilt?** This is well settled for many materials and simple structures, and open for turbulence, fatigue in complex parts, large software and human operators.
4. **How safe is safe enough, and who decides?** Zero risk is unavailable.
5. **How should incompatible goals be traded?** Lighter, cheaper, stronger and easier to repair rarely peak together.
6. **How can something too complex for one mind be built?** Dividing the work is the practical answer; controlling what happens between the parts stays hard.
7. **How does one learn from failure without waiting for it?** Accidents teach well, but too late.
8. **What does the artifact owe to those who did not order it?** Neighbours, later generations and ecosystems are affected but seldom appear in the brief.

## 4. Main ideas

**1. Design is choice under constraint.** An engineering problem is a set of limits plus several things to value. Constraints also help: they remove most possibilities and so make search feasible. The question becomes "which acceptable answer, and at what cost elsewhere?"

**2. There is usually no single best design.** With several criteria, one can often identify designs worse in every respect, but choosing among the rest needs a judgement of value. The Stanford entry reports a stronger argument, by Franssen: multi-criteria choice resembles voting, so Arrow's impossibility theorem may apply. "Optimal" always invites "by which criteria, weighted by whom?"

**3. Useful models are deliberately false.** Engineers treat beams as lines and gases as ideal because the error is tolerable for the decision. A model is judged by its fitness for a purpose and its range of validity. The danger lies in carrying it past the range where it was checked.

**4. Uncertainty is paid for with margin.** A design can work while the theory behind it is incomplete, provided enough reserve lies between expected demand and expected capacity. Action can thus run ahead of understanding. It also gives ignorance a cost: better knowledge buys lighter structures.

**5. Complexity is handled by decomposition, and trouble gathers at interfaces.** Splitting a system into modules with agreed boundaries lets many people work at once and lets parts be replaced. But some properties, such as safety, stability and total delay, belong to the arrangement. Parts that each meet their specification can still fail together.

**6. Feedback can replace foresight.** If a system measures its output and corrects itself, it need not be modelled perfectly in advance. This holds for a thermostat and, by extension, for a prototype-and-test programme. The price: delayed or excessive correction can cause instability.

**7. Failure is the discipline's strongest evidence.** Success shows only that a design survived the conditions it happened to meet. Failure exposes a wrong assumption. Hence destructive testing, accident investigation, and codes that carry the memory of past collapses. Good design begins by asking how the thing will fail, then tries to make that failure gradual, detectable or contained.

**8. Knowing that it works differs from knowing why.** Engineering uses science but also has knowledge of its own: test data, rules of proportion, process know-how, a sense of what is buildable. Practice has often preceded theory. "Merely applied science" is therefore too simple a picture.

**9. The design is not the thing until it can be made, repeated and maintained.** Every manufactured part varies, so designers specify tolerances, not exact sizes. Most of an artifact's life happens after delivery. Manufacture, repair and disposal are thus part of the design problem.

**10. Artifacts embody decisions about people.** Technical choices distribute benefit and risk, so responsibility cannot be added after the technical work is done.

## 5. Main concepts

- **Function**: what a thing is for, as distinct from what it is made of.
- **Requirement**: a statement of need precise enough to be checked.
- **Constraint**: a limit that a solution may not cross.
- **Trade-off**: a gain in one criterion paid for in another.
- **Specification**: the agreed description against which work is made and judged.
- **Model**: a simplified stand-in used to predict or decide.
- **Load and capacity**: what is demanded of a thing, and what it can bear; the pair extends from beams to servers.
- **Safety factor (margin)**: the deliberate reserve of capacity over expected load.
- **Tolerance**: the permitted variation around a nominal value.
- **Failure mode**: a particular way in which something stops doing its job.
- **Reliability**: the probability of performing as required, for a stated time and conditions.
- **Redundancy**: spare means of performing a function, useful only if the spares do not fail from one cause.
- **Interface**: the agreed boundary where parts meet and exchange force, energy, material or data.
- **Verification and validation**: did we build it as specified, and did we specify the right thing?
- **Standard**: a shared, recorded solution or threshold that makes parts and judgements interchangeable.

**Dependencies.** *Function* and *constraint* are the roots. Requirements express them; specifications refine requirements; verification needs a specification, and validation refers back to the function. A second chain starts from *model* and *load and capacity*: margin, failure mode and reliability follow from it. Redundancy leans on reliability. Tolerance and interface lean on specification; standards stabilise both.

## 6. Tensions and debates

- **Applied science or independent knowledge?** The Stanford entry sets Bunge's view of technology as applied science, oriented to action, against Skolimowski's and Simon's view that it differs in kind, and finds the two compatible.
- **Is technology neutral?** One side holds that tools carry no values and only users do. Most philosophers reject this, since design is directed at particular ends.
- **Plan first or iterate?** Freezing requirements suits things costly to change, such as dams. Short cycles suit things cheap to change, such as software. The dispute is often really about the cost of a late correction.
- **Codes or judgement?** Rules preserve experience and protect the public, but may fossilise or replace thought with compliance.
- **Calculated risk or acceptable risk?** Multiplying probability by harm gives comparability. Critics answer that it hides who bears the harm, whether they consented, and how poorly the probability is known.
- **Efficiency or resilience?** Removing slack improves normal performance and weakens the response to surprise.
- **Fixing or reframing?** A technical solution may work while leaving the social problem intact. Critics call this "solutionism"; defenders reply that partial fixes still relieve harm.

## 7. Lineage

This section is mainly from memory.

- **Craft and monument.** Ancient and medieval builders relied on proportion, precedent and visible failure, with little predictive theory.
- **Mechanics meets construction (17th–18th centuries).** Galileo's study of the strength of beams made structural resistance a subject for calculation. French state schools, notably the École Polytechnique (1794), then made mathematics the engineer's formal training.
- **Steam and industry (18th–19th centuries).** Engines were improved by measurement and trial before thermodynamics explained them; the engine helped to provoke the theory. Interchangeable parts brought tolerances.
- **Professions and codes (19th–early 20th centuries).** Boiler explosions and bridge collapses, such as the Tay Bridge in 1879, strengthened demands for inspection, codes and accountability.
- **Science-based and systems engineering (c. 1940–1970).** Telephony, radar, missiles and spaceflight brought control theory, reliability engineering and systems engineering. The last term is traced to Bell Laboratories in the 1940s. The central difficulty moved from the part to the whole.
- **Computation and software (from the 1960s).** Simulation replaced some physical trials. Software does not wear out, yet fails through design errors.
- **Life cycle and public responsibility (from the 1970s).** Accidents, pollution and climate change widened the problem to disposal and long-term harm.

## 8. Frontiers with other fields

- **Physics and chemistry: foundation.** They supply the laws no design can evade. Traffic runs both ways: engines prompted thermodynamics. Shared ideas: *conservation, energy, scaling, model*.
- **Mathematics: foundation and use.** Shared: *optimisation, stability, approximation*.
- **Computing: overlap.** Software is engineered, and nearly all engineering runs on software. Whether software deserves the title is disputed. Shared: *abstraction, modularity, interface, verification*.
- **Economics and management: overlap.** Both study choice under scarcity; engineering adds physical feasibility. Shared: *trade-off, cost, marginal gain, risk*.
- **Biology and medicine: use, analogy and overlap.** Feedback and redundancy describe organisms as well as machines, but evolution has no brief and no drawing. In bioengineering the analogy becomes practice. Shared: *function, regulation, robustness*.
- **Psychology: use.** Attention, error and habit limit what operators can do. "Human error" is often a design finding. Shared: *affordance, workload, error*.
- **Design, architecture and art: overlap.** All synthesise possibilities instead of deducing them; they differ in the weight given to meaning and experience. Shared: *form and function, prototype, iteration*.
- **Law, ethics and politics: overlap, often disputed.** Codes become law; who may impose a risk is contested. Shared: *responsibility, standard, acceptable risk, precaution*.
- **Philosophy: analogy and overlap.** Shared: *function, means and ends, the dual nature of artifacts* (physical thing and bearer of purpose).
- **Ecology and Earth science: use, increasingly overlap.** They define the limits within which infrastructure operates. Shared: *system boundary, cycle, resilience*.

## 9. If you keep only seven things

1. **Design as choice under constraint.** It defines the activity; everything else serves or judges that choice.
2. **Trade-off without a single optimum.** It shows where calculation ends and values enter.
3. **Models fit for purpose, within a range.** Prediction before building is what separates engineering from trial alone.
4. **Margin against uncertainty.** It explains how one can act responsibly without full knowledge.
5. **Failure as evidence.** It is how the discipline corrects itself
6. **Decomposition, interfaces and emergent behaviour.** They explain how large systems are possible and why they surprise us.
7. **Responsibility for risk imposed on others.** It makes engineering a public matter as well as a technical one. It ranks last because it presupposes the others.

Feedback is the nearest omission: powerful, but too widely shared to identify engineering.

## 10. Left out, and confidence

I left out branch-specific theory, engineering education and manufacturing techniques. The lineage leans towards Europe and the United States, and underplays military demand.

I am less sure that feedback should stay outside the seven, that "responsibility" is as central to practice as to writing about practice, and that software fits the account as well as physical engineering does. The six-job division is my own synthesis, not a standard scheme. Unattributed claims are general knowledge stated from memory.

## 11. Sources opened

All were read on 2026-12-25 through a tool that returns an extract of the page, not the full text; for the first three, only the first part of the page was covered.

- [Philosophy of Technology, Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/technology/): the source for every named philosophical position above.
- [Engineering, Wikipedia](https://en.wikipedia.org/wiki/Engineering)
- [Systems engineering, Wikipedia](https://en.wikipedia.org/wiki/Systems_engineering)
- [Outline of engineering, Wikipedia](https://en.wikipedia.org/wiki/Outline_of_engineering)
- [Engineering design process, Wikipedia](https://en.wikipedia.org/wiki/Engineering_design_process)

Not reachable, so not used: the Systems Engineering Body of Knowledge, ABET's accreditation criteria, and Britannica's *Engineering*.

## 12. Index table

| name | kind | importance | leans on | neighbouring fields |
|---|---|---|---|---|
| What exactly is needed? | question | 1 | function, requirement | design, psychology |
| From function to form | question | 1 | function, constraint | design, architecture, biology |
| Predicting the unbuilt | question | 1 | model, load and capacity | physics, mathematics, computing |
| How safe is safe enough? | question | 1 | reliability, safety factor | law, ethics, politics |
| Trading incompatible goals | question | 1 | trade-off, constraint | economics, philosophy |
| Building beyond one mind | question | 1 | interface, specification | computing, management |
| Learning from failure in advance | question | 2 | failure mode, model | psychology, law |
| Duties to those who did not order it | question | 2 | responsibility for risk, system boundary | ethics, politics, ecology |
| Design is choice under constraint | idea | 1 | constraint, function | economics, design |
| No single best design | idea | 1 | trade-off, design as choice | economics, mathematics, politics |
| Useful models are deliberately false | idea | 1 | model | physics, mathematics, philosophy |
| Uncertainty is paid for with margin | idea | 1 | safety factor, load and capacity | mathematics (probability), economics |
| Decomposition, with trouble at interfaces | idea | 1 | interface, specification | computing, management, biology |
| Feedback can replace foresight | idea | 1 | model, measurement | biology, mathematics, economics |
| Failure is the strongest evidence | idea | 1 | failure mode | philosophy, law |
| Knowing that differs from knowing why | idea | 2 | model, tests | philosophy, physics |
| Made, repeated, maintained | idea | 2 | tolerance, reliability | economics, ecology |
| Artifacts embody decisions about people | idea | 1 | function, trade-off | ethics, politics, psychology |
| Function | concept | 1 | none (root) | biology, philosophy, design |
| Requirement | concept | 1 | function, constraint | law, management |
| Constraint | concept | 1 | none (root) | physics, economics, mathematics |
| Trade-off | concept | 1 | constraint, criteria | economics, biology |
| Specification | concept | 2 | requirement | computing, law |
| Model | concept | 1 | none (root) | physics, mathematics, philosophy |
| Load and capacity | concept | 1 | model | physics, ecology |
| Safety factor (margin) | concept | 1 | load and capacity | mathematics (probability), law |
| Tolerance | concept | 2 | specification | mathematics (statistics) |
| Failure mode | concept | 1 | function, load and capacity | medicine, psychology |
| Reliability | concept | 1 | failure mode, probability | mathematics (statistics), medicine |
| Redundancy | concept | 2 | reliability, function | biology, computing |
| Interface | concept | 1 | specification | computing, design |
| Verification and validation | concept | 2 | specification, function | computing, philosophy |
| Standard | concept | 2 | specification, tolerance | law, economics |
| Applied science or independent knowledge? | debate | 2 | knowing that differs from knowing why | philosophy, physics |
| Is technology neutral? | debate | 1 | artifacts embody decisions | philosophy, politics |
| Plan first or iterate? | debate | 2 | requirement, feedback | computing, management |
| Codes or judgement? | debate | 2 | standard | law, medicine |
| Calculated or acceptable risk? | debate | 1 | reliability, how safe is safe enough | ethics, law, economics |
| Efficiency or resilience? | debate | 2 | safety factor, redundancy | ecology, economics |
| Fixing or reframing? | debate | 2 | what exactly is needed | politics, sociology |
