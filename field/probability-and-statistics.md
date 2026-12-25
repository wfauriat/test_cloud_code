# Probability and statistics

## 1. The field in brief

Probability and statistics are two directions of travel along one road.
Probability starts from a description of a random mechanism and deduces what
its outputs will look like. Statistics starts from outputs and reasons back to
the mechanism, knowing that many mechanisms could have produced them. The
first is deductive mathematics. The second is inductive: its conclusions go
beyond the data, so its theory is about how wrong they may be.

The common aim is to make uncertainty an object one can calculate with: state
it, propagate it, reduce it with evidence, and act under it. Statistical
learning belongs here when it asks why performance on seen cases says anything
about unseen ones. Causal inference belongs here because it asks when data
describe what would happen under an intervention, not only what tends to occur
together.

## 2. How the field is organised

I cut the field by the question being asked of a random mechanism.

1. **Modelling chance.** What follows from the assumptions? Axioms, random
   variables, dependence, limit theorems, stochastic processes.
2. **Producing data.** How should observations be obtained so that they can
   answer something? Sampling, randomised experiments, measurement,
   missingness.
3. **Inferring.** What do the data say about the mechanism? Estimation,
   testing, intervals, Bayesian updating, decision theory.
4. **Predicting.** How well will a fitted rule do on new cases?
   Regularisation, validation, learning theory.
5. **Explaining by intervention.** What would change if we acted? Potential
   outcomes, causal graphs, identification.

Computation (simulation, resampling, optimisation) runs through all five.

**Rival cuts.** The Stanford Encyclopedia entry on the philosophy of
statistics divides mainly by the meaning of probability, classical against
Bayesian, and then treats models separately. A second
rival, used by Wikipedia's outline of statistics, follows the workflow
(describe, collect, analyse, infer) and files probability theory as one topic
among many.

**What I took from outside orderings.** MIT's introductory course goes from
probability to Bayesian inference with known priors, then to unknown priors
and frequentist methods. Its unit titles, "pure applied probability" and
"applied probability", make a sharp point: with a known prior, inference is
just probability, and the dispute starts when the prior is unknown. The
outline of probability gave the climb from events through random variables and
convergence to processes. I depart from all of them in giving data production,
prediction and causation equal rank with inference. The Stanford entry leaves causation to its related topics; the MIT syllabus does not list it.

## 3. Main questions

- **What does a probability refer to?** A long-run frequency, a physical
  propensity, a degree of belief, or merely a measure obeying axioms? The
  calculus is settled; the meaning is not.
- **When does aggregate order emerge from individual randomness?** Largely
  answered for independent or weakly dependent quantities; much harder for
  strong dependence, heavy tails and high dimension.
- **How can a sample speak for more than itself?** This is induction in
  working clothes. Answers rest on how the data were produced, or on a model
  of it.
- **How much can be learned from this much data?** Lower bounds state what no
  method can beat, separating a bad method from an impossible task.
- **How complex should a model be?** Too simple misses structure, too flexible
  fits noise. There are many criteria and no universal winner.
- **When does association license a causal claim?** Settled in principle for
  ideal randomised experiments; conditional on assumptions elsewhere.
- **How can conclusions remain valid when the analysis was chosen after seeing
  the data?** Partly solved, and a large practical failure point.

## 4. Main ideas

**Randomness has a calculus.** A few axioms, with probability treated as a
measure of total mass one, support everything from dice to continuous random
paths. Uncertainty becomes something with structure. The axioms do not say
where the numbers come from.

**Aggregation creates regularity.** The law of large numbers says averages
settle down; the central limit theorem says their fluctuations are
approximately Gaussian, whatever the details, provided that variance is finite
and dependence limited. The typical error shrinks like one over the square
root of the sample size, so halving it costs four times the data.

**Conditioning is learning.** To learn something is to restrict attention to
the cases compatible with it. Bayes' theorem reverses the direction, turning
the probability of data given a hypothesis into that of the hypothesis given
data, at the price of a prior. It exposes a common error: a positive result on
an accurate test for a rare disease can still most likely be false.

