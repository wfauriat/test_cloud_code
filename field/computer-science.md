# Computer science, including artificial intelligence

## 1. The field in brief

Computer science studies what can be done by following rules mechanically, and how to build things that do it. Its object is the *process*: a sequence of steps, described in a finite text, carried out by something that need not understand it.

It has two aims that do not reduce to each other. One is to know the limits and laws of computation, which hold whatever the machine. The other is to construct useful systems, often with millions of interacting parts. Artificial intelligence adds a third: to obtain behaviour that nobody knows how to specify step by step, such as recognising a face or holding a conversation, through search, inference or learning from data.

## 2. How the field is organised

I use five divisions. The principle is the question each one asks about a computation.

1. **Limits and costs: what can be computed, and how cheaply?** Computability, complexity, algorithms, cryptography's foundations.
2. **Description and meaning: how do we say what we want, and know we got it?** Programming languages, semantics, logic, verification, software engineering.
3. **Realisation: how do many unreliable, slow or distant parts act as one good machine?** Architecture, operating systems, networks, databases, distributed systems.
4. **Learning and intelligence: how can behaviour be found rather than written?** Search, knowledge representation, probabilistic inference, machine learning, agents.
5. **Computation among people: what happens when there are users, adversaries and institutions?** Security, human-computer interaction, privacy, fairness.

The outside orderings mostly cut differently. Wikipedia's overview uses three branches: theoretical computer science, computer systems and applied computer science. I separate meaning from cost, because they rest on different mathematics (logic against combinatorics and probability), and lift AI out of "applications", because learning has become a second way of making programs.

The Stanford Encyclopedia's entry on the philosophy of computer science follows the life of an artefact: intention, specification, algorithm, program, implementation, verification, correctness. This is the best **rival cut**. It divides by *level of description*, and shows one relation repeating at every level, between what is asked for and what is delivered. I took from it the weight given to specification, but it says little about cost.

A second rival cuts by *method*: Wikipedia reports Denning's group as distinguishing theory, abstraction (modelling) and design. For AI, the companion Stanford entry divides approaches into logicist and non-logicist (probabilistic and neural), and goals into thinking or acting, humanly or rationally.

## 3. Main questions

**Q1. What can be computed at all?** Settled in outline in 1936: some well-posed problems have no algorithm. Whether nature allows anything beyond the standard model is still asked, and mostly doubted.

**Q2. Is finding a solution harder than checking one? (P versus NP.)** Open. For thousands of practical problems an answer is easy to check, but no method is known that always finds one quickly. Most researchers expect that none exists.

**Q3. How do we know a system does what we meant?** Partly settled. Proof can connect a program to a specification, but not a specification to an intention, and testing covers only the cases tried.

**Q4. How can complexity be kept within human grasp?** Permanently open. Large systems outgrow any one mind.

**Q5. How can separate, failing parts behave as one reliable whole?** Partly settled by impossibility results and by protocols that work around them.

**Q6. Why, and when, does learning from examples generalise?** Partly settled. Classical theory explains simple models; the success of very large neural networks still lacks a full explanation.

**Q7. What is intelligence, and can it be built?** Open, and disputed even as to what would count as success.

**Q8. How do we get powerful optimisers to pursue what we actually want?** Open and increasingly urgent. This is Q3 in a setting where no complete specification can be written.

## 4. Main ideas

**I1. Universality.** One fixed machine can imitate any other, given a description of it as input. The task moves from the machine into the text. Its stronger companion, the Church–Turing thesis, says that all reasonable notions of mechanical procedure coincide. It is well supported but not a theorem, since "reasonable" is informal.

**I2. Programs are data.** A program is a string, so programs can read, transform, produce and run other programs. Compilers and viruses follow. So does the undecidability proof: a program asked about itself can contradict any claimed universal predictor.

