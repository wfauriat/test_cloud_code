# Decision theory: a high-level view

## 1. The field in brief

Decision theory studies what it means to choose well, given what one wants, what one believes and what one can do. Its raw material is a set of options, a set of ways the world might turn out, and an agent who cares about the results. It asks which patterns of choice hang together, derives rules for choosing from conditions on those patterns, and describes how real agents depart from them.

I take it broadly. The base case is one agent facing a passive world. The field then adds time, which lets the agent change; other agents, who anticipate and respond; and groups, which must choose without being a single mind.

The method: state conditions that seem hard to refuse, then prove what they imply. Sometimes they single out one rule (expected utility); sometimes no rule satisfies them all (Arrow's theorem).

## 2. How the field is organised

My principle of division is: **who chooses, and what the outcome depends on besides the choice.**

- **One agent, uncertain world.** Risk (known probabilities), uncertainty (the agent must supply them), and ignorance (some possibilities are not even listed).
- **One agent, over time.** Discounting, plans, learning, waiting, and conflict between present and future selves.
- **Several agents, each choosing.** Game theory: the outcome depends on everyone's choices, so each must reason about the others.
- **One choice for many agents.** Social choice, which aggregates preferences or judgements, and mechanism design, which builds rules for agents who will act strategically.

A **rival cut** runs by purpose: normative (what coherent choice requires), descriptive (what people do) and prescriptive (how to help real people choose better). It crosses mine: each of the four settings has all three versions. It explains many quarrels better than mine does, because opponents are often answering different questions.

**Outside orderings.** The Stanford Encyclopedia (SEP) entry on decision theory moves from preference to utility, to the theorems of von Neumann–Morgenstern, Savage and Jeffrey, then to challenges and sequential choice. I took from it the priority of preference over utility, and unawareness as its own problem; I depart from its mainly normative, individual scope. Wikipedia's overview offers both the purpose cut and a cut by context: uncertainty, intertemporal choice, interaction, complex decisions. Mine is close to the latter, but treats complexity as a constraint on every setting. SEP keeps game theory and social choice separate; I join them because they share the same agent and axiomatic method.

## 3. Main questions

1. **What makes a set of choices rational?** Is consistency enough, or can goals themselves be mistaken? The theorems are settled; their authority is not.
2. **How should one act when probabilities are unknown?** One tradition says to form them anyway; another keeps ranges and acts cautiously. Open.
3. **How should future outcomes count now?** The logic is well mapped, the ethics disputed.
4. **What will, or should, happen when each agent's best choice depends on the others'?** Equilibrium is the standard answer, but does not say how agents reach one, or which.
5. **Can many preferences be combined into one reasonable group choice?** Not under Arrow's conditions. What to give up remains open.
6. **How can rules be designed so that self-interested behaviour gives good results?** Well understood only in clean settings.
7. **How do people actually choose, and are departures from the theory errors?** Regularities are documented; their interpretation is contested.
8. **How should an agent choose when deliberation is itself costly?** Open: computing the best way to compute threatens a regress.

## 4. Main ideas

1. **Utility is built from preference.** If preferences over gambles satisfy completeness, transitivity, continuity and independence, the agent acts *as if* maximising the expected value of some utility function. Utility can be a summary of a coherent pattern, not a quantity of pleasure.

2. **Belief and desire can be separated within choice.** Savage extended the result: suitable preferences among acts yield both a subjective probability and a utility. Probability becomes a guide to action, not only a frequency in the world. The separation relies on strong assumptions, such as an outcome's value not depending on the state.

3. **Information has value because it can change a choice.** An observation is worth the improvement in decisions it allows, minus its cost. For a standard expected-utility agent facing a passive world, free information never lowers expected utility. A fact that could not alter any choice has no decision value. In games free information can hurt, since others may react to what you are known to know.

4. **Choices are plans, solved backwards.** A present option's value depends on what you will do afterwards, so work back from the end. This turns a tangled future into a series of one-step problems, as in dynamic programming. It also makes flexibility valuable: when acting is irreversible and waiting informative, waiting can beat an act that already looks worthwhile.

5. **The self over time can be a set of players.** If discounting is steeper for near delays than for far ones, plans get reversed as their moment approaches. An agent who foresees this may profit from removing options, as Ulysses did at the mast. More choice is then not always better.

6. **With others involved, rational choice becomes a fixed point.** Usually no act is best in itself, only against what others do. A Nash equilibrium is a profile from which nobody gains by deviating alone. Nash's theorem guarantees one in every finite game if randomising is allowed.

7. **Individually rational choices can be collectively bad.** In the Prisoner's Dilemma each player has a dominant strategy, and following them leaves both worse off. The failure lies in the structure, not in stupidity or malice, so the remedy is to change the game.

8. **Collective rationality is not individual rationality writ large.** Majority preferences can cycle: A beats B, B beats C, C beats A. Arrow generalised the trouble: with at least three alternatives and finitely many voters, no rule for combining rankings meets unrestricted domain, an ordered result, weak Pareto, independence of irrelevant alternatives and non-dictatorship. "The will of the group" thus depends partly on the procedure.

9. **Institutions can be designed as games.** Fix the desired result, then seek rules whose equilibrium delivers it. Private information is the main obstacle, since people must be given reason to reveal it. A rule that is good if followed honestly may be bad once people optimise against it.

10. **Good choice is bounded choice.** Real agents have limited time, information and computation. Simon proposed searching until an option is good enough. Prospect theory says people judge gains and losses from a reference point, weigh losses more heavily and distort probabilities. Rationality may belong to the fit between procedure and environment, not to a choice alone.

## 5. Main concepts

- **Act, state, outcome**: what I do, how the world is, what results.
- **Preference**: a comparative ranking of options; the base notion.
- **Utility**: a numerical representation of preference.
- **Subjective probability**: degree of belief, as used in choosing.
- **Expected utility**: outcome utilities averaged by probability.
- **Independence**: a component common to two gambles should not affect their ranking.
- **Risk aversion**: preferring a sure amount to a gamble with the same mean.
- **Ambiguity**: uncertainty for which no single probability seems warranted.
- **Discounting**: the weight of later outcomes relative to earlier ones.
- **Commitment**: restricting one's own future options, to bind oneself or influence others.
- **Strategy**: a complete plan, specifying an act for every contingency.
- **Dominance**: being at least as good whatever happens, and sometimes better.
- **Nash equilibrium**: mutually best responses.
- **Pareto efficiency**: no one can be made better off without making someone worse off.
- **Incentive compatibility**: it is in each agent's interest to act as the rules intend, such as reporting truthfully.

The root is the act–state–outcome frame, then preference. Utility and probability come from these, and expected utility combines them. Strategy extends act; equilibrium needs strategy and utility; incentive compatibility needs equilibrium. Pareto efficiency needs only preference, so it survives where comparing utility between people is refused.

## 6. Tensions and debates

- **Axioms against intuitions.** In Allais's problem many thoughtful people violate independence; in Ellsberg's they avoid unknown odds. Either people err, or the axioms leave out something reasonable.
- **One probability or many.** A single prior gives decisive answers but may feign knowledge. Sets of priors are more honest, but need an extra rule for choice.
- **What utility is.** If only a representation of choice, it cannot explain choice or readily be compared between people. If a real mental quantity, it needs measurement beyond choice.
- **Bias or adaptation.** One programme catalogues deviations from a norm; another argues that simple heuristics suit real environments.
- **Causal or evidential choice.** In Newcomb's problem, should one count what an act causes, or also what it indicates? The issue sharpens for agents that can be copied or predicted.
- **Equilibrium: prediction or ideal?** Rationality alone does not generally yield equilibrium. Learning, evolution, convention or shared expectations must fill the gap.
- **Discounting future people.** Impatience about one's own consumption is a preference; giving later people less weight is an ethical claim. The shared mathematics does not decide the matter.

## 7. Lineage

*From general knowledge, except where the opened sources below cover it.*

- **1650s–1738.** Pascal and Fermat make chances calculable. Bernoulli replaces expected money with expected utility.
- **1780s.** Borda and Condorcet analyse voting; Condorcet finds both majority cycles and the jury theorem, under which competent, independent voters tend towards the truth.
- **1944–1954.** Von Neumann and Morgenstern found game theory and axiomatise utility; Nash generalises equilibrium (1950); Arrow proves his theorem (1951); Savage joins utility to subjective probability (1954). Wald treats statistics as decision, and Bellman develops dynamic programming.
- **1953–1979.** Allais, Ellsberg and Simon attack from within. Kahneman and Tversky turn anomalies into a rival descriptive theory.
- **1960s–1980s.** Harsanyi models private information, Selten refines equilibrium in sequential games, and Hurwicz, Myerson and Maskin turn game theory towards design. Maynard Smith and Price carry equilibrium into biology.

The thread: axioms made assumptions testable, and failed tests produced the behavioural and non-expected-utility branches.

## 8. Frontiers with other fields

- **Probability and statistics (foundation, both ways).** Probability supplies the calculus; choice supplies one argument for obeying it. *Shared:* Bayesian updating, loss, value of information.
- **Economics (overlap).** Its largest application, where much of the theory was built. *Shared:* utility, equilibrium, efficiency, incentives.
- **Psychology and neuroscience (dispute, then overlap).** They test the theory and supply alternatives. *Shared:* reference dependence, heuristics, discounting.
- **Computer science and AI (use and overlap).** Reinforcement learning is sequential decision under uncertainty, learned from experience. Algorithmic game theory asks whether equilibria can be computed. *Shared:* dynamic programming, exploration against exploitation, bounded rationality, reward misspecification.
- **Control and operations research (overlap).** The same optimisation over time, applied to physical or organisational systems. *Shared:* policy, state, feedback, backward recursion.
- **Philosophy (foundation and dispute).** Epistemology shares coherence of belief; ethics shares aggregation, fairness and duties to the future. *Shared:* practical reason, welfare comparison, precaution.
- **Politics and law (use).** Voting, bargaining, deterrence and constitutions. *Shared:* collective action, commitment, strategic voting.
- **Evolutionary biology (analogy made exact).** Fitness replaces utility and selection replaces deliberation. *Shared:* evolutionarily stable strategy, cooperation through repetition.
- **Information theory (partial analogy).** Both measure what a signal does to uncertainty, but bits and decision value differ: a one-bit message may be priceless, a long one worthless. They meet in repeated betting, where side information raises the optimal growth rate by at most its mutual information with the outcome.

The most active border, I judge, is with AI: it needs a theory of bounded, learning, copyable, interacting agents, much of which classical theory assumed away.

## 9. If you keep only seven things

1. **Expected utility from coherent preference.** The reference point: even its critics define themselves by which axiom they drop.
2. **Strategic equilibrium.** The largest conceptual step beyond the individual.
3. **Individual rationality can produce collective failure.** The most useful result for reading social situations.
4. **Impossibility of ideal aggregation (Arrow).** It turns the search for a perfect voting rule into a question of trade-offs.
5. **Sequential choice: solve backwards, and value information and flexibility.** It makes choice a process and connects to control and AI.
6. **Bounded and behavioural choice.** The main correction to the ideal agent.
7. **Incentive design.** It inverts the field, from analysing games to building them.

Subjective probability sits inside the first item. Time inconsistency was the closest omission.

## 10. Left out, and confidence

**Omitted:** cooperative games and bargaining solutions, matching, auctions in detail, equilibrium refinements, multi-criteria decision analysis, the many non-expected-utility models, and fair division.

**Least sure of:** whether games and social choice belong inside decision theory or beside it; ranking incentive design above time inconsistency; and AI as the most active frontier, which I did not check. Lineage and frontier sections rest mostly on memory.

## 11. Sources opened

Read through a page-extraction tool.

- Stanford Encyclopedia of Philosophy, [Decision Theory](https://plato.stanford.edu/entries/decision-theory/): contents and both halves of the text.
- Stanford Encyclopedia of Philosophy, [Social Choice Theory](https://plato.stanford.edu/entries/social-choice/): contents and roughly the first 60%.
- Stanford Encyclopedia of Philosophy, [Game Theory](https://plato.stanford.edu/entries/game-theory/): contents and roughly the first 30%, through part of section 2.8.
- Wikipedia, [Decision theory](https://en.wikipedia.org/wiki/Decision_theory): most of the article.

Unreachable: the JEL classification (aeaweb.org) and a game theory textbook page (mitpress.mit.edu). Wikipedia's [JEL page](https://en.wikipedia.org/wiki/JEL_classification_codes) opened but lacked the needed subcodes.

## 12. Index table

| name | kind | importance | leans on | neighbouring fields |
|---|---|---|---|---|
| What makes choices rational | question | 1 | preference, expected utility | philosophy, economics |
| Acting when probabilities are unknown | question | 1 | subjective probability, ambiguity | statistics, philosophy |
| How the future should count | question | 1 | discounting | economics, ethics |
| Outcome when best choices are interdependent | question | 1 | strategy, Nash equilibrium | economics, biology, politics |
| Combining many preferences into one choice | question | 1 | preference, Pareto efficiency | politics, philosophy |
| Designing rules for self-interested agents | question | 1 | incentive compatibility, Nash equilibrium | economics, computer science, law |
| How people actually choose | question | 1 | expected utility as benchmark | psychology, neuroscience |
| Choosing when deliberation is costly | question | 2 | value of information, bounded choice | AI, psychology |
| Utility is built from preference | idea | 1 | preference, independence | economics, philosophy |
| Belief and desire separated within choice | idea | 1 | act–state–outcome, preference | statistics, philosophy |
| Information has value because it can change a choice | idea | 1 | expected utility, subjective probability | statistics, information theory, AI |
| Choices are plans, solved backwards | idea | 1 | strategy, expected utility | control, operations research, AI |
| The self over time as a set of players | idea | 2 | discounting, commitment, strategy | psychology, economics, philosophy |
| Rational choice among others is a fixed point | idea | 1 | strategy, utility, Nash equilibrium | economics, biology, mathematics |
| Individually rational, collectively bad | idea | 1 | dominance, Pareto efficiency | politics, biology, economics |
| Collective is not individual rationality writ large | idea | 1 | preference, Pareto efficiency | politics, philosophy |
| Institutions can be designed as games | idea | 1 | Nash equilibrium, incentive compatibility | economics, law, computer science |
| Good choice is bounded choice | idea | 1 | preference, value of information | psychology, AI |
| Act, state, outcome | concept | 1 | none | statistics, AI |
| Preference | concept | 1 | act–state–outcome | economics, psychology |
| Utility | concept | 1 | preference | economics, philosophy |
| Subjective probability | concept | 1 | preference, act–state–outcome | statistics, philosophy |
| Expected utility | concept | 1 | utility, subjective probability, independence | economics, statistics |
| Independence | concept | 2 | preference | philosophy |
| Risk aversion | concept | 2 | expected utility | economics, finance |
| Ambiguity | concept | 2 | subjective probability | statistics, economics |
| Discounting | concept | 1 | utility | economics, psychology, AI |
| Commitment | concept | 2 | strategy, discounting | politics, economics |
| Strategy | concept | 1 | act–state–outcome | control, AI, biology |
| Dominance | concept | 2 | preference, act–state–outcome | operations research |
| Nash equilibrium | concept | 1 | strategy, utility | economics, biology, computer science |
| Pareto efficiency | concept | 1 | preference | economics, philosophy |
| Incentive compatibility | concept | 2 | Nash equilibrium | economics, computer science |
| Axioms against intuitions (Allais, Ellsberg) | debate | 1 | independence, ambiguity | psychology, philosophy |
| One probability or many | debate | 2 | subjective probability, ambiguity | statistics, philosophy |
| What utility is | debate | 1 | utility, preference | economics, philosophy, neuroscience |
| Bias or adaptation | debate | 2 | bounded choice, expected utility | psychology, biology |
| Causal or evidential choice (Newcomb) | debate | 3 | act–state–outcome, subjective probability | philosophy, AI |
| Equilibrium: prediction or ideal | debate | 2 | Nash equilibrium | economics, biology |
| Discounting future people | debate | 2 | discounting | ethics, climate policy |
