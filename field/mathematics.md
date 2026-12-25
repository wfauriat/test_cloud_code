# Mathematics

## 1. The field in brief

Mathematics studies what follows necessarily from precisely stated assumptions. It began with number and shape, and now covers any structure that can be defined exactly, including proofs themselves. Its distinctive standard of evidence is proof. A pattern verified in a trillion cases is still a conjecture, while a proved theorem is not revised by later data.

The field is trying to do three things at once. It solves specific problems. It builds concepts and theories that make many problems look like one. And it supplies models and methods to the sciences. Hard problems force new concepts, and concepts invented for internal reasons turn out to describe something else.

## 2. How the field is organised

I looked at four outside orderings.

- The **Mathematics Subject Classification** (MSC2020) divides the literature into 63 top-level areas. It shows the field's breadth, but it is a filing system: it names no central ideas.
- The **Princeton Companion to Mathematics** has separate parts for concepts, branches, and theorems and problems. I took from it the view that these are different kinds of thing.
- **Wikipedia's overview** gives the historical account: arithmetic and geometry, joined by algebra and calculus, then rapid multiplication.
- The **Stanford Encyclopedia** entry on the philosophy of mathematics is ordered by positions and disputes, and informed section 6.

I depart from all four by organising around the *kind of question asked*, and by treating transfer between areas as a central idea.

| Division | Characteristic question |
|---|---|
| **Algebra and number theory** | What do operations and their laws force to be true, above all for the integers? |
| **Geometry and topology** | What is a space, and which of its features survive deformation? |
| **Analysis and dynamics** | How do we control infinite processes, limits and change? |
| **Discrete mathematics** | What can be counted, arranged or guaranteed in finite structures? |
| **Logic and foundations** | What can be defined, proved or computed at all? |
| **Applied and computational mathematics** | How do we turn a situation into a model, and a model into a reliable answer? |

Many of the strongest results lie between these regions, as in algebraic topology.

**Rival cuts.** One rival divides by *structure*. In the Bourbaki programme, the basic kinds are algebraic, order and topological structures. Another divides by *temperament*: theory builders, who seek the right general framework, and problem solvers, who seek flexible techniques. The familiar pure/applied cut describes motive better than content.

## 3. Main questions

1. **What governs the whole numbers?** Primes are defined by a simple rule yet appear irregular. The Riemann hypothesis, still open, would give essentially the best expected control of that irregularity. Its companion is when polynomial equations have whole-number solutions. Fermat's Last Theorem was one case, now settled; no single algorithm decides them all.
2. **When are two objects really the same?** Classification asks for a complete list of objects of a given kind, up to a stated equivalence. Closed surfaces and finite simple groups have been classified.
3. **What do local rules imply globally?** Given curvature at each point, what overall shapes are possible? Given solutions near each point, or modulo each prime, do they join into one solution?
4. **Do the equations of change have well-behaved solutions?** For the three-dimensional Navier–Stokes equations of fluid flow, whether smooth solutions always persist is open.
5. **How much order is unavoidable, and how much disorder is possible?** Combinatorics asks how large a structure can be before some pattern must occur.
6. **What are the limits of proof and computation?** Some statements are independent of the standard axioms and some problems have no algorithm: both settled. Whether every problem whose solutions are easy to check is also easy to solve (P versus NP) is open.
7. **Why do distant areas mirror each other?** The Langlands programme predicts systematic correspondences between number theory and the analysis of symmetry. Parts are proved; the general picture is conjectural.

## 4. Main ideas

**1. Proof from explicit assumptions.** A claim is established by deriving it from stated premises. Truth is relative to axioms, so incompatible systems, such as Euclidean and hyperbolic geometry, can both be legitimate. It also makes knowledge cumulative.

**2. Abstraction to structure.** What matters is how things relate, not what they are made of. Rotations of a cube and rearrangements of a set both form groups, so one theorem covers both. Removing detail often shows why something is true.