**An estimate is itself random.** The data could have come out differently, so
any number computed from them has a distribution. Methods are judged by
behaviour over hypothetical repetitions, not by one answer. This gives
standard errors, confidence and power, and explains why a result without its
uncertainty is unfinished.

**How the data arose matters more than how many there are.** A large biased
sample gives a precise wrong answer, because sampling error shrinks with size
and bias does not. Survivors, volunteers and published studies are not random
draws. Design comes before analysis.

**Randomise to compare.** Assigning treatment by chance makes groups alike on
average, even in ways nobody has thought to measure. Chance turns from a
nuisance into an instrument.

**A little bias can buy a lot of stability.** Error decomposes into bias and
variance. Pulling estimates toward zero, toward one another, or toward a prior
can lower total error. Stein showed that, when three or more normal means are
estimated together under total squared error, the obvious estimator is beaten
everywhere by one that shrinks. Unbiasedness is therefore no sacred goal;
regularisation and hierarchical "partial pooling" follow.

**Fit is not generalisation.** A model evaluated on the data that shaped it
looks better than it is. Honest assessment needs fresh data, cross-validation
or a bound relating training error to true error through the richness of the
model class.

**Seeing is not doing.** The distribution of outcomes among those who took a
drug differs in kind from the distribution if everyone were given it. Causal
claims need assumptions about mechanism, stated as graphs or potential
outcomes, and only then can one ask whether data suffice. Those assumptions
cannot generally be tested from the same data.

## 5. Main concepts

Base layer, on which the rest depends:

- **Probability distribution**: how total probability is spread over outcomes.
- **Random variable**: a numerical outcome of a random mechanism.
- **Conditional probability**: probability recomputed within a restricted set
  of cases.
- **Independence**: learning one thing leaves the probabilities of the other
  unchanged.
- **Expectation and variance**: the probability-weighted average, and the mean
  squared distance from it.

Built on these:

- **Stochastic process**: a family of random variables indexed by time or
  space; Markov chains and martingales are the key types.
- **Statistical model**: the set of distributions regarded as candidates.
- **Likelihood**: the probability of the observed data, read as a function of
  the unknown parameter.
- **Prior and posterior**: distributions over unknowns before and after data.
- **p-value**: how often data at least this extreme would occur if the null
  hypothesis held; not the probability that the null is true.
- **Confidence interval**: output of a procedure that covers the truth at a
  stated rate over repetitions.
- **Loss and risk**: the cost of an error, and its expected value.
- **Exchangeability**: order carries no information; the weaker cousin of
  independence that supports much of prediction and Bayesian modelling.
- **Confounder**: a common cause that makes association differ from effect.
- **Identifiability**: whether even infinite data would determine the quantity
  sought.

Distribution and conditioning are the roots. Independence is defined from
them; likelihood needs a model; posterior needs likelihood; risk needs
expectation; identifiability comes logically before estimation.

## 6. Tensions and debates

- **Bayesian or frequentist.** Should probability apply to hypotheses, or only
  to data and procedures? One side answers the question people ask but needs a
  prior; the other guarantees error rates but not the credibility of this
  conclusion. In practice many statisticians use both, and with plentiful data
  and a fixed regular model the answers often nearly agree.
- **Does the stopping rule matter?** Under the likelihood principle, the
  reason for ending an experiment is irrelevant if it depends only on the data
  seen. For error-rate control it is crucial.
- **Significance testing.** Fixed thresholds with selective reporting are
  widely blamed as one contributor to failed replications. Proposed remedies
  include stricter thresholds, estimation instead, preregistration, or no
  thresholds.
- **Model the mechanism or optimise prediction?** Breiman's "two cultures":
  one posits a data-generating model and interprets it, the other judges an
  algorithm by predictive accuracy.
- **Graphs or potential outcomes.** Two languages for causation. They are
  largely intertranslatable, so the quarrel is mostly about which assumptions
  each makes easy to state and check.
- **Why do overparameterised models generalise?** Very flexible models can fit
  training data perfectly and still predict well, against the simple reading
  of the bias-variance story. The decomposition survives; the identification
  of complexity with parameter count does not.

## 7. Lineage

This section is from memory.

- **1654 to 1713.** Pascal and Fermat price interrupted games. Jacob Bernoulli
  proves a law of large numbers, linking chance to frequency.