**I3. There are absolute limits.** No algorithm decides, for every program, whether it halts; more generally (Rice's theorem), no algorithm decides any non-trivial question about what programs compute. Engineers therefore choose between methods that are incomplete, approximate or restricted.

**I4. Difficulty is a property of problems and can be compared.** Cost is measured by how it grows with input size, which separates the problem from the machine. *Reduction*, translating one problem into another, then ranks problems. NP-completeness shows that thousands of unrelated-looking problems are one problem in disguise. The practical question becomes which compromise to accept.

**I5. Hardness is a resource.** If some problems are hard, secrets can hide behind them. Public-key cryptography lets strangers communicate privately; zero-knowledge proofs convince someone of a fact without revealing why it is true. Secrecy becomes relative to the observer's computing power.

**I6. Abstraction by layers.** Each layer offers an interface and hides how it is delivered, so transistor, processor, language and application can change separately. This is the field's main answer to complexity. The hidden detail is not destroyed, however: performance, failures and security holes leak upward.

**I7. Behaviour can be proved, because programs have meaning.** A program is a mathematical object, with a semantics and with types that rule out classes of error. The Curry–Howard correspondence goes further: propositions match types, and proofs match programs.

**I8. There is no free "now" in a distributed system.** Without a shared clock, events are ordered only by possible causation. With failures and unbounded delays, agreement cannot be guaranteed (the FLP result), and when the network splits one must choose between consistency and availability (CAP). Shared truth becomes something one pays for.

**I9. Learning is search guided by data.** Instead of writing the rule, choose a family of possible rules, a measure of error and a procedure to reduce it. Success on new cases requires a bias: without assumptions no learner beats another on average over all problems. Work moves from writing instructions to choosing objectives and data.

**I10. General methods plus scale often beat built-in knowledge.** Sutton's "bitter lesson" is an empirical claim about AI's history: search and learning that exploit growing computation have repeatedly overtaken hand-made expertise. It unsettles the idea that intelligence must be understood before it is built.

## 5. Main concepts

1. **Algorithm**: a finite, precise procedure for solving a class of problems.
2. **Model of computation**: an idealised machine (Turing machine, lambda calculus, circuit) that fixes what counts as a step.
3. **State**: what a system remembers now that affects what it does next.
4. **Data structure**: an arrangement of information that makes certain operations cheap.
5. **Specification**: a statement of required behaviour, against which correctness is judged.
6. **Interface**: the promises one component makes to others, without the means.
7. **Invariant**: a property that remains true through every step.
8. **Recursion**: defining a thing by smaller instances of itself.
9. **Reduction**: solving or bounding one problem by translating it into another.
10. **Complexity class**: a set of problems solvable within a given resource budget.
11. **Randomised algorithm**: a procedure that uses chance to gain speed or simplicity, for a small controlled error.
12. **Concurrency**: overlapping activities whose interleaving is not fixed in advance.
13. **Threat model**: the stated powers of an adversary; without it "secure" has no meaning.
14. **Generalisation**: performing well on cases not seen in training.
15. **Learned representation**: an encoding of inputs, found by training, in which the task becomes easier.

**Dependencies.** *Model of computation* and *state* come first; *algorithm* needs them to be exact. *Complexity class* and *reduction* need algorithm. *Interface*, *invariant* and correctness itself need *specification*. *Generalisation* is the learning counterpart of correctness: performance against a distribution instead of a specification.

## 6. Tensions and debates

**D1. Mathematics, engineering or science?** The Stanford entry sets out all three positions. Dijkstra and Hoare treated programs as mathematical objects; the engineering view stresses managing complexity and reliability; Newell and Simon called each new machine an experiment. Large learned models, built first and studied afterwards, strengthen the third.

**D2. Proof or testing?** Testing shows bugs but never their absence, as Dijkstra said. De Millo and colleagues argued that program proofs lack the social scrutiny that makes mathematical proofs convincing. Machine-checked proof weakens the reply, but not the problem of wrong specifications.

**D3. Symbols or learned weights?** One tradition builds intelligence from explicit representations and logic, the other from adjusted numerical parameters. The second currently dominates practice. Whether it needs the first for reliable reasoning is contested.

**D4. Behaviour or understanding?** Turing proposed judging by performance; Searle's Chinese Room argues that manipulating symbols is not understanding. Language models have made the argument practical, not settled it.

**D5. Worst case or typical case?** Theory's guarantees cover every input, yet problems that are intractable in theory (satisfiability is the best example) are often solved at industrial scale.

**D6. Which values are built in?** Accuracy, privacy, fairness, openness and control conflict. Some reasonable definitions of fairness cannot generally hold together, so mathematics cannot choose.

## 7. Lineage

The following is from memory.

- **Logic to machine.** Hilbert asked for a mechanical test of logical validity. Church and Turing (1936) proved there is none, and to do so had to define "mechanical".
- **Machine to software.** Shannon tied switching circuits to Boolean algebra (1937). Stored-program computers (late 1940s) made universality physical.
- **Software to discipline.** The "software crisis" of the late 1960s led to structured programming, information hiding and program logics.
- **Limits to structure.** Computability asked *whether*; from the 1960s complexity asked *at what cost*. Cook, Levin and Karp (1971–72) gave NP-completeness; public-key cryptography followed within a few years.
- **One machine to many.** Networks and the relational database model (1970) separated what is asked from where and how it is stored. Lamport (1978) put causal order in place of global time.
- **Rules to learning.** AI, named in the mid-1950s, passed through logic, heuristic search and expert systems, whose hand-entered knowledge proved brittle. Probabilistic methods rose in the 1980s and 1990s; deep networks broke through around 2012; the transformer (2017) and large-scale pretraining led to general-purpose language models.

## 8. Frontiers with other fields

- **Mathematics and logic: foundation and overlap.** Computer science inherited formal proof and gave back computability, complexity and proof assistants. *Undecidability* and *proofs as programs* belong to both.
- **Statistics and optimisation: overlap.** Machine learning shares *generalisation*, *bias and variance* and *inference under uncertainty*. They dispute emphasis: explaining the data or predicting well.
- **Physics: foundation, overlap and analogy.** Erasing information has a minimum energy cost (Landauer's principle), so computation is physical. *Quantum computation* changes what is believed efficient, though not what is computable. Statistical mechanics lends *phase transitions* and energy-based models.
- **Electrical engineering and information theory: foundation.** *Channel capacity*, *coding* and *compression* are shared. Shannon measures information by probability; algorithmic (Kolmogorov) information measures it by the shortest program.
- **Cognitive science and neuroscience: analogy, disputed.** *Neural networks* and *reinforcement learning* were partly borrowed, and return as models of brain and behaviour. Whether the mind literally computes is contested.
- **Linguistics: overlap.** *Formal grammars* serve both compilers and theories of syntax. Language models reopen the question of innate structure.
- **Economics: overlap.** *Mechanism design* and *equilibrium* matter when participants are self-interested.
- **Biology: use and analogy.** Sequence analysis and protein structure prediction are use; *evolutionary algorithms* and the genome as program are analogy.
- **Philosophy, law and social science: overlap and dispute.** *Meaning*, *agency*, *responsibility* and *privacy* are shared.

## 9. If you keep only seven things

1. **Universality (I1).** Without it there is no general computer, no software and no single field.
2. **Abstraction by layers (I6).** It is how anything large gets built, and the habit of thought most widely exported.
3. **Absolute limits (I3).** Undecidability shows that precise questions can lack any mechanical answer.
4. **Difficulty as a property of problems, with P versus NP (I4, Q2).** It adds cost to possibility and holds the field's deepest open question.
5. **Learning as guided search (I9).** It is the second way to obtain a program, and the source of today's largest changes.
6. **The gap between specification and intention (Q3, Q8).** It links verification, security and AI alignment.
7. **No free "now" (I8).** Agreement among separate parts has a price.

## 10. Left out, and confidence

I omitted graphics, robotics, computational science, information retrieval, education and industry. Databases and architecture get only a mention.

I am most confident of the theoretical core. I am least sure of three things: the rank of learning, which may be inflated by the present moment; the bitter lesson, which is an interpretation of history; and treating alignment as a form of the specification problem, which some researchers would find too narrow.

Technical results, names and dates outside the passages credited to a source are from memory and were not checked.

## 11. Sources opened

All were read through a tool that returns summaries of the pages, not in full original text.

- Stanford Encyclopedia of Philosophy, "The Philosophy of Computer Science": https://plato.stanford.edu/entries/computer-science/.
- Stanford Encyclopedia of Philosophy, "Artificial Intelligence": https://plato.stanford.edu/entries/artificial-intelligence/ (first half).
- Wikipedia, "Computer science": https://en.wikipedia.org/wiki/Computer_science (most of it).
- Wikipedia, "ACM Computing Classification System": https://en.wikipedia.org/wiki/ACM_Computing_Classification_System (scope check only).
- Wikipedia, "Artificial Intelligence: A Modern Approach": https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach.

Not reachable: the ACM classification itself, the CS2023 curriculum, the arXiv taxonomy and the textbook's own contents page.

## 12. Index table

| name | kind | importance | leans on | neighbouring fields |
|---|---|---|---|---|
| Q1 What can be computed | question | 1 | model of computation, algorithm | logic, physics |
| Q2 P versus NP | question | 1 | complexity class, reduction | mathematics |
| Q3 Does a system do what we meant | question | 1 | specification, invariant | logic, philosophy, engineering |
| Q4 Keeping complexity within grasp | question | 1 | interface, abstraction by layers | engineering, cognitive science |
| Q5 Reliable wholes from failing parts | question | 2 | concurrency, state | engineering |
| Q6 Why learning generalises | question | 1 | generalisation, learning as search | statistics, physics |
| Q7 What is intelligence, can it be built | question | 1 | universality, learning as search | cognitive science, philosophy |
| Q8 Aligning powerful optimisers | question | 1 | specification, learning as search | philosophy, economics, law |
| I1 Universality (and Church–Turing thesis) | idea | 1 | model of computation | logic, physics, philosophy |
| I2 Programs are data | idea | 1 | universality | logic, biology (analogy) |
| I3 Absolute limits (undecidability) | idea | 1 | programs are data, model of computation | logic, mathematics |
| I4 Difficulty is a property of problems | idea | 1 | reduction, complexity class | mathematics, economics |
| I5 Hardness is a resource | idea | 2 | difficulty of problems, threat model | mathematics, information theory |
| I6 Abstraction by layers | idea | 1 | interface | engineering, philosophy |
| I7 Programs have provable meaning | idea | 2 | specification, invariant, recursion | logic, mathematics |
| I8 No free "now" | idea | 2 | concurrency, state | physics (analogy), economics |
| I9 Learning is search guided by data | idea | 1 | generalisation, algorithm | statistics, optimisation, neuroscience |
| I10 General methods plus scale | idea | 2 | learning as search, learned representation | cognitive science |
| Algorithm | concept | 1 | model of computation | mathematics |
| Model of computation | concept | 1 | state | logic, physics |
| State | concept | 1 | none | physics, control theory |
| Data structure | concept | 2 | algorithm, state | mathematics |
| Specification | concept | 1 | none | logic, engineering, law |
| Interface | concept | 1 | specification | engineering |
| Invariant | concept | 2 | state, specification | mathematics, physics |
| Recursion | concept | 2 | none | logic, linguistics |
| Reduction | concept | 1 | algorithm | mathematics |
| Complexity class | concept | 2 | model of computation, algorithm | mathematics |
| Randomised algorithm | concept | 2 | algorithm | probability |
| Concurrency | concept | 2 | state | engineering |
| Threat model | concept | 2 | specification | economics, law |
| Generalisation | concept | 1 | none | statistics, philosophy |
| Learned representation | concept | 2 | learning as search | neuroscience, cognitive science |
| D1 Mathematics, engineering or science | debate | 2 | specification, algorithm | philosophy |
| D2 Proof or testing | debate | 2 | specification, provable meaning | logic, engineering |
| D3 Symbols or learned weights | debate | 1 | learning as search, learned representation | cognitive science, linguistics |
| D4 Behaviour or understanding | debate | 2 | universality, what is intelligence | philosophy |
| D5 Worst case or typical case | debate | 2 | difficulty of problems, complexity class | physics, statistics |
| D6 Which values are built in | debate | 2 | specification, threat model | law, ethics, social science |