**3. Sameness is chosen, and invariants detect it.** Every branch picks the transformations it will ignore: rigid motions, continuous deformations, relabellings. An invariant is a quantity those transformations cannot change. If two objects have different invariants, neither can be turned into the other. This makes impossibility provable by a finite argument.

**4. Symmetry organises objects.** The transformations that preserve an object form an algebraic object in their own right. Galois read the solvability of an equation from the symmetries of its roots, and Klein proposed defining a geometry by its symmetry group. Symmetry becomes a source of information.

**5. The infinite can be handled exactly.** Limits replace vague talk of the infinitely small with statements about finite approximation. Cantor's set theory went further, showing that infinite collections can be compared and that some are strictly larger than others.

**6. Linearise.** Most nonlinear problems are intractable, and linear ones are largely understood. So replace a curve by its tangent, a group by matrices, a function by a sum of waves; solve; then control the error. Calculus, Fourier analysis, representation theory and much numerical computation share this strategy.

**7. Translate between worlds.** Coordinates turn geometry into algebra; algebraic topology attaches groups to spaces. A hard problem in one language may be routine in another.

**8. Local-to-global obstruction.** Local information often fails to assemble into a global whole, and the failure can itself be measured. Cohomology is the principal device for doing so.

**9. Formal reasoning has intrinsic limits.** Gödel showed that any consistent, effectively axiomatised system containing enough arithmetic leaves some arithmetical statement undecided. Turing showed that no algorithm decides whether arbitrary programs halt. Mathematics can thus prove theorems about its own reach.

**10. Large structures split into order and randomness.** Many large objects can be decomposed into a structured part and a part that behaves as if random. This underlies modern results on patterns in the primes. A related method proves existence without examples: if a random choice can succeed, a success exists.

## 5. Main concepts

The first five are the base on which the rest depend.

- **Set**: a collection treated as one object; the usual raw material for definitions.
- **Function (map)**: a rule assigning one output to each input; depends on set.
- **Axiom and definition**: the stipulations that fix what is being discussed.
- **Proof**: a chain of justified steps from assumptions to conclusion.
- **Equivalence and isomorphism**: a precise sense in which different things count as the same; depends on function.
- **Group**: a set with a reversible, associative operation; the algebra of symmetry.
- **Vector space and linear map**: objects that can be added and scaled, and maps respecting this.
- **Limit**: the value a process approaches to any demanded accuracy; underlies continuity, derivative and integral.
- **Topological space**: the minimum structure needed to speak of continuity; depends on set.
- **Manifold**: a space that looks flat near each point; depends on topological space and, for calculus, on limit.
- **Measure**: a consistent assignment of size to sets; the basis of modern integration and probability.
- **Differential equation**: a condition linking an unknown function to its rates of change; depends on limit.
- **Graph**: points joined by links; the simplest model of pure relation.
- **Algorithm (computability)**: a finite procedure, made precise by Turing machines and equivalent models.
- **Category**: objects together with composable maps; makes structure-preserving translation explicit.

## 6. Tensions and debates

- **Discovered or invented?** Platonists hold that mathematical objects exist independently of us. Structuralists shift attention to positions in structures; nominalists try to do without abstract objects. Practice barely depends on the answer, but views on undecided axioms do.
- **Which foundation?** Zermelo–Fraenkel set theory with choice is the default. Category theory and type theories are rivals. A related dispute is whether the continuum hypothesis has a definite truth value.
- **Must existence proofs construct?** Classically, refuting non-existence proves existence. Constructivists require a witness. The issue matters again because constructive proofs carry computational content.
- **What counts as a proof?** The four-colour theorem relied on computer checking no person could repeat by hand. One common view treats informal proofs as valid if they could be formalised. Proof assistants now make that literal for some major results. Whether certainty without understanding is enough remains disputed.
- **Theory or problems, purity or use?** These are disagreements about value: whether depth, generality, beauty or utility should direct attention.

## 7. Lineage

*Mainly from memory.*