- **1763 to 1812.** Bayes and then Laplace invert the question, from causes to
  effects into effects to causes. The normal curve and least squares
  (Legendre, Gauss) tie probability to measurement error.
- **19th century.** Quetelet, Galton and Pearson move variation from error to
  subject matter. Regression and correlation come out of heredity studies,
  entangled with eugenics.
- **1920s and 1930s.** Fisher supplies likelihood and randomised design;
  Neyman and Pearson recast testing as error control. In 1933 Kolmogorov
  grounds probability in measure theory. De Finetti and Ramsey rebuild it on
  belief.
- **Mid-century.** Wald unifies inference as decision under loss; Stein's
  result undermines unbiasedness; Itô's calculus opens continuous random
  dynamics.
- **1970s to 1990s.** Computing changes the feasible: bootstrap, Markov chain
  Monte Carlo and cross-validation. Vapnik and Chervonenkis found learning
  theory. Rubin and Pearl formalise causation.
- **After 2000.** High-dimensional data make sparsity and multiple testing
  central, deep learning unsettles complexity theory, and the replication
  crisis returns attention to design and selection.

## 8. Frontiers with other fields

- **Mathematical analysis (foundation).** Measure theory supplies the ground;
  probability gives back methods, such as proving that an object exists by
  showing that a random one works. Shared: measure, convergence,
  concentration.
- **Computer science and machine learning (overlap).** Learning theory belongs
  to both. Disputed: whether an explicit model of the data is needed. Shared:
  generalisation, regularisation, stochastic approximation, sampling.
- **Information theory (overlap).** Entropy measures uncertainty, and
  Kullback–Leibler divergence measures the cost of using the wrong
  distribution. Akaike's criterion rests on it. Shared: entropy, divergence, limits on recovery from noise.
- **Physics (overlap, sometimes analogy).** Statistical mechanics derives bulk
  behaviour from random microstates. Shared: Brownian motion, Gibbs
  distributions, Monte Carlo sampling. Equating statistical and thermodynamic
  entropy is exact in some settings, loose in others.
- **Economics and decision theory (overlap).** Expected utility and
  statistical risk share a form. Econometrics contributed instrumental
  variables and much of the thinking about selection.
- **Biology, medicine and social science (use, and origin).** They consume
  methods, but trials, genetics, epidemiology and surveys also generated them.
  Shared: randomised trial, confounding, latent variable.
- **Philosophy (foundation and dispute).** Induction, confirmation, causation
  and the meaning of probability belong to both.
- **Psychology (use and dispute).** Probability serves as a standard for human
  judgement, as in base-rate neglect; whether it is the right standard is
  contested.

## 9. If you keep only seven things

1. **Conditioning, with Bayes' theorem.** The one operation that connects
   probability to learning; misuse causes the most consequential errors.
2. **Aggregation creates regularity.** Without laws of large numbers and
   central limits, data would teach nothing general.
3. **An estimate is itself random.** This is the distinctive statistical habit
   of mind and the source of every honest error bar.
4. **Seeing is not doing.** It marks the limit of what data alone can say.
5. **How data arise matters more than how many.** Randomisation and selection
   bias are two faces of it; size does not cure it.
6. **Fit is not generalisation.** It disciplines all modelling, from a
   straight line to a neural network.
7. **The bias-variance trade-off and shrinkage.** The surprising idea that
   deliberate distortion improves estimates, uniting regularisation, priors
   and pooling.

## 10. Left out, and confidence

Omitted: specific distributions and tests, time series and spatial methods,
survival analysis, multivariate methods, extreme values, differential privacy,
official statistics, visualisation, and most of modern probability (random
matrices, percolation, rough paths). Stochastic processes are compressed to
one concept, which understates their place in probability research.

I am least sure of three choices: making causal inference a full division;
treating prediction as separate from inference; and calling the two causal
languages "largely intertranslatable", which some practitioners would qualify.
Statements not credited to an opened source, including all names and dates in
section 7, Stein's result and Breiman's "two cultures", are from memory and
were not checked.

## 11. Sources opened

All were read through a tool that returns summaries of the page, not its full
text.