1. **Greek deduction (Euclid, c. 300 BCE).** Isolated techniques become a deductive system, which sets the ideal of proof.
2. **Symbol and coordinate (algebra from the Islamic world onward; Descartes and Fermat, 1630s).** Curves become equations, which prepares the ground for calculus.
3. **Calculus (Newton and Leibniz, late 1600s).** Change becomes calculable and mathematical physics takes off. Weak foundations leave a debt that Cauchy and Weierstrass later pay with a rigorous theory of limits.
4. **The structural turn (1800s to early 1900s).** Galois, non-Euclidean geometry, Riemann and later Noether shift attention from particular numbers and figures to possible structures.
5. **Infinity and crisis (Cantor, 1870s onward; Russell; Hilbert).** Rigour in analysis leads to set theory, set theory to paradox, and paradox to formal axiomatics.
6. **Limits (Gödel 1931; Turing 1936).** Hilbert's hope for a complete, provably secure system fails in its original form. The analysis of "mechanical procedure" helps to found computer science.
7. **Unification and computation (1940s onward).** Bourbaki, category theory and Grothendieck recast fields in structural terms; Langlands proposes a grand correspondence; Wiles proves Fermat's theorem by connecting elliptic curves to modular forms. Computers bring simulation and formal checking into practice.

## 8. Frontiers with other fields

- **Probability and statistics: overlap and foundation.** Measure theory gives probability its standard axioms, and probability gives back tools to number theory, combinatorics and analysis. Statistics adds a question deduction cannot answer: what to believe from finite data. *Shared: measure, randomness, concentration, limit theorems.*
- **Computer science: foundation and overlap.** Theoretical computer science descends directly from logic, and proofs correspond to programs in a precise sense. *Shared: algorithm, undecidability, graph, formal proof, P versus NP.*
- **Physics: use in both directions.** Physics borrows geometry, group theory and operator theory. It returns problems and conjectures, sometimes ahead of proof. *Shared: symmetry and conservation, manifold and curvature, differential equations, variational principles.*
- **Philosophy: foundation and dispute.** The nature of mathematical objects and knowledge is disputed. *Shared: truth versus provability, axiom, infinity, existence.*
- **Economics and decision sciences: use and overlap.** Game theory and optimisation grew together with their applications. What is disputed is the realism of assumptions. *Shared: equilibrium, fixed point, convexity, optimisation.*
- **Engineering and control: use.** Stability, signals and feedback rest on analysis and linear algebra. *Shared: Fourier decomposition, stability, approximation.*
- **Biology and complex systems: use, sometimes only analogy.** Models of populations, epidemics and networks can be exact mathematics about doubtful assumptions. *Shared: dynamical system, bifurcation, network.*
- **Machine learning: use, with growing overlap.** It draws on linear algebra, optimisation and probability. Its success exceeds present theory, and it is becoming a tool for finding proofs. *Shared: high-dimensional geometry, optimisation, approximation.*

## 9. If you keep only seven things

1. **Proof from explicit assumptions.** It defines the field's standard of knowledge.
2. **Abstraction to structure.** It explains why mathematics is general and why it travels between subjects.
3. **Sameness and invariants.** Choosing an equivalence and finding what it preserves is the most widespread working method, and yields impossibility proofs.
4. **The infinite made exact, through limits and sets.** It supports calculus, analysis and the standard foundation.
5. **Translation between worlds, with linearisation as its workhorse.** This is how hard problems actually become solvable, and what holds the divisions together.
6. **The intrinsic limits of proof and computation.** The field's most striking knowledge about itself, and its bridge to computer science and philosophy.
7. **Symmetry, expressed by groups.** The best single example of structure at work, linking algebra, geometry and physics.

## 10. Left out, and confidence

**Left out:** probability and statistics except as a frontier; most named subfields; numerical analysis and optimisation in any depth; linguistics and the arts as frontiers; and mathematics education. The lineage underweights Indian, Chinese and Islamic contributions.