- Stanford Encyclopedia of Philosophy, "Philosophy of Statistics":
  <https://plato.stanford.edu/entries/statistics/>
- MIT OpenCourseWare 18.05, Introduction to Probability and Statistics, Spring
  2022, syllabus:
  <https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/syllabus/>
- Wikipedia, "Outline of probability":
  <https://en.wikipedia.org/wiki/Outline_of_probability>
- Wikipedia, "Outline of statistics":
  <https://en.wikipedia.org/wiki/Outline_of_statistics>

The Mathematics Subject Classification (zbmath.org) was tried and could not be
reached, so no formal classification scheme was consulted.

## 12. Index table

| name | kind | importance | leans on | neighbouring fields |
|---|---|---|---|---|
| What does a probability refer to? | question | 1 | Probability distribution | philosophy, physics |
| When does aggregate order emerge from randomness? | question | 1 | Independence, Expectation and variance | analysis, physics |
| How can a sample speak for more than itself? | question | 1 | Statistical model, How data arise matters more than how many | philosophy |
| How much can be learned from this much data? | question | 2 | Loss and risk, Statistical model | information theory, computer science |
| How complex should a model be? | question | 1 | Fit is not generalisation, A little bias can buy a lot of stability | machine learning, philosophy |
| When does association license a causal claim? | question | 1 | Confounder, Identifiability | epidemiology, economics, philosophy |
| How to stay valid after data-driven choices? | question | 2 | p-value, An estimate is itself random | social science, medicine |
| Randomness has a calculus | idea | 1 | Probability distribution, Random variable | analysis |
| Aggregation creates regularity | idea | 1 | Independence, Expectation and variance | physics, analysis |
| Conditioning is learning | idea | 1 | Conditional probability | philosophy, psychology, machine learning |
| An estimate is itself random | idea | 1 | Random variable, Statistical model | all empirical sciences |
| How data arise matters more than how many | idea | 1 | Conditional probability, Expectation and variance | social science, medicine |
| Randomise to compare | idea | 1 | Independence, Confounder | medicine, economics |
| A little bias can buy a lot of stability | idea | 1 | Expectation and variance, Loss and risk | machine learning |
| Fit is not generalisation | idea | 1 | Loss and risk, Statistical model | machine learning, philosophy |
| Seeing is not doing | idea | 1 | Conditional probability, Confounder | philosophy, economics, epidemiology |
| Probability distribution | concept | 1 | (root) | analysis, physics |
| Random variable | concept | 1 | Probability distribution | analysis |
| Conditional probability | concept | 1 | Probability distribution | philosophy, psychology |
| Independence | concept | 1 | Conditional probability | analysis |
| Expectation and variance | concept | 1 | Random variable | analysis, economics |
| Stochastic process | concept | 2 | Random variable, Conditional probability | physics, finance, biology |
| Statistical model | concept | 1 | Probability distribution | philosophy, all empirical sciences |
| Likelihood | concept | 1 | Statistical model | information theory |
| Prior and posterior | concept | 1 | Likelihood, Conditional probability | philosophy, machine learning |
| p-value | concept | 2 | Statistical model, Random variable | medicine, psychology |
| Confidence interval | concept | 2 | Statistical model, An estimate is itself random | all empirical sciences |
| Loss and risk | concept | 2 | Expectation and variance | economics, machine learning |
| Exchangeability | concept | 3 | Probability distribution | philosophy, machine learning |
| Confounder | concept | 1 | Conditional probability | epidemiology, economics |
| Identifiability | concept | 2 | Statistical model | economics, epidemiology |
| Bayesian or frequentist | debate | 1 | Prior and posterior, Confidence interval | philosophy |
| Does the stopping rule matter? | debate | 3 | Likelihood, p-value | philosophy, medicine |
| Significance testing | debate | 2 | p-value | psychology, medicine |
| Model the mechanism or optimise prediction? | debate | 2 | Statistical model, Fit is not generalisation | machine learning |
| Graphs or potential outcomes | debate | 3 | Seeing is not doing, Identifiability | computer science, economics |
| Why do overparameterised models generalise? | debate | 2 | Fit is not generalisation, A little bias can buy a lot of stability | machine learning, physics |