**Least sure of:** the six-way division, which is a judgement. Idea 10 (order and randomness) is the most recent and specialised of the ten, and others would replace it with optimisation, duality or approximation. Item 5 above merges two ideas and could fairly be split. The rival cuts in section 2, and all mathematical content not tied to a source below, are from memory, and the status of open problems was not rechecked.

## 11. Sources opened

All were read through a tool that returns a summary of the page, not the full text.

- [Mathematics Subject Classification, Wikipedia](https://en.wikipedia.org/wiki/Mathematics_Subject_Classification): the list of MSC2020 areas. Official site not opened.
- [The Princeton Companion to Mathematics, Wikipedia](https://en.wikipedia.org/wiki/The_Princeton_Companion_to_Mathematics): the book's structure. Book not opened; publisher's page unreachable.
- [Mathematics, Wikipedia](https://en.wikipedia.org/wiki/Mathematics): first part of the article only.
- [Philosophy of Mathematics, Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/philosophy-mathematics/): most of the entry; the end was cut off.

## 12. Index table

| name | kind | importance | leans on | neighbouring fields |
|---|---|---|---|---|
| What governs the whole numbers | question | 1 | proof, limit, group | computer science, physics |
| When are two objects the same | question | 1 | equivalence, invariants | philosophy |
| What local rules imply globally | question | 2 | manifold, local-to-global obstruction | physics |
| Well-behaved solutions to equations of change | question | 1 | differential equation, limit | physics, engineering |
| Unavoidable order versus possible disorder | question | 2 | graph, order and randomness | computer science, probability |
| Limits of proof and computation | question | 1 | proof, algorithm, axiom | computer science, philosophy |
| Why distant areas mirror each other | question | 2 | translation, symmetry | physics |
| Proof from explicit assumptions | idea | 1 | axiom and definition, proof | philosophy, computer science |
| Abstraction to structure | idea | 1 | set, function, axiom and definition | philosophy, computer science |
| Sameness and invariants | idea | 1 | equivalence and isomorphism, function | physics |
| Symmetry organises objects | idea | 1 | group, sameness and invariants | physics, chemistry |
| The infinite handled exactly | idea | 1 | set, limit | philosophy |
| Linearise | idea | 1 | vector space and linear map, limit | engineering, physics, machine learning |
| Translate between worlds | idea | 1 | function, abstraction to structure, category | physics, computer science |
| Local-to-global obstruction | idea | 2 | topological space, group, invariants | physics |
| Formal reasoning has intrinsic limits | idea | 1 | proof, algorithm, axiom | computer science, philosophy |
| Order and randomness | idea | 2 | graph, measure | probability, computer science |
| Set | concept | 1 | none (base) | philosophy, computer science |
| Function (map) | concept | 1 | set | computer science |
| Axiom and definition | concept | 1 | none (base) | philosophy |
| Proof | concept | 1 | axiom and definition | philosophy, computer science |
| Equivalence and isomorphism | concept | 1 | function | philosophy |
| Group | concept | 1 | set, function | physics, chemistry |
| Vector space and linear map | concept | 1 | set, function, group | physics, statistics, machine learning |
| Limit | concept | 1 | set, function | physics, probability |
| Topological space | concept | 2 | set | physics |
| Manifold | concept | 2 | topological space, limit | physics |
| Measure | concept | 2 | set, limit | probability, statistics |
| Differential equation | concept | 1 | function, limit | physics, engineering, biology |
| Graph | concept | 2 | set | computer science, social sciences |
| Algorithm (computability) | concept | 1 | function, proof | computer science |
| Category | concept | 2 | function, equivalence and isomorphism | computer science, philosophy |
| Discovered or invented | debate | 2 | abstraction to structure, axiom | philosophy |
| Which foundation | debate | 2 | set, category, equivalence | philosophy, computer science |
| Must existence proofs construct | debate | 2 | proof, algorithm | computer science, philosophy |
| What counts as a proof | debate | 1 | proof, algorithm | computer science, philosophy |
| Theory or problems, purity or use | debate | 3 | abstraction to structure | physics, engineering, sociology of science |
