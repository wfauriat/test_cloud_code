window.GRAPH = {
 "nodes": [
  {
   "id": "acting-before-knowing",
   "type": "question",
   "title": "Acting Before We Know Enough",
   "key_nodes": [],
   "summary": "Decisions rarely wait for certainty. A bridge must be built, a treatment chosen or a system controlled while important facts remain unknown. The question is what makes such a choice a good one, given that a good choice can still turn out badly."
  },
  {
   "id": "allais-paradox",
   "type": "result",
   "title": "Allais Paradox",
   "key_nodes": [],
   "summary": "A pair of choices in which many people prefer options that no single expected-utility function can justify together. The pattern violates the independence axiom.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "analysis",
   "type": "field",
   "title": "Analysis",
   "key_nodes": [
    "real-numbers",
    "limit",
    "derivative",
    "integral",
    "differential-equation",
    "measure",
    "optimization",
    "gradient-descent"
   ],
   "summary": "The study of limits and of what is built from them: continuity, derivatives, integrals and measure. It makes reasoning about the continuous and the infinitely small rigorous."
  },
  {
   "id": "approximation",
   "type": "idea",
   "title": "Approximation",
   "key_nodes": [],
   "summary": "Replace an intractable object with a simpler one while controlling the error. Limits, derivatives, numerical methods and large-sample statistics all follow this pattern.",
   "depth": 0,
   "supports": 0
  },
  {
   "id": "autoencoder",
   "type": "method",
   "title": "Autoencoder",
   "key_nodes": [],
   "summary": "A neural network trained to reproduce its input through a constrained internal representation, which then serves as a learned encoding. Nonlinear layers let it capture curved structure.",
   "depth": 5,
   "supports": 0
  },
  {
   "id": "axiomatic-method",
   "type": "idea",
   "title": "Axiomatic Method",
   "key_nodes": [],
   "summary": "State a few assumptions explicitly, then accept only what can be deduced from them. This separates the question of whether a conclusion follows from the question of whether the assumptions are true.",
   "depth": 2,
   "supports": 1
  },
  {
   "id": "bayes-decision-rule",
   "type": "method",
   "title": "Bayes Decision Rule",
   "key_nodes": [],
   "summary": "Choose the act that minimises expected loss under the posterior distribution. It keeps two inputs apart: what the data say, and what the errors cost.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "bayes-theorem",
   "type": "result",
   "title": "Bayes' Theorem",
   "key_nodes": [],
   "summary": "$P(H\\mid E)=P(E\\mid H)P(H)/P(E)$: it reverses the direction of conditioning. As mathematics it is uncontroversial. Dispute begins over whether hypotheses may be given probabilities.",
   "depth": 3,
   "supports": 3
  },
  {
   "id": "bayesian-epistemology",
   "type": "position",
   "title": "Bayesian Epistemology",
   "key_nodes": [],
   "summary": "Rational belief comes in degrees that should obey the probability axioms and be updated by conditioning on evidence. Evidence confirms a hypothesis when it raises its probability.",
   "depth": 4,
   "supports": 0
  },
  {
   "id": "bayesian-inference",
   "type": "method",
   "title": "Bayesian Inference",
   "key_nodes": [],
   "summary": "Combine a prior over parameters with the likelihood to obtain a posterior distribution. Estimates, intervals and predictions are all read from that posterior.",
   "depth": 5,
   "supports": 1
  },
  {
   "id": "bayesianism",
   "type": "position",
   "title": "Bayesianism",
   "key_nodes": [],
   "summary": "Probability expresses a degree of belief or plausibility, so hypotheses and parameters can have probabilities. Learning means updating them by conditioning on data.",
   "depth": 3,
   "supports": 0
  },
  {
   "id": "belief",
   "type": "concept",
   "title": "Belief",
   "key_nodes": [],
   "summary": "The attitude of taking something to be the case. It may be treated as all-or-nothing or as coming in degrees, and the choice shapes later theory.",
   "depth": 0,
   "supports": 11
  },
  {
   "id": "bias-variance-decomposition",
   "type": "result",
   "title": "Bias–Variance Decomposition",
   "key_nodes": [],
   "summary": "Expected squared prediction error splits into squared bias, variance and irreducible noise. More flexible models often lower bias while raising variance, although very large models can depart from the simple U-shaped picture.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "bootstrap",
   "type": "method",
   "title": "Bootstrap",
   "key_nodes": [],
   "summary": "Approximate a sampling distribution by resampling the observed data with replacement and recomputing the statistic. It replaces derivation with computation.",
   "depth": 7,
   "supports": 0
  },
  {
   "id": "bounded-rationality",
   "type": "position",
   "title": "Bounded Rationality",
   "key_nodes": [],
   "summary": "Real agents have limited time, information and computing power, so rationality should be judged within those limits. Simon's notion of satisficing, accepting an option that is good enough, is the classic example.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "central-limit-theorem",
   "type": "result",
   "title": "Central Limit Theorem",
   "key_nodes": [],
   "summary": "Suitably standardised sums of many independent, identically distributed variables with finite variance become approximately normal, whatever the original distribution.",
   "depth": 7,
   "supports": 0
  },
  {
   "id": "choice-under-uncertainty",
   "type": "problem",
   "title": "Choice under Uncertainty",
   "key_nodes": [],
   "summary": "Choose an act when its outcome depends on something unknown. It is common to separate risk, where probabilities are available, from deeper uncertainty, where they are not.",
   "depth": 3,
   "supports": 4
  },
  {
   "id": "coherentism",
   "type": "position",
   "title": "Coherentism",
   "key_nodes": [],
   "summary": "Beliefs are justified by how well they fit together, not by resting on a privileged base. The difficulty is that well-made fictions are coherent too.",
   "depth": 4,
   "supports": 0
  },
  {
   "id": "competing-aims",
   "type": "question",
   "title": "What to Do When Aims Conflict?",
   "key_nodes": [],
   "summary": "Cheaper or safer, faster or more accurate, my interest or yours: improving one thing often worsens another. The question is how to choose when no option is best in every respect, and who decides what counts for how much."
  },
  {
   "id": "conditional-probability",
   "type": "concept",
   "title": "Conditional Probability",
   "key_nodes": [],
   "summary": "The probability of $A$ given that $B$ occurred: $P(A\\mid B)=P(A\\cap B)/P(B)$ when $P(B)>0$. It describes how information changes probabilities, and it defines independence as the absence of change.",
   "depth": 2,
   "supports": 8
  },
  {
   "id": "confidence-interval",
   "type": "method",
   "title": "Confidence Interval",
   "key_nodes": [],
   "summary": "A procedure producing intervals that contain the true value in a stated proportion of repeated samples. The 95% belongs to the procedure, not to any single computed interval.",
   "depth": 7,
   "supports": 0
  },
  {
   "id": "control-engineering",
   "type": "field",
   "title": "Control Engineering",
   "key_nodes": [
    "dynamical-system",
    "feedback",
    "control-problem",
    "stability",
    "pid-control",
    "kalman-filter",
    "optimal-control"
   ],
   "summary": "Making systems behave as desired despite disturbances and imperfect knowledge, mainly by measuring what they do and correcting it."
  },
  {
   "id": "control-problem",
   "type": "problem",
   "title": "Control Problem",
   "key_nodes": [],
   "summary": "Choose inputs so that a system follows a desired behaviour despite disturbances and an imperfect model.",
   "depth": 6,
   "supports": 2
  },
  {
   "id": "covariance",
   "type": "concept",
   "title": "Variance and Covariance",
   "key_nodes": [],
   "summary": "Variance measures spread around the mean; covariance measures how two variables vary together linearly. For several variables they form a symmetric matrix.",
   "depth": 5,
   "supports": 5
  },
  {
   "id": "cross-validation",
   "type": "method",
   "title": "Cross-Validation",
   "key_nodes": [],
   "summary": "Repeatedly fit on part of the data and evaluate on the held-out rest. It estimates predictive performance without needing a new sample.",
   "depth": 5,
   "supports": 0
  },
  {
   "id": "decision-problem",
   "type": "concept",
   "title": "Decision Problem",
   "key_nodes": [],
   "summary": "A set of available acts, a set of possible states of the world, and an outcome for each pair. Writing a choice this way separates what we control, what we do not, and what we care about.",
   "depth": 2,
   "supports": 17
  },
  {
   "id": "decision-theory",
   "type": "field",
   "title": "Decision Theory",
   "key_nodes": [
    "decision-problem",
    "preference",
    "utility",
    "expected-utility-theory",
    "von-neumann-morgenstern",
    "risk-aversion",
    "loss-function",
    "bayes-decision-rule",
    "value-of-information",
    "bounded-rationality",
    "dynamic-programming",
    "strategic-interaction",
    "nash-equilibrium"
   ],
   "summary": "The study of how choices are made, and how they should be, when outcomes are uncertain or aims conflict. It joins probability, which describes what may happen, to a representation of what is wanted. It has a normative side (what is rational) and a descriptive one (what people do)."
  },
  {
   "id": "deduction",
   "type": "concept",
   "title": "Deduction",
   "key_nodes": [],
   "summary": "Inference in which true premises guarantee a true conclusion. The guarantee has a price: in an important sense, the conclusion says nothing beyond what the premises already contained.",
   "depth": 1,
   "supports": 5
  },
  {
   "id": "demarcation-problem",
   "type": "problem",
   "title": "Demarcation Problem",
   "key_nodes": [],
   "summary": "What distinguishes science from non-science and pseudoscience? Many philosophers now doubt that a single criterion exists.",
   "depth": 2,
   "supports": 0
  },
  {
   "id": "derivative",
   "type": "concept",
   "title": "Derivative",
   "key_nodes": [],
   "summary": "The best linear approximation to a function near a point. In one dimension this is the slope; in several it is a linear map, represented by the Jacobian.",
   "depth": 3,
   "supports": 13
  },
  {
   "id": "design-optimization",
   "type": "method",
   "title": "Design Optimization",
   "key_nodes": [],
   "summary": "Describe a design by variables, state an objective and constraints, and search for the best combination numerically. The result is only as good as the model and the objective chosen.",
   "depth": 3,
   "supports": 0
  },
  {
   "id": "design-problem",
   "type": "problem",
   "title": "Design under Constraints",
   "key_nodes": [],
   "summary": "Find an artefact that meets its requirements within the limits of physics, cost and time. Usually many solutions exist, and the problem itself becomes clearer as solutions are tried.",
   "depth": 1,
   "supports": 1
  },
  {
   "id": "differential-equation",
   "type": "concept",
   "title": "Differential Equation",
   "key_nodes": [],
   "summary": "An equation relating an unknown function to its derivatives. Most physical laws take this form: they say how things change, and solving the equation tells what happens.",
   "depth": 4,
   "supports": 10
  },
  {
   "id": "dimensionality-reduction",
   "type": "problem",
   "title": "Dimensionality Reduction",
   "key_nodes": [],
   "summary": "Represent high-dimensional data with fewer variables while keeping the structure that matters. Methods differ mainly in what they count as structure.",
   "depth": 3,
   "supports": 0
  },
  {
   "id": "dynamic-programming",
   "type": "method",
   "title": "Dynamic Programming",
   "key_nodes": [],
   "summary": "Solve a sequential problem by working back from the end: the best plan from any state uses the best plan from the state that follows. Its cost grows quickly with the number of state variables.",
   "depth": 3,
   "supports": 0
  },
  {
   "id": "dynamical-system",
   "type": "concept",
   "title": "Dynamical System",
   "key_nodes": [],
   "summary": "A system described by a state and a rule for how that state evolves. Even simple deterministic rules can produce behaviour that is unpredictable in practice.",
   "depth": 5,
   "supports": 5
  },
  {
   "id": "eigenvalues",
   "type": "concept",
   "title": "Eigenvalues and Eigenvectors",
   "key_nodes": [],
   "summary": "Directions that a linear map only stretches: $Av=\\lambda v$ with $v\\neq 0$. They reveal how the map acts when repeated or decomposed.",
   "depth": 4,
   "supports": 3
  },
  {
   "id": "empiricism",
   "type": "position",
   "title": "Empiricism",
   "key_nodes": [],
   "summary": "Substantive knowledge of the world comes from experience. Its classic difficulties are mathematics, which seems independent of experience, and induction, which goes beyond it.",
   "depth": 4,
   "supports": 0
  },
  {
   "id": "engineering-design",
   "type": "field",
   "title": "Engineering Design",
   "key_nodes": [
    "requirement",
    "design-problem",
    "trade-off",
    "modularity",
    "prototyping",
    "design-optimization",
    "pareto-optimality",
    "safety-factor"
   ],
   "summary": "Turning a need into a specified artefact. It moves back and forth between proposing solutions and learning what the problem really requires."
  },
  {
   "id": "engineering",
   "type": "field",
   "title": "Engineering",
   "key_nodes": [
    "engineering-design",
    "modelling-and-simulation",
    "control-engineering",
    "reliability-engineering",
    "trade-off",
    "modularity",
    "feedback",
    "robustness"
   ],
   "summary": "The disciplined creation of things that must work in the real world, under limits of cost, time, safety and knowledge. It uses science wherever it can, but judges its models by whether they are adequate for a purpose, and it must often act before the science is complete."
  },
  {
   "id": "epistemology",
   "type": "field",
   "title": "Epistemology",
   "key_nodes": [
    "belief",
    "truth",
    "justification",
    "knowledge",
    "gettier-problem",
    "regress-problem",
    "rationalism",
    "empiricism",
    "philosophy-of-science"
   ],
   "summary": "The philosophical study of knowledge: what it is, what justifies belief, and how far it can extend. It is organised by problems and competing positions more than by accumulated results."
  },
  {
   "id": "estimator",
   "type": "concept",
   "title": "Estimator",
   "key_nodes": [],
   "summary": "A function of the data used to guess an unknown quantity. Because the data are random the estimator is too, so it can be assessed by its bias and variance.",
   "depth": 5,
   "supports": 6
  },
  {
   "id": "evidence",
   "type": "concept",
   "title": "Evidence",
   "key_nodes": [],
   "summary": "Whatever bears on whether a claim is true. How observations support general theories, and how strongly, is the subject of confirmation theory.",
   "depth": 1,
   "supports": 16
  },
  {
   "id": "expectation",
   "type": "concept",
   "title": "Expectation",
   "key_nodes": [],
   "summary": "The probability-weighted average of a random variable. It is linear even when the variables are dependent, which accounts for much of its usefulness.",
   "depth": 4,
   "supports": 25
  },
  {
   "id": "expected-utility-theory",
   "type": "position",
   "title": "Expected Utility Theory",
   "key_nodes": [],
   "summary": "A rational agent chooses the act with the highest probability-weighted average utility. It is the standard normative account, and a contested description of actual behaviour.",
   "depth": 5,
   "supports": 3
  },
  {
   "id": "failure-prevention",
   "type": "problem",
   "title": "Preventing Failure",
   "key_nodes": [],
   "summary": "Keep a system from causing harm or ceasing to work, including through combinations of events that no one has seen together. Absence of past failures is limited evidence of safety.",
   "depth": 1,
   "supports": 0
  },
  {
   "id": "falsificationism",
   "type": "position",
   "title": "Falsificationism",
   "key_nodes": [],
   "summary": "Popper's view that theories cannot be confirmed, only exposed to tests they might fail. A claim is scientific if some possible observation could refute it.",
   "depth": 4,
   "supports": 0
  },
  {
   "id": "fault-tree-analysis",
   "type": "method",
   "title": "Fault Tree Analysis",
   "key_nodes": [],
   "summary": "Start from an unwanted event and work back through the combinations of causes that could produce it, linked by AND and OR gates. With probabilities for the basic events, the top event's probability can be computed.",
   "depth": 3,
   "supports": 0
  },
  {
   "id": "feedback",
   "type": "idea",
   "title": "Feedback",
   "key_nodes": [],
   "summary": "Use the observed result of an action to adjust the next one. It can correct for errors that were never predicted, but delayed or excessive correction can destabilise a system.",
   "depth": 0,
   "supports": 0
  },
  {
   "id": "fenics",
   "type": "tool",
   "title": "FEniCS",
   "key_nodes": [],
   "summary": "An open-source platform for solving partial differential equations with finite elements, from a near-mathematical statement of the problem."
  },
  {
   "id": "finite-element-method",
   "type": "method",
   "title": "Finite Element Method",
   "key_nodes": [],
   "summary": "Divide a domain into small elements, approximate the solution by simple functions on each, and assemble the pieces into one large system of equations.",
   "depth": 5,
   "supports": 0
  },
  {
   "id": "finite-vantage-point",
   "type": "question",
   "title": "Concluding from a Finite Vantage Point",
   "key_nodes": [],
   "summary": "We only ever see a limited sample of the world, from a particular position, yet we want conclusions that reach beyond it. Philosophy asks whether this can be justified at all. Statistics asks how to do it well, and at what risk of error."
  },
  {
   "id": "foundationalism",
   "type": "position",
   "title": "Foundationalism",
   "key_nodes": [],
   "summary": "Some beliefs are justified without support from others, and all remaining justification rests on them. The difficulty is to say which beliefs these are and why.",
   "depth": 4,
   "supports": 0
  },
  {
   "id": "frequentism",
   "type": "position",
   "title": "Frequentism",
   "key_nodes": [],
   "summary": "Probability is a long-run relative frequency, so it applies to repeatable events and not to fixed hypotheses. Methods are judged by how they would perform over repeated samples.",
   "depth": 2,
   "supports": 0
  },
  {
   "id": "function",
   "type": "concept",
   "title": "Function",
   "key_nodes": [],
   "summary": "A rule assigning to each element of one set exactly one element of another. Linear maps, random variables, estimators and predictive models are all functions.",
   "depth": 1,
   "supports": 65
  },
  {
   "id": "generalization",
   "type": "problem",
   "title": "Generalization",
   "key_nodes": [],
   "summary": "Ensure that a model performs well on new cases, not only on the data used to fit it. Failure through fitting noise is called overfitting.",
   "depth": 4,
   "supports": 1
  },
  {
   "id": "gettier-problem",
   "type": "problem",
   "title": "Gettier Problem",
   "key_nodes": [],
   "summary": "Cases in which a belief is justified and true, yet true only by luck, so that it does not seem to be knowledge. They show that the traditional analysis is incomplete.",
   "depth": 4,
   "supports": 0
  },
  {
   "id": "gradient-descent",
   "type": "method",
   "title": "Gradient Descent",
   "key_nodes": [],
   "summary": "Repeatedly step in the direction in which the objective decreases fastest. It is simple and scales well, but on non-convex problems it need not reach a global minimum.",
   "depth": 4,
   "supports": 1
  },
  {
   "id": "hypothesis-testing",
   "type": "method",
   "title": "Hypothesis Testing",
   "key_nodes": [],
   "summary": "Measure how surprising the data would be if a null hypothesis were true, and reject it if they are surprising enough. A p-value is not the probability that the null is true.",
   "depth": 7,
   "supports": 0
  },
  {
   "id": "incompleteness-theorems",
   "type": "result",
   "title": "Gödel's Incompleteness Theorems",
   "key_nodes": [],
   "summary": "Any consistent, effectively axiomatised system able to express enough arithmetic contains statements it can neither prove nor refute. Such a system also cannot prove its own consistency. Truth and provability therefore come apart.",
   "depth": 3,
   "supports": 0
  },
  {
   "id": "induction",
   "type": "concept",
   "title": "Induction",
   "key_nodes": [],
   "summary": "Inference that goes beyond its premises, typically from observed cases to unobserved ones. Its conclusions can be well supported and still false.",
   "depth": 2,
   "supports": 2
  },
  {
   "id": "inner-product",
   "type": "concept",
   "title": "Inner Product",
   "key_nodes": [],
   "summary": "An operation taking two vectors to a number, giving a vector space lengths, angles and orthogonality. It is what makes projection onto a closest point possible.",
   "depth": 3,
   "supports": 4
  },
  {
   "id": "instrumentalism",
   "type": "position",
   "title": "Instrumentalism",
   "key_nodes": [],
   "summary": "Theories are tools for organising and predicting observations, and need not be read as true descriptions of unobservable reality.",
   "depth": 1,
   "supports": 0
  },
  {
   "id": "integral",
   "type": "concept",
   "title": "Integral",
   "key_nodes": [],
   "summary": "The accumulated total of a quantity over a region, defined as a limit of finite sums. The Lebesgue version extends the idea to any measure, which unifies sums and integrals.",
   "depth": 3,
   "supports": 28
  },
  {
   "id": "justification",
   "type": "concept",
   "title": "Justification",
   "key_nodes": [],
   "summary": "What makes a belief reasonable to hold, as opposed to a lucky guess. Internalists require that the reasons be accessible to the believer; externalists may require only a reliable process.",
   "depth": 2,
   "supports": 9
  },
  {
   "id": "kalman-filter",
   "type": "method",
   "title": "Kalman Filter",
   "key_nodes": [],
   "summary": "Track a hidden, changing state by alternating prediction from a model with correction from noisy measurements. Each source is weighted according to its uncertainty.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "knowledge-or-luck",
   "type": "question",
   "title": "Telling Knowledge from Luck",
   "key_nodes": [],
   "summary": "Being right is not enough, since one can be right by accident. The question is what separates a well-founded conclusion from a fortunate guess, or a real pattern from a coincidence."
  },
  {
   "id": "knowledge",
   "type": "concept",
   "title": "Knowledge",
   "key_nodes": [],
   "summary": "Traditionally analysed as justified true belief. That analysis is now widely regarded as insufficient, and there is no agreed replacement.",
   "depth": 3,
   "supports": 3
  },
  {
   "id": "law-of-large-numbers",
   "type": "result",
   "title": "Law of Large Numbers",
   "key_nodes": [],
   "summary": "The average of many independent, identically distributed observations converges to their expectation, when that expectation is finite. It links theoretical averages to long-run observed ones.",
   "depth": 5,
   "supports": 2
  },
  {
   "id": "least-squares",
   "type": "method",
   "title": "Least Squares",
   "key_nodes": [],
   "summary": "Choose coefficients that minimise the sum of squared residuals. Geometrically, the fitted values are the orthogonal projection of the response onto the span of the predictors.",
   "depth": 5,
   "supports": 0
  },
  {
   "id": "likelihood",
   "type": "concept",
   "title": "Likelihood",
   "key_nodes": [],
   "summary": "The probability or density of the observed data, regarded as a function of the parameters. It ranks parameter values by how well they predicted the data, and it is not a probability distribution over them.",
   "depth": 4,
   "supports": 3
  },
  {
   "id": "limit",
   "type": "concept",
   "title": "Limit",
   "key_nodes": [],
   "summary": "The value a sequence or function approaches as closely as desired. It replaces vague talk of the infinitely small with a precise statement about errors.",
   "depth": 2,
   "supports": 40
  },
  {
   "id": "linear-algebra",
   "type": "field",
   "title": "Linear Algebra",
   "key_nodes": [
    "vector-space",
    "linear-map",
    "matrix",
    "inner-product",
    "eigenvalues",
    "spectral-theorem",
    "svd"
   ],
   "summary": "The study of vector spaces and the linear maps between them. Its problems are unusually tractable, so much of applied mathematics works by reducing a harder question to a linear one."
  },
  {
   "id": "linear-map",
   "type": "concept",
   "title": "Linear Map",
   "key_nodes": [],
   "summary": "A function between vector spaces satisfying $f(ax+by)=af(x)+bf(y)$. It is fully determined by its action on a basis.",
   "depth": 3,
   "supports": 7
  },
  {
   "id": "linearity",
   "type": "idea",
   "title": "Linearity",
   "key_nodes": [],
   "summary": "The whole is the sum of its parts: the response to a combination is the combination of the responses. Assuming it makes problems decomposable, which is why it is so often the first model tried.",
   "depth": 0,
   "supports": 0
  },
  {
   "id": "logic-and-foundations",
   "type": "field",
   "title": "Logic and Foundations",
   "key_nodes": [
    "set",
    "function",
    "deduction",
    "proof",
    "axiomatic-method",
    "incompleteness-theorems"
   ],
   "summary": "The part of mathematics that examines its own basis: what a valid inference is, what objects are built from, and what formal systems can and cannot prove. It is also the closest neighbour of epistemology."
  },
  {
   "id": "loss-function",
   "type": "concept",
   "title": "Loss Function",
   "key_nodes": [],
   "summary": "A function giving the cost of each act, prediction or estimate when the truth turns out a certain way. It is utility with the sign reversed, and it makes explicit which errors matter most.",
   "depth": 3,
   "supports": 3
  },
  {
   "id": "markov-decision-process",
   "type": "concept",
   "title": "Markov Decision Process",
   "key_nodes": [],
   "summary": "A sequence of decisions in which each act yields a reward and influences the next state. The future depends on the past only through the current state.",
   "depth": 5,
   "supports": 0
  },
  {
   "id": "mathematical-model",
   "type": "concept",
   "title": "Mathematical Model",
   "key_nodes": [],
   "summary": "A simplified description of a system in mathematical terms, built for a purpose. What it leaves out matters as much as what it includes.",
   "depth": 2,
   "supports": 5
  },
  {
   "id": "mathematics",
   "type": "field",
   "title": "Mathematics",
   "key_nodes": [
    "logic-and-foundations",
    "linear-algebra",
    "analysis",
    "probability-theory",
    "axiomatic-method",
    "linearity",
    "approximation"
   ],
   "summary": "The study of abstract structures and what follows from their definitions. Claims are settled by proof rather than observation, so results are certain relative to their axioms. Here it supplies the language in which probability, statistics and parts of epistemology are stated."
  },
  {
   "id": "matrix",
   "type": "concept",
   "title": "Matrix",
   "key_nodes": [],
   "summary": "A rectangular array of numbers. Once bases are chosen it represents a linear map, and matrix multiplication corresponds to composing maps. It also serves as a plain table of data.",
   "depth": 4,
   "supports": 5
  },
  {
   "id": "maximum-likelihood",
   "type": "method",
   "title": "Maximum Likelihood",
   "key_nodes": [],
   "summary": "Choose the parameter values under which the observed data are most probable. Under regularity conditions the estimates are consistent and asymptotically normal.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "mcmc",
   "type": "method",
   "title": "Markov Chain Monte Carlo",
   "key_nodes": [],
   "summary": "Draw dependent samples from a distribution that is hard to handle directly, by running a random process whose long-run distribution is the target. It made many realistic Bayesian models computable.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "meaning-of-uncertainty",
   "type": "question",
   "title": "What Does Uncertainty Mean?",
   "key_nodes": [],
   "summary": "The rules of probability are widely shared, but what a probability is a probability *of* is disputed: frequencies in the world, or degrees of belief. The answer shapes which statistical statements make sense."
  },
  {
   "id": "measure",
   "type": "concept",
   "title": "Measure",
   "key_nodes": [],
   "summary": "A consistent way of assigning size to sets, with the size of countably many disjoint pieces adding up. Length, area and probability are all measures.",
   "depth": 3,
   "supports": 0
  },
  {
   "id": "minimax",
   "type": "method",
   "title": "Minimax Rule",
   "key_nodes": [],
   "summary": "Choose the act whose worst possible outcome is least bad. It needs no probabilities, at the price of being guided by scenarios that may be very unlikely.",
   "depth": 4,
   "supports": 0
  },
  {
   "id": "modelling-and-simulation",
   "type": "field",
   "title": "Modelling and Simulation",
   "key_nodes": [
    "mathematical-model",
    "differential-equation",
    "numerical-simulation",
    "finite-element-method",
    "verification-and-validation",
    "uncertainty-quantification",
    "monte-carlo",
    "surrogate-model"
   ],
   "summary": "Building mathematical and computational stand-ins for physical systems, and establishing how far they can be trusted."
  },
  {
   "id": "modularity",
   "type": "idea",
   "title": "Modularity",
   "key_nodes": [],
   "summary": "Divide a system into parts that interact only through limited, well-defined interfaces. Each part can then be understood, built and changed largely on its own.",
   "depth": 0,
   "supports": 0
  },
  {
   "id": "monte-carlo",
   "type": "method",
   "title": "Monte Carlo Method",
   "key_nodes": [],
   "summary": "Estimate a quantity by random sampling: draw inputs, compute, and average. The error shrinks like $1/\\sqrt{n}$ when the variance is finite, a rate that does not depend on the number of input variables.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "nash-equilibrium",
   "type": "concept",
   "title": "Nash Equilibrium",
   "key_nodes": [],
   "summary": "A combination of strategies in which no one gains by changing their own alone. Every finite game has one if randomised strategies are allowed, but it need not be good for anyone.",
   "depth": 5,
   "supports": 0
  },
  {
   "id": "normal-distribution",
   "type": "concept",
   "title": "Normal Distribution",
   "key_nodes": [],
   "summary": "The bell-shaped distribution determined by its mean and variance. It appears as the limit of many standardised sums, and it makes many calculations tractable.",
   "depth": 6,
   "supports": 1
  },
  {
   "id": "numerical-simulation",
   "type": "method",
   "title": "Numerical Simulation",
   "key_nodes": [],
   "summary": "Solve a model's equations approximately by computer, to observe behaviour that cannot be derived by hand or tested cheaply. It answers questions about the model, and about reality only as far as the model holds.",
   "depth": 5,
   "supports": 2
  },
  {
   "id": "numpy",
   "type": "tool",
   "title": "NumPy",
   "key_nodes": [],
   "summary": "The standard Python library for numerical arrays, including linear algebra routines. Much of scientific Python builds on it."
  },
  {
   "id": "openmdao",
   "type": "tool",
   "title": "OpenMDAO",
   "key_nodes": [],
   "summary": "An open-source Python framework for optimising designs that combine several coupled disciplines."
  },
  {
   "id": "openturns",
   "type": "tool",
   "title": "OpenTURNS",
   "key_nodes": [],
   "summary": "An open-source library, usable from Python, for treating uncertainties in simulation studies."
  },
  {
   "id": "optimal-control",
   "type": "method",
   "title": "Optimal Control",
   "key_nodes": [],
   "summary": "Choose inputs over time to minimise a total cost, such as tracking error plus energy used, subject to the system's dynamics.",
   "depth": 7,
   "supports": 0
  },
  {
   "id": "optimization",
   "type": "problem",
   "title": "Optimization",
   "key_nodes": [],
   "summary": "Find the input that makes a function as small or as large as possible, possibly under constraints. Many statistical methods amount to choosing an objective and then optimizing it.",
   "depth": 2,
   "supports": 7
  },
  {
   "id": "parameter-estimation",
   "type": "problem",
   "title": "Parameter Estimation",
   "key_nodes": [],
   "summary": "Given data and a model with unknown parameters, find plausible values for them and say how uncertain they are.",
   "depth": 4,
   "supports": 7
  },
  {
   "id": "pareto-optimality",
   "type": "concept",
   "title": "Pareto Optimality",
   "key_nodes": [],
   "summary": "An option is Pareto optimal if no other option improves one aim without worsening another. The set of such options shows which compromises are possible, without saying which to choose.",
   "depth": 4,
   "supports": 0
  },
  {
   "id": "parsimony",
   "type": "idea",
   "title": "Parsimony",
   "key_nodes": [],
   "summary": "Among explanations that fit comparably well, prefer the simpler one. Statistics gives this preference a partial rationale: needless flexibility tends to fit noise. Whether simplicity is also a sign of truth is disputed.",
   "depth": 0,
   "supports": 0
  },
  {
   "id": "pca",
   "type": "method",
   "title": "Principal Component Analysis",
   "key_nodes": [],
   "summary": "Find orthogonal directions along which centred data vary most, and keep the first few. Equivalently, find the subspace with the smallest squared reconstruction error.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "philosophy-of-science",
   "type": "field",
   "title": "Philosophy of Science",
   "key_nodes": [
    "evidence",
    "induction",
    "problem-of-induction",
    "demarcation-problem",
    "falsificationism",
    "bayesian-epistemology",
    "underdetermination",
    "scientific-realism",
    "instrumentalism"
   ],
   "summary": "Epistemology applied to science: how evidence supports theories, what distinguishes science from other pursuits, and whether successful theories should be believed true. It belongs to other parts of philosophy as well, such as metaphysics."
  },
  {
   "id": "pid-control",
   "type": "method",
   "title": "PID Control",
   "key_nodes": [],
   "summary": "Correct a system according to its present error, the accumulated past error and the current rate of change of the error. It is widely used in industry because it needs little knowledge of the system.",
   "depth": 7,
   "supports": 0
  },
  {
   "id": "preference",
   "type": "concept",
   "title": "Preference",
   "key_nodes": [],
   "summary": "A ranking of outcomes or options by a decision maker. It is usually called rational when it is complete and transitive, conditions that real choices do not always meet.",
   "depth": 3,
   "supports": 8
  },
  {
   "id": "probability-space",
   "type": "concept",
   "title": "Probability Space",
   "key_nodes": [],
   "summary": "A set of outcomes, a family of events, and a measure assigning each event a probability, with total 1. Kolmogorov's axioms fix how probabilities behave without saying what they mean.",
   "depth": 1,
   "supports": 44
  },
  {
   "id": "probability-theory",
   "type": "field",
   "title": "Probability Theory",
   "key_nodes": [
    "probability-space",
    "random-variable",
    "conditional-probability",
    "expectation",
    "covariance",
    "bayes-theorem",
    "law-of-large-numbers",
    "central-limit-theorem"
   ],
   "summary": "The mathematics of uncertainty. It reasons forward, from a known random mechanism to the behaviour of its outcomes. Statistics reasons in the opposite direction."
  },
  {
   "id": "problem-of-induction",
   "type": "problem",
   "title": "Problem of Induction",
   "key_nodes": [],
   "summary": "Hume's challenge: any argument that past regularities will continue seems either to assume what it must show or to fail to support it. Inductive practice then lacks a non-circular justification.",
   "depth": 3,
   "supports": 1
  },
  {
   "id": "proof",
   "type": "concept",
   "title": "Proof",
   "key_nodes": [],
   "summary": "A finite chain of valid deductions from axioms or established results to a conclusion. It is the standard of justification specific to mathematics.",
   "depth": 2,
   "supports": 1
  },
  {
   "id": "prototyping",
   "type": "method",
   "title": "Iterative Prototyping",
   "key_nodes": [],
   "summary": "Build a rough version, test it, learn, and revise. It is most valuable when building is cheap compared with the cost of discovering a mistake late.",
   "depth": 2,
   "supports": 0
  },
  {
   "id": "random-variable",
   "type": "concept",
   "title": "Random Variable",
   "key_nodes": [],
   "summary": "A function assigning a number to each outcome of a random experiment. Its distribution records how probability is spread over its values.",
   "depth": 2,
   "supports": 34
  },
  {
   "id": "rationalism",
   "type": "position",
   "title": "Rationalism",
   "key_nodes": [],
   "summary": "Some substantive knowledge comes from reason, independently of experience. Mathematics is its most persuasive example.",
   "depth": 4,
   "supports": 0
  },
  {
   "id": "real-numbers",
   "type": "concept",
   "title": "Real Numbers",
   "key_nodes": [],
   "summary": "The complete ordered field: a number line without gaps. Completeness guarantees that limits which ought to exist actually do.",
   "depth": 1,
   "supports": 41
  },
  {
   "id": "redundancy",
   "type": "method",
   "title": "Redundancy",
   "key_nodes": [],
   "summary": "Provide more components than are strictly needed, so that the system survives the failure of some. The benefit depends on failures being independent, and shared causes often undermine this.",
   "depth": 3,
   "supports": 0
  },
  {
   "id": "regress-problem",
   "type": "problem",
   "title": "Regress Problem",
   "key_nodes": [],
   "summary": "Every reason seems to need a further reason. The chain must continue forever, loop back, or stop somewhere, and none of the three is obviously acceptable.",
   "depth": 3,
   "supports": 2
  },
  {
   "id": "regression",
   "type": "problem",
   "title": "Regression",
   "key_nodes": [],
   "summary": "Describe or predict how a response varies with other variables. It can serve prediction or explanation, and the two goals can call for different models.",
   "depth": 5,
   "supports": 1
  },
  {
   "id": "reliability-engineering",
   "type": "field",
   "title": "Reliability Engineering",
   "key_nodes": [
    "failure-prevention",
    "reliability",
    "risk",
    "safety-factor",
    "redundancy",
    "fault-tree-analysis"
   ],
   "summary": "Understanding how systems fail, how likely this is, and how to prevent or survive it."
  },
  {
   "id": "reliability",
   "type": "concept",
   "title": "Reliability",
   "key_nodes": [],
   "summary": "The probability that a system performs its function, under stated conditions, for a stated time.",
   "depth": 2,
   "supports": 2
  },
  {
   "id": "requirement",
   "type": "concept",
   "title": "Requirements and Constraints",
   "key_nodes": [],
   "summary": "Statements of what a system must do and the limits it must respect. A good requirement can be checked. Many project failures begin with requirements that were wrong or missing.",
   "depth": 0,
   "supports": 8
  },
  {
   "id": "risk-aversion",
   "type": "concept",
   "title": "Risk Aversion",
   "key_nodes": [],
   "summary": "Preferring a certain amount to a gamble with the same expected value. In expected utility theory it corresponds to a concave utility function, for which each extra unit adds less.",
   "depth": 5,
   "supports": 0
  },
  {
   "id": "risk",
   "type": "concept",
   "title": "Risk",
   "key_nodes": [],
   "summary": "What could go wrong, how likely it is, and how bad it would be. Reducing it to probability times consequence is convenient, but treats frequent small losses and rare catastrophes as equivalent.",
   "depth": 4,
   "supports": 0
  },
  {
   "id": "robustness",
   "type": "idea",
   "title": "Robustness",
   "key_nodes": [],
   "summary": "Perform acceptably over a range of conditions, including some that were not foreseen, instead of optimally under one assumed condition.",
   "depth": 0,
   "supports": 0
  },
  {
   "id": "safety-factor",
   "type": "method",
   "title": "Safety Factor",
   "key_nodes": [],
   "summary": "Design for a load larger than the one expected, by a fixed ratio. It is simple and proven in practice, but it covers uncertainty without saying how much uncertainty there is.",
   "depth": 1,
   "supports": 0
  },
  {
   "id": "sampling-distribution",
   "type": "concept",
   "title": "Sampling Distribution",
   "key_nodes": [],
   "summary": "The distribution a statistic would have over repeated samples from the same process. Standard errors are its standard deviations.",
   "depth": 6,
   "supports": 3
  },
  {
   "id": "scientific-realism",
   "type": "position",
   "title": "Scientific Realism",
   "key_nodes": [],
   "summary": "Our best scientific theories are at least approximately true, including what they say about unobservable things. The main argument is that their success would otherwise be hard to explain.",
   "depth": 2,
   "supports": 0
  },
  {
   "id": "scikit-learn",
   "type": "tool",
   "title": "scikit-learn",
   "key_nodes": [],
   "summary": "A Python library offering many statistical learning methods behind one consistent fit/predict interface."
  },
  {
   "id": "set",
   "type": "concept",
   "title": "Set",
   "key_nodes": [],
   "summary": "A collection of objects determined entirely by its members. Most modern mathematics can be encoded in terms of sets, which makes them a common base language.",
   "depth": 0,
   "supports": 83
  },
  {
   "id": "spectral-theorem",
   "type": "result",
   "title": "Spectral Theorem",
   "key_nodes": [],
   "summary": "Every real symmetric matrix has an orthonormal basis of eigenvectors with real eigenvalues, so $A=Q\\Lambda Q^\\top$. In that basis the map is pure independent scaling.",
   "depth": 5,
   "supports": 2
  },
  {
   "id": "stability",
   "type": "concept",
   "title": "Stability",
   "key_nodes": [],
   "summary": "Whether a system returns to, or stays near, an equilibrium after a small disturbance.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "stan",
   "type": "tool",
   "title": "Stan",
   "key_nodes": [],
   "summary": "A probabilistic programming language: the user writes the model, and Stan samples from its posterior, chiefly with Hamiltonian Monte Carlo."
  },
  {
   "id": "statistical-inference",
   "type": "field",
   "title": "Statistical Inference",
   "key_nodes": [
    "statistical-model",
    "parameter-estimation",
    "estimator",
    "likelihood",
    "maximum-likelihood",
    "sampling-distribution",
    "confidence-interval",
    "hypothesis-testing",
    "bayesian-inference"
   ],
   "summary": "Drawing conclusions about an unknown process from a sample, together with a statement of how uncertain those conclusions are."
  },
  {
   "id": "statistical-learning",
   "type": "field",
   "title": "Statistical Learning",
   "key_nodes": [
    "regression",
    "least-squares",
    "generalization",
    "bias-variance-decomposition",
    "cross-validation",
    "dimensionality-reduction",
    "pca",
    "autoencoder"
   ],
   "summary": "Building models from data that are judged mainly by how well they predict or represent new cases, rather than by the truth of their parameters."
  },
  {
   "id": "statistical-model",
   "type": "concept",
   "title": "Statistical Model",
   "key_nodes": [],
   "summary": "A family of probability distributions proposed as candidates for the process that generated the data, often indexed by parameters. Conclusions are conditional on the family being adequate.",
   "depth": 3,
   "supports": 13
  },
  {
   "id": "statistics",
   "type": "field",
   "title": "Statistics",
   "key_nodes": [
    "statistical-inference",
    "statistical-learning",
    "statistical-model",
    "frequentism",
    "bayesianism"
   ],
   "summary": "The discipline of learning from data under uncertainty. It reasons backward, from observed outcomes to the mechanism that may have produced them. It uses mathematics throughout, but its central question, what data entitle us to conclude, is epistemological."
  },
  {
   "id": "strategic-interaction",
   "type": "problem",
   "title": "Strategic Interaction",
   "key_nodes": [],
   "summary": "Choose well when the outcome also depends on others who are choosing too. This is the subject of game theory.",
   "depth": 3,
   "supports": 1
  },
  {
   "id": "surrogate-model",
   "type": "method",
   "title": "Surrogate Model",
   "key_nodes": [],
   "summary": "Fit a cheap approximation to an expensive simulation from a limited number of runs, then use it in place of the original. Gaussian processes and polynomial expansions are common choices.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "svd",
   "type": "result",
   "title": "Singular Value Decomposition",
   "key_nodes": [],
   "summary": "Every real matrix factors as $A=U\\Sigma V^\\top$: rotate or reflect, scale, then rotate or reflect again. Keeping only the largest singular values gives a best low-rank approximation in the least-squares sense.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "tractability",
   "type": "question",
   "title": "Making the Intractable Tractable",
   "key_nodes": [],
   "summary": "Most exact problems are too hard to solve directly. Progress often comes from replacing them with something simpler, while keeping track of what the simplification costs."
  },
  {
   "id": "trade-off",
   "type": "idea",
   "title": "Trade-off",
   "key_nodes": [],
   "summary": "Gains in one respect are paid for in another, so the aim is a good balance, not a maximum of everything. Making the exchange explicit is often the most useful part of an analysis.",
   "depth": 0,
   "supports": 0
  },
  {
   "id": "truth-or-usefulness",
   "type": "question",
   "title": "True, or Merely Useful?",
   "key_nodes": [],
   "summary": "A theory or model may predict well without describing how things really are. Whether success is evidence of truth, and whether truth is needed at all, divides philosophers and shapes how practitioners judge models."
  },
  {
   "id": "truth",
   "type": "concept",
   "title": "Truth",
   "key_nodes": [],
   "summary": "The property a statement has when things are as it says. That is roughly the correspondence view; coherence, pragmatic and deflationary accounts compete with it.",
   "depth": 0,
   "supports": 23
  },
  {
   "id": "ultimate-grounds",
   "type": "question",
   "title": "What Can Everything Else Rest On?",
   "key_nodes": [],
   "summary": "Every claim leans on others. Mathematics meets this as the choice of axioms, epistemology as the search for basic beliefs or an alternative to them. Both must accept something without deriving it."
  },
  {
   "id": "uncertainty-quantification",
   "type": "problem",
   "title": "Uncertainty Quantification",
   "key_nodes": [],
   "summary": "Determine how uncertainty in inputs, parameters and the model itself carries over to predictions. It is common to separate variability that cannot be reduced (aleatory) from ignorance that can (epistemic).",
   "depth": 3,
   "supports": 0
  },
  {
   "id": "underdetermination",
   "type": "problem",
   "title": "Underdetermination",
   "key_nodes": [],
   "summary": "The available evidence may be compatible with several incompatible theories. Relatedly, a failed prediction does not reveal which of the assumptions behind it is at fault.",
   "depth": 2,
   "supports": 0
  },
  {
   "id": "utility",
   "type": "concept",
   "title": "Utility",
   "key_nodes": [],
   "summary": "A numerical representation of preference: better outcomes receive higher numbers. It need not measure happiness or money; it records how options are ranked and, in some theories, how strongly.",
   "depth": 4,
   "supports": 6
  },
  {
   "id": "value-of-information",
   "type": "concept",
   "title": "Value of Information",
   "key_nodes": [],
   "summary": "How much better one expects to do by learning something before choosing. Information that could not change the decision has no value for that decision, however interesting it is.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "vector-space",
   "type": "concept",
   "title": "Vector Space",
   "key_nodes": [],
   "summary": "A set whose elements can be added and scaled under consistent rules. Arrows, lists of numbers, polynomials and functions all qualify, so one theory covers them all.",
   "depth": 2,
   "supports": 10
  },
  {
   "id": "verification-and-validation",
   "type": "method",
   "title": "Verification and Validation",
   "key_nodes": [],
   "summary": "Verification asks whether the equations are solved correctly; validation asks whether they are the right equations for the intended use. A simulation can pass the first and fail the second.",
   "depth": 6,
   "supports": 0
  },
  {
   "id": "von-neumann-morgenstern",
   "type": "result",
   "title": "Von Neumann–Morgenstern Theorem",
   "key_nodes": [],
   "summary": "If preferences over lotteries satisfy completeness, transitivity, continuity and independence, they can be represented by maximising the expectation of some utility function. That function is unique up to scale and origin.",
   "depth": 5,
   "supports": 0
  }
 ],
 "edges": [
  {
   "from": "allais-paradox",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "allais-paradox",
   "type": "requires",
   "to": "expected-utility-theory",
   "strength": "essential",
   "why": "It exhibits choices that the theory rules out."
  },
  {
   "from": "allais-paradox",
   "type": "challenges",
   "to": "expected-utility-theory",
   "why": "It questions the theory as a description of behaviour and, for some, as a norm."
  },
  {
   "from": "allais-paradox",
   "type": "related_to",
   "to": "von-neumann-morgenstern",
   "label": "violates an axiom of",
   "why": "The common responses conflict with independence."
  },
  {
   "from": "analysis",
   "type": "part_of",
   "to": "mathematics",
   "primary": true
  },
  {
   "from": "approximation",
   "type": "part_of",
   "to": "analysis",
   "primary": true
  },
  {
   "from": "approximation",
   "type": "addresses",
   "to": "tractability",
   "why": "It trades exactness for a simpler object with controlled error."
  },
  {
   "from": "autoencoder",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": true
  },
  {
   "from": "autoencoder",
   "type": "requires",
   "to": "gradient-descent",
   "strength": "essential",
   "why": "It is trained by gradient-based optimization."
  },
  {
   "from": "autoencoder",
   "type": "requires",
   "to": "function",
   "strength": "essential",
   "why": "Encoder and decoder are parametrised functions that are composed."
  },
  {
   "from": "autoencoder",
   "type": "requires",
   "to": "pca",
   "strength": "helpful",
   "why": "PCA is the linear reference case that makes the idea intuitive."
  },
  {
   "from": "autoencoder",
   "type": "addresses",
   "to": "dimensionality-reduction",
   "why": "A narrow internal layer forces a compact representation."
  },
  {
   "from": "autoencoder",
   "type": "related_to",
   "to": "pca",
   "label": "generalizes",
   "why": "With linear layers and squared error, an optimal autoencoder spans the PCA subspace, though not necessarily its individual axes."
  },
  {
   "from": "axiomatic-method",
   "type": "part_of",
   "to": "logic-and-foundations",
   "primary": true
  },
  {
   "from": "axiomatic-method",
   "type": "requires",
   "to": "deduction",
   "strength": "essential",
   "why": "Accepting only what follows from axioms presupposes a notion of valid deduction."
  },
  {
   "from": "axiomatic-method",
   "type": "addresses",
   "to": "ultimate-grounds",
   "why": "It answers by stipulation: state the starting points openly and claim only what follows from them."
  },
  {
   "from": "axiomatic-method",
   "type": "related_to",
   "to": "foundationalism",
   "label": "structural analogy",
   "why": "Both rest a body of claims on a base that is not itself derived, though modern axioms are stipulated rather than claimed to be self-evident."
  },
  {
   "from": "bayes-decision-rule",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "bayes-decision-rule",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": false
  },
  {
   "from": "bayes-decision-rule",
   "type": "requires",
   "to": "loss-function",
   "strength": "essential",
   "why": "The rule minimises expected loss."
  },
  {
   "from": "bayes-decision-rule",
   "type": "requires",
   "to": "bayesian-inference",
   "strength": "essential",
   "why": "The expectation is taken over a posterior."
  },
  {
   "from": "bayes-decision-rule",
   "type": "addresses",
   "to": "choice-under-uncertainty",
   "why": "It turns inference into action."
  },
  {
   "from": "bayes-decision-rule",
   "type": "embodies",
   "to": "expected-utility-theory",
   "why": "It is expected utility maximisation written in terms of loss."
  },
  {
   "from": "bayes-theorem",
   "type": "part_of",
   "to": "probability-theory",
   "primary": true
  },
  {
   "from": "bayes-theorem",
   "type": "requires",
   "to": "conditional-probability",
   "strength": "essential",
   "why": "It follows directly from the definition of conditional probability."
  },
  {
   "from": "bayesian-epistemology",
   "type": "part_of",
   "to": "philosophy-of-science",
   "primary": true
  },
  {
   "from": "bayesian-epistemology",
   "type": "requires",
   "to": "bayes-theorem",
   "strength": "essential",
   "why": "The theorem governs how evidence changes degrees of belief."
  },
  {
   "from": "bayesian-epistemology",
   "type": "requires",
   "to": "belief",
   "strength": "essential",
   "why": "It is a theory of rational degrees of belief."
  },
  {
   "from": "bayesian-epistemology",
   "type": "requires",
   "to": "evidence",
   "strength": "essential",
   "why": "It defines confirmation by the effect of evidence."
  },
  {
   "from": "bayesian-epistemology",
   "type": "specializes",
   "to": "bayesianism",
   "why": "It applies the degree-of-belief reading of probability to rational belief in general."
  },
  {
   "from": "bayesian-epistemology",
   "type": "addresses",
   "to": "problem-of-induction",
   "why": "It explains rational updating given priors, though critics reply that the problem moves into the choice of priors."
  },
  {
   "from": "bayesian-epistemology",
   "type": "challenges",
   "to": "falsificationism",
   "why": "It holds that evidence can confirm theories, not only refute them."
  },
  {
   "from": "bayesian-epistemology",
   "type": "related_to",
   "to": "expected-utility-theory",
   "label": "companion theory",
   "why": "One says how strongly to believe, the other how to act on those beliefs."
  },
  {
   "from": "bayesian-inference",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "bayesian-inference",
   "type": "requires",
   "to": "bayes-theorem",
   "strength": "essential",
   "why": "The posterior is obtained from Bayes' theorem."
  },
  {
   "from": "bayesian-inference",
   "type": "requires",
   "to": "likelihood",
   "strength": "essential",
   "why": "The likelihood carries the information in the data."
  },
  {
   "from": "bayesian-inference",
   "type": "addresses",
   "to": "parameter-estimation",
   "why": "The posterior describes which parameter values are plausible."
  },
  {
   "from": "bayesian-inference",
   "type": "embodies",
   "to": "bayesianism",
   "why": "It assigns probabilities to parameters."
  },
  {
   "from": "bayesianism",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "bayesianism",
   "type": "requires",
   "to": "conditional-probability",
   "strength": "essential",
   "why": "Updating is conditioning on what was observed."
  },
  {
   "from": "bayesianism",
   "type": "addresses",
   "to": "meaning-of-uncertainty",
   "why": "Uncertainty is a degree of belief or plausibility."
  },
  {
   "from": "bayesianism",
   "type": "challenges",
   "to": "frequentism",
   "why": "It objects that long-run error rates do not say how plausible a hypothesis is given these data."
  },
  {
   "from": "belief",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "bias-variance-decomposition",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": true
  },
  {
   "from": "bias-variance-decomposition",
   "type": "requires",
   "to": "estimator",
   "strength": "essential",
   "why": "It analyses the error of an estimated quantity."
  },
  {
   "from": "bias-variance-decomposition",
   "type": "requires",
   "to": "covariance",
   "strength": "essential",
   "why": "One of its terms is a variance."
  },
  {
   "from": "bias-variance-decomposition",
   "type": "addresses",
   "to": "generalization",
   "why": "It identifies distinct sources of error on new data."
  },
  {
   "from": "bias-variance-decomposition",
   "type": "embodies",
   "to": "trade-off",
   "why": "Reducing one source of error often raises the other."
  },
  {
   "from": "bootstrap",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "bootstrap",
   "type": "requires",
   "to": "sampling-distribution",
   "strength": "essential",
   "why": "The sampling distribution is what it approximates."
  },
  {
   "from": "bootstrap",
   "type": "addresses",
   "to": "parameter-estimation",
   "why": "It supplies standard errors and intervals for estimates."
  },
  {
   "from": "bootstrap",
   "type": "embodies",
   "to": "approximation",
   "why": "The observed sample stands in for the unknown population."
  },
  {
   "from": "bounded-rationality",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "bounded-rationality",
   "type": "requires",
   "to": "expected-utility-theory",
   "strength": "essential",
   "why": "It is defined by contrast with the ideal of full optimization."
  },
  {
   "from": "bounded-rationality",
   "type": "addresses",
   "to": "choice-under-uncertainty",
   "why": "It proposes workable rules in place of exhaustive optimization."
  },
  {
   "from": "bounded-rationality",
   "type": "challenges",
   "to": "expected-utility-theory",
   "why": "It objects that maximising demands knowledge and computation that no real agent has."
  },
  {
   "from": "bounded-rationality",
   "type": "related_to",
   "to": "tractability",
   "label": "same constraint",
   "why": "Both begin from the fact that exact solutions are often out of reach."
  },
  {
   "from": "central-limit-theorem",
   "type": "part_of",
   "to": "probability-theory",
   "primary": true
  },
  {
   "from": "central-limit-theorem",
   "type": "requires",
   "to": "normal-distribution",
   "strength": "essential",
   "why": "The normal distribution is the limit."
  },
  {
   "from": "central-limit-theorem",
   "type": "requires",
   "to": "covariance",
   "strength": "essential",
   "why": "The theorem needs finite variance, which sets the scale."
  },
  {
   "from": "central-limit-theorem",
   "type": "requires",
   "to": "limit",
   "strength": "essential",
   "why": "It is a statement about convergence in distribution."
  },
  {
   "from": "central-limit-theorem",
   "type": "embodies",
   "to": "approximation",
   "why": "In practice it is used as an approximation for finite samples."
  },
  {
   "from": "choice-under-uncertainty",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "choice-under-uncertainty",
   "type": "requires",
   "to": "decision-problem",
   "strength": "essential",
   "why": "It is a decision problem whose state is unknown."
  },
  {
   "from": "choice-under-uncertainty",
   "type": "requires",
   "to": "probability-space",
   "strength": "helpful",
   "why": "When probabilities are available, they describe the unknown state."
  },
  {
   "from": "choice-under-uncertainty",
   "type": "specializes",
   "to": "acting-before-knowing",
   "why": "It is the question in its general formal version."
  },
  {
   "from": "coherentism",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "coherentism",
   "type": "requires",
   "to": "regress-problem",
   "strength": "essential",
   "why": "It is best understood as a response to the regress."
  },
  {
   "from": "coherentism",
   "type": "addresses",
   "to": "regress-problem",
   "why": "Justification comes from mutual support across the whole system rather than a linear chain."
  },
  {
   "from": "coherentism",
   "type": "challenges",
   "to": "foundationalism",
   "why": "It objects that no belief justifies itself independently of others."
  },
  {
   "from": "conditional-probability",
   "type": "part_of",
   "to": "probability-theory",
   "primary": true
  },
  {
   "from": "conditional-probability",
   "type": "requires",
   "to": "probability-space",
   "strength": "essential",
   "why": "It is a ratio of probabilities of events."
  },
  {
   "from": "confidence-interval",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "confidence-interval",
   "type": "requires",
   "to": "sampling-distribution",
   "strength": "essential",
   "why": "Its coverage is a statement about repeated samples."
  },
  {
   "from": "confidence-interval",
   "type": "addresses",
   "to": "parameter-estimation",
   "why": "It expresses the uncertainty of an estimate."
  },
  {
   "from": "confidence-interval",
   "type": "embodies",
   "to": "frequentism",
   "why": "Its guarantee concerns long-run coverage."
  },
  {
   "from": "confidence-interval",
   "type": "related_to",
   "to": "hypothesis-testing",
   "label": "dual of",
   "why": "A confidence set can be formed from the parameter values that a family of tests does not reject."
  },
  {
   "from": "control-engineering",
   "type": "part_of",
   "to": "engineering",
   "primary": true
  },
  {
   "from": "control-problem",
   "type": "part_of",
   "to": "control-engineering",
   "primary": true
  },
  {
   "from": "control-problem",
   "type": "requires",
   "to": "dynamical-system",
   "strength": "essential",
   "why": "What is controlled is a dynamical system."
  },
  {
   "from": "control-problem",
   "type": "specializes",
   "to": "acting-before-knowing",
   "why": "Inputs are chosen before all disturbances are known."
  },
  {
   "from": "covariance",
   "type": "part_of",
   "to": "probability-theory",
   "primary": true
  },
  {
   "from": "covariance",
   "type": "requires",
   "to": "expectation",
   "strength": "essential",
   "why": "Both are expectations of products of deviations."
  },
  {
   "from": "covariance",
   "type": "requires",
   "to": "matrix",
   "strength": "helpful",
   "why": "With several variables they are arranged as a covariance matrix."
  },
  {
   "from": "covariance",
   "type": "related_to",
   "to": "inner-product",
   "label": "instance of",
   "why": "Covariance acts as an inner product on centred finite-variance variables, once those equal almost surely are identified."
  },
  {
   "from": "cross-validation",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": true
  },
  {
   "from": "cross-validation",
   "type": "requires",
   "to": "generalization",
   "strength": "essential",
   "why": "Performance on new cases is what it estimates."
  },
  {
   "from": "cross-validation",
   "type": "addresses",
   "to": "generalization",
   "why": "It detects overfitting and helps choose between models."
  },
  {
   "from": "cross-validation",
   "type": "addresses",
   "to": "truth-or-usefulness",
   "why": "It judges a model purely by predictive performance, leaving its truth aside."
  },
  {
   "from": "cross-validation",
   "type": "related_to",
   "to": "falsificationism",
   "label": "partial analogy",
   "why": "Both test claims on cases that were not used to construct them."
  },
  {
   "from": "decision-problem",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "decision-problem",
   "type": "requires",
   "to": "function",
   "strength": "essential",
   "why": "An act can be seen as a function from states to outcomes."
  },
  {
   "from": "deduction",
   "type": "part_of",
   "to": "logic-and-foundations",
   "primary": true
  },
  {
   "from": "deduction",
   "type": "part_of",
   "to": "epistemology",
   "primary": false
  },
  {
   "from": "deduction",
   "type": "requires",
   "to": "truth",
   "strength": "essential",
   "why": "Validity is defined as the preservation of truth from premises to conclusion."
  },
  {
   "from": "demarcation-problem",
   "type": "part_of",
   "to": "philosophy-of-science",
   "primary": true
  },
  {
   "from": "demarcation-problem",
   "type": "requires",
   "to": "evidence",
   "strength": "essential",
   "why": "Proposed criteria mostly concern how claims relate to evidence."
  },
  {
   "from": "derivative",
   "type": "part_of",
   "to": "analysis",
   "primary": true
  },
  {
   "from": "derivative",
   "type": "requires",
   "to": "limit",
   "strength": "essential",
   "why": "It is defined as a limit of difference quotients."
  },
  {
   "from": "derivative",
   "type": "requires",
   "to": "linear-map",
   "strength": "helpful",
   "why": "In several variables the derivative is a linear map."
  },
  {
   "from": "derivative",
   "type": "embodies",
   "to": "linearity",
   "why": "It replaces a function locally with a linear one."
  },
  {
   "from": "derivative",
   "type": "embodies",
   "to": "approximation",
   "why": "It is an approximation whose error vanishes faster than the step."
  },
  {
   "from": "design-optimization",
   "type": "part_of",
   "to": "engineering-design",
   "primary": true
  },
  {
   "from": "design-optimization",
   "type": "requires",
   "to": "optimization",
   "strength": "essential",
   "why": "It casts design as an optimization problem."
  },
  {
   "from": "design-optimization",
   "type": "requires",
   "to": "requirement",
   "strength": "essential",
   "why": "Requirements become constraints and objectives."
  },
  {
   "from": "design-optimization",
   "type": "requires",
   "to": "mathematical-model",
   "strength": "essential",
   "why": "Candidate designs are evaluated with a model."
  },
  {
   "from": "design-optimization",
   "type": "requires",
   "to": "pareto-optimality",
   "strength": "helpful",
   "why": "With several objectives, the result is a set of Pareto-optimal designs."
  },
  {
   "from": "design-optimization",
   "type": "addresses",
   "to": "design-problem",
   "why": "It searches a parametrised family of designs."
  },
  {
   "from": "design-optimization",
   "type": "embodies",
   "to": "trade-off",
   "why": "Constraints and competing objectives must be balanced."
  },
  {
   "from": "design-problem",
   "type": "part_of",
   "to": "engineering-design",
   "primary": true
  },
  {
   "from": "design-problem",
   "type": "requires",
   "to": "requirement",
   "strength": "essential",
   "why": "Requirements define what counts as a solution."
  },
  {
   "from": "design-problem",
   "type": "specializes",
   "to": "competing-aims",
   "why": "Requirements such as cost, weight and safety typically pull in different directions."
  },
  {
   "from": "design-problem",
   "type": "specializes",
   "to": "acting-before-knowing",
   "why": "Commitments are made before the behaviour of the artefact is fully known."
  },
  {
   "from": "differential-equation",
   "type": "part_of",
   "to": "analysis",
   "primary": true
  },
  {
   "from": "differential-equation",
   "type": "part_of",
   "to": "modelling-and-simulation",
   "primary": false
  },
  {
   "from": "differential-equation",
   "type": "requires",
   "to": "derivative",
   "strength": "essential",
   "why": "The equation involves derivatives of the unknown function."
  },
  {
   "from": "differential-equation",
   "type": "requires",
   "to": "integral",
   "strength": "helpful",
   "why": "Solving simple cases amounts to integration."
  },
  {
   "from": "dimensionality-reduction",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": true
  },
  {
   "from": "dimensionality-reduction",
   "type": "requires",
   "to": "vector-space",
   "strength": "essential",
   "why": "Data points are treated as vectors in a high-dimensional space."
  },
  {
   "from": "dimensionality-reduction",
   "type": "specializes",
   "to": "tractability",
   "why": "It makes high-dimensional data workable by discarding what matters least."
  },
  {
   "from": "dynamic-programming",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "dynamic-programming",
   "type": "part_of",
   "to": "engineering-design",
   "primary": false
  },
  {
   "from": "dynamic-programming",
   "type": "requires",
   "to": "optimization",
   "strength": "essential",
   "why": "Each stage solves a smaller optimization problem."
  },
  {
   "from": "dynamic-programming",
   "type": "requires",
   "to": "markov-decision-process",
   "strength": "helpful",
   "why": "It is the most common setting in which the method is taught."
  },
  {
   "from": "dynamic-programming",
   "type": "addresses",
   "to": "choice-under-uncertainty",
   "why": "It solves sequential decisions under uncertainty."
  },
  {
   "from": "dynamic-programming",
   "type": "embodies",
   "to": "modularity",
   "why": "It splits one long problem into overlapping smaller ones."
  },
  {
   "from": "dynamical-system",
   "type": "part_of",
   "to": "control-engineering",
   "primary": true
  },
  {
   "from": "dynamical-system",
   "type": "part_of",
   "to": "analysis",
   "primary": false
  },
  {
   "from": "dynamical-system",
   "type": "requires",
   "to": "function",
   "strength": "essential",
   "why": "The rule of evolution is a function of the state."
  },
  {
   "from": "dynamical-system",
   "type": "requires",
   "to": "differential-equation",
   "strength": "essential",
   "why": "In continuous time the rule is a differential equation."
  },
  {
   "from": "eigenvalues",
   "type": "part_of",
   "to": "linear-algebra",
   "primary": true
  },
  {
   "from": "eigenvalues",
   "type": "requires",
   "to": "linear-map",
   "strength": "essential",
   "why": "Eigenvectors are defined by how a linear map acts on them."
  },
  {
   "from": "eigenvalues",
   "type": "requires",
   "to": "matrix",
   "strength": "helpful",
   "why": "They are usually computed from a matrix representation."
  },
  {
   "from": "eigenvalues",
   "type": "related_to",
   "to": "stability",
   "label": "determines",
   "why": "The eigenvalues of a linear system decide whether its deviations grow or die out."
  },
  {
   "from": "empiricism",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "empiricism",
   "type": "requires",
   "to": "knowledge",
   "strength": "essential",
   "why": "It is a claim about the sources of knowledge."
  },
  {
   "from": "empiricism",
   "type": "requires",
   "to": "evidence",
   "strength": "essential",
   "why": "It makes sensory evidence the basis of knowledge."
  },
  {
   "from": "empiricism",
   "type": "addresses",
   "to": "ultimate-grounds",
   "why": "It rests knowledge of the world on experience."
  },
  {
   "from": "empiricism",
   "type": "challenges",
   "to": "rationalism",
   "why": "It denies that reason alone yields substantive knowledge of the world."
  },
  {
   "from": "engineering-design",
   "type": "part_of",
   "to": "engineering",
   "primary": true
  },
  {
   "from": "estimator",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "estimator",
   "type": "requires",
   "to": "parameter-estimation",
   "strength": "essential",
   "why": "It is a rule for guessing an unknown parameter."
  },
  {
   "from": "estimator",
   "type": "requires",
   "to": "expectation",
   "strength": "essential",
   "why": "Bias is defined using the estimator's expectation."
  },
  {
   "from": "estimator",
   "type": "specializes",
   "to": "random-variable",
   "why": "As a function of random data it is itself a random variable."
  },
  {
   "from": "evidence",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "evidence",
   "type": "part_of",
   "to": "philosophy-of-science",
   "primary": false
  },
  {
   "from": "evidence",
   "type": "requires",
   "to": "truth",
   "strength": "essential",
   "why": "Evidence is an indication that something is true or false."
  },
  {
   "from": "expectation",
   "type": "part_of",
   "to": "probability-theory",
   "primary": true
  },
  {
   "from": "expectation",
   "type": "requires",
   "to": "random-variable",
   "strength": "essential",
   "why": "It averages the values of a random variable."
  },
  {
   "from": "expectation",
   "type": "requires",
   "to": "integral",
   "strength": "essential",
   "why": "For continuous variables the average is an integral."
  },
  {
   "from": "expectation",
   "type": "embodies",
   "to": "linearity",
   "why": "$E[aX+bY]=aE[X]+bE[Y]$ whenever the expectations exist."
  },
  {
   "from": "expected-utility-theory",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "expected-utility-theory",
   "type": "requires",
   "to": "utility",
   "strength": "essential",
   "why": "Utilities are what is averaged."
  },
  {
   "from": "expected-utility-theory",
   "type": "requires",
   "to": "expectation",
   "strength": "essential",
   "why": "The average is an expectation."
  },
  {
   "from": "expected-utility-theory",
   "type": "requires",
   "to": "choice-under-uncertainty",
   "strength": "essential",
   "why": "It is a rule for choosing under uncertainty."
  },
  {
   "from": "expected-utility-theory",
   "type": "addresses",
   "to": "choice-under-uncertainty",
   "why": "It ranks acts by their expected utility."
  },
  {
   "from": "expected-utility-theory",
   "type": "challenges",
   "to": "bounded-rationality",
   "why": "It holds that departures from the rule are errors, not an alternative standard of rationality."
  },
  {
   "from": "failure-prevention",
   "type": "part_of",
   "to": "reliability-engineering",
   "primary": true
  },
  {
   "from": "failure-prevention",
   "type": "requires",
   "to": "requirement",
   "strength": "essential",
   "why": "Failure means no longer meeting a requirement."
  },
  {
   "from": "failure-prevention",
   "type": "specializes",
   "to": "acting-before-knowing",
   "why": "Protection must be chosen before the failures it guards against have been observed."
  },
  {
   "from": "failure-prevention",
   "type": "related_to",
   "to": "problem-of-induction",
   "label": "practical case",
   "why": "A record without accidents does not by itself show that the next period will be safe."
  },
  {
   "from": "falsificationism",
   "type": "part_of",
   "to": "philosophy-of-science",
   "primary": true
  },
  {
   "from": "falsificationism",
   "type": "requires",
   "to": "problem-of-induction",
   "strength": "essential",
   "why": "It is designed to do without induction."
  },
  {
   "from": "falsificationism",
   "type": "requires",
   "to": "deduction",
   "strength": "essential",
   "why": "Refutation by a counter-instance is a deductive step."
  },
  {
   "from": "falsificationism",
   "type": "addresses",
   "to": "demarcation-problem",
   "why": "Falsifiability is its criterion for science."
  },
  {
   "from": "falsificationism",
   "type": "addresses",
   "to": "problem-of-induction",
   "why": "It claims that science proceeds without inductive support."
  },
  {
   "from": "fault-tree-analysis",
   "type": "part_of",
   "to": "reliability-engineering",
   "primary": true
  },
  {
   "from": "fault-tree-analysis",
   "type": "requires",
   "to": "reliability",
   "strength": "essential",
   "why": "It evaluates how component failures lead to system failure."
  },
  {
   "from": "fault-tree-analysis",
   "type": "requires",
   "to": "deduction",
   "strength": "essential",
   "why": "Gates express logical relations between events."
  },
  {
   "from": "fault-tree-analysis",
   "type": "addresses",
   "to": "failure-prevention",
   "why": "It reveals critical combinations and single points of failure."
  },
  {
   "from": "fault-tree-analysis",
   "type": "embodies",
   "to": "modularity",
   "why": "A system failure is broken down into simpler events."
  },
  {
   "from": "feedback",
   "type": "part_of",
   "to": "control-engineering",
   "primary": true
  },
  {
   "from": "feedback",
   "type": "addresses",
   "to": "acting-before-knowing",
   "why": "It replaces the need to predict everything with the ability to correct."
  },
  {
   "from": "fenics",
   "type": "part_of",
   "to": "modelling-and-simulation",
   "primary": true
  },
  {
   "from": "fenics",
   "type": "implements",
   "to": "finite-element-method",
   "why": "It assembles and solves finite element systems from a variational formulation."
  },
  {
   "from": "fenics",
   "type": "related_to",
   "to": "differential-equation",
   "label": "solves",
   "why": "It targets partial differential equations."
  },
  {
   "from": "finite-element-method",
   "type": "part_of",
   "to": "modelling-and-simulation",
   "primary": true
  },
  {
   "from": "finite-element-method",
   "type": "requires",
   "to": "differential-equation",
   "strength": "essential",
   "why": "It solves differential equations approximately."
  },
  {
   "from": "finite-element-method",
   "type": "requires",
   "to": "vector-space",
   "strength": "essential",
   "why": "The solution is sought in a finite-dimensional space of functions."
  },
  {
   "from": "finite-element-method",
   "type": "requires",
   "to": "matrix",
   "strength": "essential",
   "why": "Assembly produces a matrix system."
  },
  {
   "from": "finite-element-method",
   "type": "requires",
   "to": "integral",
   "strength": "essential",
   "why": "The equations are usually restated in integral form."
  },
  {
   "from": "finite-element-method",
   "type": "specializes",
   "to": "numerical-simulation",
   "why": "It is one of the main ways to discretise the equations of a model."
  },
  {
   "from": "finite-element-method",
   "type": "embodies",
   "to": "approximation",
   "why": "The error can usually be reduced by refining the mesh."
  },
  {
   "from": "finite-element-method",
   "type": "embodies",
   "to": "modularity",
   "why": "A complicated domain is treated element by element."
  },
  {
   "from": "foundationalism",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "foundationalism",
   "type": "requires",
   "to": "regress-problem",
   "strength": "essential",
   "why": "It is best understood as a response to the regress."
  },
  {
   "from": "foundationalism",
   "type": "addresses",
   "to": "regress-problem",
   "why": "The chain stops at basic beliefs."
  },
  {
   "from": "foundationalism",
   "type": "challenges",
   "to": "coherentism",
   "why": "It objects that a coherent set of beliefs could be detached from reality."
  },
  {
   "from": "frequentism",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "frequentism",
   "type": "requires",
   "to": "probability-space",
   "strength": "essential",
   "why": "It interprets the probabilities the axioms describe."
  },
  {
   "from": "frequentism",
   "type": "addresses",
   "to": "meaning-of-uncertainty",
   "why": "Uncertainty is variation over repeated trials."
  },
  {
   "from": "frequentism",
   "type": "challenges",
   "to": "bayesianism",
   "why": "It objects that prior probabilities bring in elements the data do not support."
  },
  {
   "from": "function",
   "type": "part_of",
   "to": "logic-and-foundations",
   "primary": true
  },
  {
   "from": "function",
   "type": "requires",
   "to": "set",
   "strength": "essential",
   "why": "A function is defined between a domain set and a codomain set."
  },
  {
   "from": "generalization",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": true
  },
  {
   "from": "generalization",
   "type": "requires",
   "to": "statistical-model",
   "strength": "essential",
   "why": "It concerns how a fitted model behaves beyond its data."
  },
  {
   "from": "generalization",
   "type": "specializes",
   "to": "finite-vantage-point",
   "why": "It is the question asked of a model fitted to a limited dataset."
  },
  {
   "from": "generalization",
   "type": "related_to",
   "to": "problem-of-induction",
   "label": "operational counterpart",
   "why": "Both ask what entitles us to go from observed cases to unobserved ones; learning theory answers under assumptions about how data arise."
  },
  {
   "from": "gettier-problem",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "gettier-problem",
   "type": "requires",
   "to": "knowledge",
   "strength": "essential",
   "why": "It is an objection to the justified-true-belief analysis."
  },
  {
   "from": "gettier-problem",
   "type": "specializes",
   "to": "knowledge-or-luck",
   "why": "It shows that being justified and right can still be a matter of luck."
  },
  {
   "from": "gradient-descent",
   "type": "part_of",
   "to": "analysis",
   "primary": true
  },
  {
   "from": "gradient-descent",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": false
  },
  {
   "from": "gradient-descent",
   "type": "requires",
   "to": "derivative",
   "strength": "essential",
   "why": "The step direction is the negative gradient."
  },
  {
   "from": "gradient-descent",
   "type": "requires",
   "to": "optimization",
   "strength": "essential",
   "why": "It is a procedure for minimising an objective."
  },
  {
   "from": "gradient-descent",
   "type": "addresses",
   "to": "optimization",
   "why": "It searches for minima of differentiable functions."
  },
  {
   "from": "gradient-descent",
   "type": "embodies",
   "to": "approximation",
   "why": "Each step trusts a local linear approximation."
  },
  {
   "from": "hypothesis-testing",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "hypothesis-testing",
   "type": "requires",
   "to": "sampling-distribution",
   "strength": "essential",
   "why": "Surprise is judged against the statistic's distribution under the null."
  },
  {
   "from": "hypothesis-testing",
   "type": "addresses",
   "to": "knowledge-or-luck",
   "why": "It asks whether a pattern in data could easily have arisen by chance."
  },
  {
   "from": "hypothesis-testing",
   "type": "embodies",
   "to": "frequentism",
   "why": "It controls error rates over repeated use."
  },
  {
   "from": "hypothesis-testing",
   "type": "related_to",
   "to": "falsificationism",
   "label": "partial analogy",
   "why": "Both put hypotheses at risk of rejection, but tests reject only probabilistically and usually target a null rather than the theory of interest."
  },
  {
   "from": "hypothesis-testing",
   "type": "related_to",
   "to": "loss-function",
   "label": "can be read as",
   "why": "Balancing the two kinds of error is implicitly a decision about their relative costs."
  },
  {
   "from": "incompleteness-theorems",
   "type": "part_of",
   "to": "logic-and-foundations",
   "primary": true
  },
  {
   "from": "incompleteness-theorems",
   "type": "requires",
   "to": "proof",
   "strength": "essential",
   "why": "The theorems concern what formal proofs in a system can reach."
  },
  {
   "from": "incompleteness-theorems",
   "type": "requires",
   "to": "axiomatic-method",
   "strength": "essential",
   "why": "Their subject is axiomatic systems themselves."
  },
  {
   "from": "incompleteness-theorems",
   "type": "requires",
   "to": "truth",
   "strength": "helpful",
   "why": "Distinguishing true from provable is central to the usual interpretation."
  },
  {
   "from": "incompleteness-theorems",
   "type": "addresses",
   "to": "ultimate-grounds",
   "why": "They limit how far a formal system can serve as a complete, self-certifying foundation."
  },
  {
   "from": "incompleteness-theorems",
   "type": "related_to",
   "to": "axiomatic-method",
   "label": "limits",
   "why": "They show that no single such system can settle every arithmetical question."
  },
  {
   "from": "induction",
   "type": "part_of",
   "to": "philosophy-of-science",
   "primary": true
  },
  {
   "from": "induction",
   "type": "requires",
   "to": "evidence",
   "strength": "essential",
   "why": "Observed cases serve as evidence for the generalisation."
  },
  {
   "from": "induction",
   "type": "requires",
   "to": "deduction",
   "strength": "helpful",
   "why": "It is usually introduced by contrast with deduction."
  },
  {
   "from": "inner-product",
   "type": "part_of",
   "to": "linear-algebra",
   "primary": true
  },
  {
   "from": "inner-product",
   "type": "requires",
   "to": "vector-space",
   "strength": "essential",
   "why": "It is defined on pairs of vectors in a vector space."
  },
  {
   "from": "instrumentalism",
   "type": "part_of",
   "to": "philosophy-of-science",
   "primary": true
  },
  {
   "from": "instrumentalism",
   "type": "requires",
   "to": "truth",
   "strength": "essential",
   "why": "It denies that truth is what theories should be judged by."
  },
  {
   "from": "instrumentalism",
   "type": "addresses",
   "to": "truth-or-usefulness",
   "why": "It answers that usefulness is all we need to claim."
  },
  {
   "from": "instrumentalism",
   "type": "challenges",
   "to": "scientific-realism",
   "why": "It points out that successful past theories were later abandoned."
  },
  {
   "from": "instrumentalism",
   "type": "related_to",
   "to": "statistical-learning",
   "label": "kindred attitude",
   "why": "Judging models by prediction rather than truth is a similar stance, though practitioners need not hold it about science generally."
  },
  {
   "from": "integral",
   "type": "part_of",
   "to": "analysis",
   "primary": true
  },
  {
   "from": "integral",
   "type": "requires",
   "to": "limit",
   "strength": "essential",
   "why": "It is a limit of sums over ever finer pieces."
  },
  {
   "from": "justification",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "justification",
   "type": "requires",
   "to": "belief",
   "strength": "essential",
   "why": "Beliefs are what is justified."
  },
  {
   "from": "justification",
   "type": "requires",
   "to": "evidence",
   "strength": "essential",
   "why": "Evidence is a central, though not the only proposed, source of justification."
  },
  {
   "from": "justification",
   "type": "addresses",
   "to": "knowledge-or-luck",
   "why": "It is the traditional answer: good reasons are what a lucky guess lacks."
  },
  {
   "from": "kalman-filter",
   "type": "part_of",
   "to": "control-engineering",
   "primary": true
  },
  {
   "from": "kalman-filter",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": false
  },
  {
   "from": "kalman-filter",
   "type": "requires",
   "to": "dynamical-system",
   "strength": "essential",
   "why": "A model of the dynamics supplies the prediction."
  },
  {
   "from": "kalman-filter",
   "type": "requires",
   "to": "covariance",
   "strength": "essential",
   "why": "Covariances determine the weights."
  },
  {
   "from": "kalman-filter",
   "type": "requires",
   "to": "bayesian-inference",
   "strength": "helpful",
   "why": "This view explains where the update comes from."
  },
  {
   "from": "kalman-filter",
   "type": "specializes",
   "to": "bayesian-inference",
   "why": "For linear systems with Gaussian noise, it computes the exact posterior recursively."
  },
  {
   "from": "kalman-filter",
   "type": "addresses",
   "to": "finite-vantage-point",
   "why": "It infers a hidden state from partial, noisy measurements."
  },
  {
   "from": "kalman-filter",
   "type": "embodies",
   "to": "feedback",
   "why": "The prediction error corrects the next estimate."
  },
  {
   "from": "knowledge",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "knowledge",
   "type": "requires",
   "to": "belief",
   "strength": "essential",
   "why": "On the traditional analysis, knowing something involves believing it."
  },
  {
   "from": "knowledge",
   "type": "requires",
   "to": "truth",
   "strength": "essential",
   "why": "What is false cannot be known."
  },
  {
   "from": "knowledge",
   "type": "requires",
   "to": "justification",
   "strength": "essential",
   "why": "Justification is meant to separate knowledge from lucky true belief."
  },
  {
   "from": "law-of-large-numbers",
   "type": "part_of",
   "to": "probability-theory",
   "primary": true
  },
  {
   "from": "law-of-large-numbers",
   "type": "requires",
   "to": "expectation",
   "strength": "essential",
   "why": "The expectation is what the average converges to."
  },
  {
   "from": "law-of-large-numbers",
   "type": "requires",
   "to": "limit",
   "strength": "essential",
   "why": "The statement is one of convergence."
  },
  {
   "from": "law-of-large-numbers",
   "type": "addresses",
   "to": "finite-vantage-point",
   "why": "It shows when averages of growing samples settle on the true expectation."
  },
  {
   "from": "law-of-large-numbers",
   "type": "related_to",
   "to": "frequentism",
   "label": "motivates",
   "why": "It connects probabilities with long-run frequencies, though it already presupposes probability and so cannot define it."
  },
  {
   "from": "law-of-large-numbers",
   "type": "related_to",
   "to": "induction",
   "label": "formal counterpart",
   "why": "It licenses generalising from samples, but only once a stable random mechanism is assumed."
  },
  {
   "from": "least-squares",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": true
  },
  {
   "from": "least-squares",
   "type": "part_of",
   "to": "linear-algebra",
   "primary": false
  },
  {
   "from": "least-squares",
   "type": "requires",
   "to": "inner-product",
   "strength": "essential",
   "why": "The solution is an orthogonal projection."
  },
  {
   "from": "least-squares",
   "type": "requires",
   "to": "matrix",
   "strength": "essential",
   "why": "The problem and its solution are expressed with matrices."
  },
  {
   "from": "least-squares",
   "type": "requires",
   "to": "optimization",
   "strength": "essential",
   "why": "It minimises a squared-error objective."
  },
  {
   "from": "least-squares",
   "type": "addresses",
   "to": "regression",
   "why": "It is the standard way to fit a linear regression."
  },
  {
   "from": "least-squares",
   "type": "embodies",
   "to": "linearity",
   "why": "In its basic form the model is linear in its coefficients."
  },
  {
   "from": "least-squares",
   "type": "related_to",
   "to": "maximum-likelihood",
   "label": "coincides with",
   "why": "The two agree when errors are independent and normal with constant variance."
  },
  {
   "from": "likelihood",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "likelihood",
   "type": "requires",
   "to": "statistical-model",
   "strength": "essential",
   "why": "It is computed from the model's distributions."
  },
  {
   "from": "likelihood",
   "type": "related_to",
   "to": "evidence",
   "label": "quantifies",
   "why": "Likelihood ratios are a common measure of how strongly data favour one hypothesis over another."
  },
  {
   "from": "limit",
   "type": "part_of",
   "to": "analysis",
   "primary": true
  },
  {
   "from": "limit",
   "type": "requires",
   "to": "real-numbers",
   "strength": "essential",
   "why": "Closeness is measured with real numbers, whose completeness supplies the limits."
  },
  {
   "from": "limit",
   "type": "requires",
   "to": "function",
   "strength": "essential",
   "why": "Limits are taken of functions and sequences."
  },
  {
   "from": "limit",
   "type": "embodies",
   "to": "approximation",
   "why": "Its definition states that the error can be made arbitrarily small."
  },
  {
   "from": "linear-algebra",
   "type": "part_of",
   "to": "mathematics",
   "primary": true
  },
  {
   "from": "linear-map",
   "type": "part_of",
   "to": "linear-algebra",
   "primary": true
  },
  {
   "from": "linear-map",
   "type": "requires",
   "to": "vector-space",
   "strength": "essential",
   "why": "Its domain and codomain are vector spaces."
  },
  {
   "from": "linear-map",
   "type": "specializes",
   "to": "function",
   "why": "It is a function that preserves addition and scaling."
  },
  {
   "from": "linear-map",
   "type": "embodies",
   "to": "linearity",
   "why": "Its defining equation is linearity itself."
  },
  {
   "from": "linearity",
   "type": "part_of",
   "to": "linear-algebra",
   "primary": true
  },
  {
   "from": "linearity",
   "type": "addresses",
   "to": "tractability",
   "why": "It lets a problem be split into parts that are solved separately and added back."
  },
  {
   "from": "logic-and-foundations",
   "type": "part_of",
   "to": "mathematics",
   "primary": true
  },
  {
   "from": "loss-function",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "loss-function",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": false
  },
  {
   "from": "loss-function",
   "type": "requires",
   "to": "decision-problem",
   "strength": "essential",
   "why": "It assigns a cost to each combination of act and state."
  },
  {
   "from": "loss-function",
   "type": "related_to",
   "to": "utility",
   "label": "negative of",
   "why": "Minimising expected loss and maximising expected utility are the same rule."
  },
  {
   "from": "markov-decision-process",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "markov-decision-process",
   "type": "requires",
   "to": "decision-problem",
   "strength": "essential",
   "why": "It chains decision problems over time."
  },
  {
   "from": "markov-decision-process",
   "type": "requires",
   "to": "conditional-probability",
   "strength": "essential",
   "why": "Transitions are probabilities conditional on state and act."
  },
  {
   "from": "markov-decision-process",
   "type": "requires",
   "to": "expectation",
   "strength": "essential",
   "why": "The aim is to maximise expected cumulative reward."
  },
  {
   "from": "mathematical-model",
   "type": "part_of",
   "to": "modelling-and-simulation",
   "primary": true
  },
  {
   "from": "mathematical-model",
   "type": "requires",
   "to": "function",
   "strength": "essential",
   "why": "A model relates inputs to outputs or states."
  },
  {
   "from": "mathematical-model",
   "type": "embodies",
   "to": "approximation",
   "why": "It deliberately simplifies the system it describes."
  },
  {
   "from": "mathematical-model",
   "type": "related_to",
   "to": "truth-or-usefulness",
   "label": "raises",
   "why": "A model known to be false in detail can still be the right one to use."
  },
  {
   "from": "mathematical-model",
   "type": "related_to",
   "to": "statistical-model",
   "label": "counterpart",
   "why": "One usually starts from mechanisms, the other from patterns in data; many models combine both."
  },
  {
   "from": "matrix",
   "type": "part_of",
   "to": "linear-algebra",
   "primary": true
  },
  {
   "from": "matrix",
   "type": "requires",
   "to": "linear-map",
   "strength": "essential",
   "why": "The rules of matrix multiplication make sense as composition of linear maps."
  },
  {
   "from": "maximum-likelihood",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "maximum-likelihood",
   "type": "requires",
   "to": "likelihood",
   "strength": "essential",
   "why": "It maximises the likelihood function."
  },
  {
   "from": "maximum-likelihood",
   "type": "requires",
   "to": "estimator",
   "strength": "essential",
   "why": "It produces an estimator."
  },
  {
   "from": "maximum-likelihood",
   "type": "requires",
   "to": "optimization",
   "strength": "essential",
   "why": "Finding the maximum is an optimization problem."
  },
  {
   "from": "maximum-likelihood",
   "type": "addresses",
   "to": "parameter-estimation",
   "why": "It gives a general recipe for point estimates."
  },
  {
   "from": "mcmc",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "mcmc",
   "type": "requires",
   "to": "bayesian-inference",
   "strength": "helpful",
   "why": "Sampling posteriors is its most common use in statistics."
  },
  {
   "from": "mcmc",
   "type": "requires",
   "to": "law-of-large-numbers",
   "strength": "essential",
   "why": "Averages over the chain converge by an analogous law for Markov chains."
  },
  {
   "from": "mcmc",
   "type": "specializes",
   "to": "monte-carlo",
   "why": "It is Monte Carlo in which the draws come from a Markov chain and are therefore dependent."
  },
  {
   "from": "mcmc",
   "type": "embodies",
   "to": "approximation",
   "why": "A finite sample stands in for the exact distribution."
  },
  {
   "from": "mcmc",
   "type": "related_to",
   "to": "bayesian-inference",
   "label": "makes practical",
   "why": "It avoids computing the normalising constant of the posterior."
  },
  {
   "from": "measure",
   "type": "part_of",
   "to": "analysis",
   "primary": true
  },
  {
   "from": "measure",
   "type": "requires",
   "to": "set",
   "strength": "essential",
   "why": "A measure assigns numbers to a family of sets."
  },
  {
   "from": "measure",
   "type": "requires",
   "to": "limit",
   "strength": "essential",
   "why": "Countable additivity involves infinite sums."
  },
  {
   "from": "minimax",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "minimax",
   "type": "requires",
   "to": "loss-function",
   "strength": "essential",
   "why": "It compares acts by their maximum loss."
  },
  {
   "from": "minimax",
   "type": "addresses",
   "to": "choice-under-uncertainty",
   "why": "It gives a rule when no probabilities are trusted."
  },
  {
   "from": "minimax",
   "type": "embodies",
   "to": "robustness",
   "why": "It guarantees a level of performance across all the states considered."
  },
  {
   "from": "modelling-and-simulation",
   "type": "part_of",
   "to": "engineering",
   "primary": true
  },
  {
   "from": "modularity",
   "type": "part_of",
   "to": "engineering-design",
   "primary": true
  },
  {
   "from": "modularity",
   "type": "addresses",
   "to": "tractability",
   "why": "It replaces one large problem with several smaller, nearly independent ones."
  },
  {
   "from": "modularity",
   "type": "related_to",
   "to": "linearity",
   "label": "kindred idea",
   "why": "Both let a whole be handled through its parts; linearity does so exactly, modularity by design."
  },
  {
   "from": "monte-carlo",
   "type": "part_of",
   "to": "modelling-and-simulation",
   "primary": true
  },
  {
   "from": "monte-carlo",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": false
  },
  {
   "from": "monte-carlo",
   "type": "requires",
   "to": "random-variable",
   "strength": "essential",
   "why": "Inputs are drawn at random."
  },
  {
   "from": "monte-carlo",
   "type": "requires",
   "to": "law-of-large-numbers",
   "strength": "essential",
   "why": "Averages of independent draws converge to the expectation."
  },
  {
   "from": "monte-carlo",
   "type": "requires",
   "to": "central-limit-theorem",
   "strength": "helpful",
   "why": "It gives the size of the sampling error."
  },
  {
   "from": "monte-carlo",
   "type": "addresses",
   "to": "uncertainty-quantification",
   "why": "It propagates input uncertainty through any model that can be run."
  },
  {
   "from": "monte-carlo",
   "type": "embodies",
   "to": "approximation",
   "why": "A finite sample replaces an exact integral."
  },
  {
   "from": "nash-equilibrium",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "nash-equilibrium",
   "type": "requires",
   "to": "strategic-interaction",
   "strength": "essential",
   "why": "It describes stable outcomes of interacting choices."
  },
  {
   "from": "nash-equilibrium",
   "type": "requires",
   "to": "expectation",
   "strength": "essential",
   "why": "Randomised strategies are judged by expected payoff."
  },
  {
   "from": "nash-equilibrium",
   "type": "addresses",
   "to": "strategic-interaction",
   "why": "It is the central solution concept of game theory."
  },
  {
   "from": "nash-equilibrium",
   "type": "related_to",
   "to": "minimax",
   "label": "coincides with",
   "why": "In finite two-player zero-sum games, equilibrium strategies are exactly the optimal minimax and maximin ones."
  },
  {
   "from": "normal-distribution",
   "type": "part_of",
   "to": "probability-theory",
   "primary": true
  },
  {
   "from": "normal-distribution",
   "type": "requires",
   "to": "random-variable",
   "strength": "essential",
   "why": "It is the distribution of a random variable."
  },
  {
   "from": "normal-distribution",
   "type": "requires",
   "to": "covariance",
   "strength": "essential",
   "why": "Its parameters are a mean and a variance or covariance matrix."
  },
  {
   "from": "numerical-simulation",
   "type": "part_of",
   "to": "modelling-and-simulation",
   "primary": true
  },
  {
   "from": "numerical-simulation",
   "type": "requires",
   "to": "mathematical-model",
   "strength": "essential",
   "why": "A simulation computes the consequences of a model."
  },
  {
   "from": "numerical-simulation",
   "type": "requires",
   "to": "differential-equation",
   "strength": "essential",
   "why": "Many engineering simulations solve differential equations."
  },
  {
   "from": "numerical-simulation",
   "type": "addresses",
   "to": "tractability",
   "why": "It replaces unavailable exact solutions with computed ones."
  },
  {
   "from": "numerical-simulation",
   "type": "embodies",
   "to": "approximation",
   "why": "Continuous equations are replaced by finite computations."
  },
  {
   "from": "numpy",
   "type": "part_of",
   "to": "linear-algebra",
   "primary": true
  },
  {
   "from": "numpy",
   "type": "implements",
   "to": "least-squares",
   "why": "Through `numpy.linalg.lstsq`."
  },
  {
   "from": "numpy",
   "type": "related_to",
   "to": "svd",
   "label": "computes",
   "why": "Through `numpy.linalg.svd`."
  },
  {
   "from": "openmdao",
   "type": "part_of",
   "to": "engineering-design",
   "primary": true
  },
  {
   "from": "openmdao",
   "type": "implements",
   "to": "design-optimization",
   "why": "It connects models and drives gradient-based and other optimisers."
  },
  {
   "from": "openmdao",
   "type": "related_to",
   "to": "modularity",
   "label": "built around",
   "why": "A problem is assembled from separate components."
  },
  {
   "from": "openturns",
   "type": "part_of",
   "to": "modelling-and-simulation",
   "primary": true
  },
  {
   "from": "openturns",
   "type": "part_of",
   "to": "reliability-engineering",
   "primary": false
  },
  {
   "from": "openturns",
   "type": "implements",
   "to": "monte-carlo",
   "why": "It estimates probabilities and moments by simulation."
  },
  {
   "from": "openturns",
   "type": "implements",
   "to": "surrogate-model",
   "why": "It provides polynomial chaos expansions and Gaussian process models."
  },
  {
   "from": "optimal-control",
   "type": "part_of",
   "to": "control-engineering",
   "primary": true
  },
  {
   "from": "optimal-control",
   "type": "requires",
   "to": "control-problem",
   "strength": "essential",
   "why": "It is a control problem with an explicit cost."
  },
  {
   "from": "optimal-control",
   "type": "requires",
   "to": "optimization",
   "strength": "essential",
   "why": "It minimises a cost over possible inputs."
  },
  {
   "from": "optimal-control",
   "type": "requires",
   "to": "dynamic-programming",
   "strength": "helpful",
   "why": "Dynamic programming is one of its two classical approaches."
  },
  {
   "from": "optimal-control",
   "type": "addresses",
   "to": "control-problem",
   "why": "It selects the best input according to the stated cost."
  },
  {
   "from": "optimal-control",
   "type": "embodies",
   "to": "trade-off",
   "why": "The cost weighs performance against effort."
  },
  {
   "from": "optimal-control",
   "type": "related_to",
   "to": "markov-decision-process",
   "label": "same structure",
   "why": "Both optimise a sequence of actions acting on an evolving state."
  },
  {
   "from": "optimization",
   "type": "part_of",
   "to": "analysis",
   "primary": true
  },
  {
   "from": "optimization",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": false
  },
  {
   "from": "optimization",
   "type": "requires",
   "to": "function",
   "strength": "essential",
   "why": "The objective being optimized is a function."
  },
  {
   "from": "optimization",
   "type": "related_to",
   "to": "tractability",
   "label": "recurring form",
   "why": "Many hard questions are made workable by restating them as optimization problems."
  },
  {
   "from": "optimization",
   "type": "related_to",
   "to": "decision-problem",
   "label": "shared form",
   "why": "Choosing the best act becomes optimization once every act has a single score."
  },
  {
   "from": "parameter-estimation",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "parameter-estimation",
   "type": "requires",
   "to": "statistical-model",
   "strength": "essential",
   "why": "The parameters are those of a model."
  },
  {
   "from": "parameter-estimation",
   "type": "specializes",
   "to": "finite-vantage-point",
   "why": "It is the question asked of a population known only through a sample."
  },
  {
   "from": "pareto-optimality",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "pareto-optimality",
   "type": "part_of",
   "to": "engineering-design",
   "primary": false
  },
  {
   "from": "pareto-optimality",
   "type": "requires",
   "to": "preference",
   "strength": "essential",
   "why": "It compares options according to several rankings at once."
  },
  {
   "from": "pareto-optimality",
   "type": "addresses",
   "to": "competing-aims",
   "why": "It rules out wasteful options before any weighing of aims."
  },
  {
   "from": "pareto-optimality",
   "type": "embodies",
   "to": "trade-off",
   "why": "It makes the cost of each improvement visible."
  },
  {
   "from": "parsimony",
   "type": "part_of",
   "to": "philosophy-of-science",
   "primary": true
  },
  {
   "from": "parsimony",
   "type": "part_of",
   "to": "statistics",
   "primary": false
  },
  {
   "from": "parsimony",
   "type": "addresses",
   "to": "finite-vantage-point",
   "why": "It offers a rule for choosing among explanations that limited data cannot separate."
  },
  {
   "from": "parsimony",
   "type": "related_to",
   "to": "bias-variance-decomposition",
   "label": "partial rationale",
   "why": "The variance cost of flexible models gives a predictive reason to favour simplicity in some settings."
  },
  {
   "from": "pca",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": true
  },
  {
   "from": "pca",
   "type": "requires",
   "to": "covariance",
   "strength": "essential",
   "why": "The directions are eigenvectors of the covariance matrix."
  },
  {
   "from": "pca",
   "type": "requires",
   "to": "spectral-theorem",
   "strength": "essential",
   "why": "It guarantees that those directions exist and are orthogonal."
  },
  {
   "from": "pca",
   "type": "requires",
   "to": "svd",
   "strength": "helpful",
   "why": "In practice it is usually computed by an SVD of the centred data."
  },
  {
   "from": "pca",
   "type": "addresses",
   "to": "dimensionality-reduction",
   "why": "It keeps the directions of greatest variance."
  },
  {
   "from": "pca",
   "type": "embodies",
   "to": "linearity",
   "why": "It only considers linear projections."
  },
  {
   "from": "philosophy-of-science",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "pid-control",
   "type": "part_of",
   "to": "control-engineering",
   "primary": true
  },
  {
   "from": "pid-control",
   "type": "requires",
   "to": "control-problem",
   "strength": "essential",
   "why": "It is a solution to a control problem."
  },
  {
   "from": "pid-control",
   "type": "requires",
   "to": "derivative",
   "strength": "essential",
   "why": "One term uses the rate of change of the error."
  },
  {
   "from": "pid-control",
   "type": "requires",
   "to": "integral",
   "strength": "essential",
   "why": "One term uses the accumulated error."
  },
  {
   "from": "pid-control",
   "type": "addresses",
   "to": "control-problem",
   "why": "It drives the error towards zero."
  },
  {
   "from": "pid-control",
   "type": "embodies",
   "to": "feedback",
   "why": "It acts on the measured error."
  },
  {
   "from": "preference",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "preference",
   "type": "requires",
   "to": "decision-problem",
   "strength": "essential",
   "why": "Preferences rank the options and outcomes of a decision."
  },
  {
   "from": "probability-space",
   "type": "part_of",
   "to": "probability-theory",
   "primary": true
  },
  {
   "from": "probability-space",
   "type": "requires",
   "to": "set",
   "strength": "essential",
   "why": "Outcomes and events are sets."
  },
  {
   "from": "probability-space",
   "type": "addresses",
   "to": "meaning-of-uncertainty",
   "why": "It fixes how probabilities must behave while staying silent on what they mean."
  },
  {
   "from": "probability-space",
   "type": "embodies",
   "to": "axiomatic-method",
   "why": "Kolmogorov's formulation derives probability from a few axioms."
  },
  {
   "from": "probability-space",
   "type": "related_to",
   "to": "measure",
   "label": "formal foundation",
   "why": "A probability is a measure of total mass 1, though the discrete case can be learned without measure theory."
  },
  {
   "from": "probability-space",
   "type": "related_to",
   "to": "frequentism",
   "label": "interpreted by",
   "why": "The axioms are neutral; frequentism is one account of what the numbers mean."
  },
  {
   "from": "probability-space",
   "type": "related_to",
   "to": "bayesianism",
   "label": "interpreted by",
   "why": "The axioms are neutral; Bayesianism is another account of what the numbers mean."
  },
  {
   "from": "probability-theory",
   "type": "part_of",
   "to": "mathematics",
   "primary": true
  },
  {
   "from": "problem-of-induction",
   "type": "part_of",
   "to": "philosophy-of-science",
   "primary": true
  },
  {
   "from": "problem-of-induction",
   "type": "requires",
   "to": "induction",
   "strength": "essential",
   "why": "It questions the justification of inductive inference."
  },
  {
   "from": "problem-of-induction",
   "type": "requires",
   "to": "justification",
   "strength": "essential",
   "why": "What is missing is a justification."
  },
  {
   "from": "problem-of-induction",
   "type": "specializes",
   "to": "finite-vantage-point",
   "why": "It is the question in its most general philosophical form: why trust the observed as a guide to the unobserved?"
  },
  {
   "from": "problem-of-induction",
   "type": "challenges",
   "to": "empiricism",
   "why": "If knowledge comes from experience, our beliefs about the unobserved need a warrant that experience alone seems not to give."
  },
  {
   "from": "proof",
   "type": "part_of",
   "to": "logic-and-foundations",
   "primary": true
  },
  {
   "from": "proof",
   "type": "requires",
   "to": "deduction",
   "strength": "essential",
   "why": "Each step of a proof must be a valid deduction."
  },
  {
   "from": "proof",
   "type": "embodies",
   "to": "axiomatic-method",
   "why": "A proof establishes its conclusion relative to explicit starting assumptions."
  },
  {
   "from": "proof",
   "type": "related_to",
   "to": "justification",
   "label": "domain-specific form",
   "why": "Proof is the form that justification takes in mathematics."
  },
  {
   "from": "prototyping",
   "type": "part_of",
   "to": "engineering-design",
   "primary": true
  },
  {
   "from": "prototyping",
   "type": "requires",
   "to": "design-problem",
   "strength": "essential",
   "why": "It is a way of working through a design problem."
  },
  {
   "from": "prototyping",
   "type": "addresses",
   "to": "design-problem",
   "why": "It reveals flaws and missing requirements early."
  },
  {
   "from": "prototyping",
   "type": "embodies",
   "to": "feedback",
   "why": "Each test result shapes the next version."
  },
  {
   "from": "prototyping",
   "type": "related_to",
   "to": "falsificationism",
   "label": "partial analogy",
   "why": "A prototype exposes a design idea to possible failure, though the aim is a working artefact, not a true theory."
  },
  {
   "from": "random-variable",
   "type": "part_of",
   "to": "probability-theory",
   "primary": true
  },
  {
   "from": "random-variable",
   "type": "requires",
   "to": "probability-space",
   "strength": "essential",
   "why": "It is defined on the outcomes of a probability space."
  },
  {
   "from": "random-variable",
   "type": "specializes",
   "to": "function",
   "why": "Formally it is a measurable function on outcomes."
  },
  {
   "from": "rationalism",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "rationalism",
   "type": "requires",
   "to": "knowledge",
   "strength": "essential",
   "why": "It is a claim about the sources of knowledge."
  },
  {
   "from": "rationalism",
   "type": "addresses",
   "to": "ultimate-grounds",
   "why": "It rests some knowledge on reason."
  },
  {
   "from": "rationalism",
   "type": "challenges",
   "to": "empiricism",
   "why": "It argues that experience alone cannot account for necessary truths."
  },
  {
   "from": "rationalism",
   "type": "related_to",
   "to": "proof",
   "label": "cites as example",
   "why": "Proof appears to give knowledge without observation."
  },
  {
   "from": "real-numbers",
   "type": "part_of",
   "to": "analysis",
   "primary": true
  },
  {
   "from": "real-numbers",
   "type": "requires",
   "to": "set",
   "strength": "essential",
   "why": "The reals are built as, or axiomatised on, a set."
  },
  {
   "from": "redundancy",
   "type": "part_of",
   "to": "reliability-engineering",
   "primary": true
  },
  {
   "from": "redundancy",
   "type": "requires",
   "to": "reliability",
   "strength": "essential",
   "why": "It aims to raise system reliability."
  },
  {
   "from": "redundancy",
   "type": "requires",
   "to": "conditional-probability",
   "strength": "essential",
   "why": "Its benefit depends on whether failures are independent."
  },
  {
   "from": "redundancy",
   "type": "addresses",
   "to": "failure-prevention",
   "why": "A single component failure no longer stops the system."
  },
  {
   "from": "redundancy",
   "type": "embodies",
   "to": "robustness",
   "why": "The system tolerates the loss of a part."
  },
  {
   "from": "regress-problem",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "regress-problem",
   "type": "requires",
   "to": "justification",
   "strength": "essential",
   "why": "The regress is a regress of justifications."
  },
  {
   "from": "regress-problem",
   "type": "specializes",
   "to": "ultimate-grounds",
   "why": "It is the question asked of reasons for belief."
  },
  {
   "from": "regression",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": true
  },
  {
   "from": "regression",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": false
  },
  {
   "from": "regression",
   "type": "requires",
   "to": "function",
   "strength": "essential",
   "why": "The target is a function from predictors to a typical response."
  },
  {
   "from": "regression",
   "type": "requires",
   "to": "expectation",
   "strength": "essential",
   "why": "The most common target is the conditional expectation of the response."
  },
  {
   "from": "regression",
   "type": "related_to",
   "to": "loss-function",
   "label": "shaped by",
   "why": "The choice of loss decides the target: squared loss leads to the conditional mean, absolute loss to the conditional median."
  },
  {
   "from": "reliability-engineering",
   "type": "part_of",
   "to": "engineering",
   "primary": true
  },
  {
   "from": "reliability",
   "type": "part_of",
   "to": "reliability-engineering",
   "primary": true
  },
  {
   "from": "reliability",
   "type": "requires",
   "to": "probability-space",
   "strength": "essential",
   "why": "It is a probability."
  },
  {
   "from": "reliability",
   "type": "requires",
   "to": "requirement",
   "strength": "essential",
   "why": "Performing the function means meeting stated requirements."
  },
  {
   "from": "requirement",
   "type": "part_of",
   "to": "engineering-design",
   "primary": true
  },
  {
   "from": "risk-aversion",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "risk-aversion",
   "type": "requires",
   "to": "utility",
   "strength": "essential",
   "why": "It is a property of the shape of the utility function."
  },
  {
   "from": "risk-aversion",
   "type": "requires",
   "to": "expectation",
   "strength": "essential",
   "why": "The comparison is with the gamble's expected value."
  },
  {
   "from": "risk",
   "type": "part_of",
   "to": "reliability-engineering",
   "primary": true
  },
  {
   "from": "risk",
   "type": "part_of",
   "to": "decision-theory",
   "primary": false
  },
  {
   "from": "risk",
   "type": "requires",
   "to": "probability-space",
   "strength": "essential",
   "why": "One component of risk is likelihood."
  },
  {
   "from": "risk",
   "type": "requires",
   "to": "loss-function",
   "strength": "essential",
   "why": "The other component is the severity of the consequences."
  },
  {
   "from": "risk",
   "type": "requires",
   "to": "expectation",
   "strength": "helpful",
   "why": "The common summary, probability times consequence, is an expected loss."
  },
  {
   "from": "risk",
   "type": "related_to",
   "to": "risk-aversion",
   "label": "motivates",
   "why": "Treating rare catastrophes as worse than their expected loss reflects a form of risk aversion."
  },
  {
   "from": "robustness",
   "type": "part_of",
   "to": "engineering-design",
   "primary": true
  },
  {
   "from": "robustness",
   "type": "part_of",
   "to": "decision-theory",
   "primary": false
  },
  {
   "from": "robustness",
   "type": "addresses",
   "to": "acting-before-knowing",
   "why": "It accepts some loss of performance in exchange for less dependence on being right."
  },
  {
   "from": "robustness",
   "type": "related_to",
   "to": "trade-off",
   "label": "usually involves",
   "why": "Robustness is often bought with nominal performance or cost."
  },
  {
   "from": "safety-factor",
   "type": "part_of",
   "to": "engineering-design",
   "primary": true
  },
  {
   "from": "safety-factor",
   "type": "part_of",
   "to": "reliability-engineering",
   "primary": false
  },
  {
   "from": "safety-factor",
   "type": "requires",
   "to": "requirement",
   "strength": "essential",
   "why": "It adds a margin to a required capacity."
  },
  {
   "from": "safety-factor",
   "type": "addresses",
   "to": "failure-prevention",
   "why": "The margin absorbs unknown loads, materials and modelling errors."
  },
  {
   "from": "safety-factor",
   "type": "embodies",
   "to": "robustness",
   "why": "It protects against errors that have not been identified individually."
  },
  {
   "from": "safety-factor",
   "type": "related_to",
   "to": "uncertainty-quantification",
   "label": "implicit alternative to",
   "why": "Probabilistic design replaces a fixed margin with an explicit account of uncertainty."
  },
  {
   "from": "sampling-distribution",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "sampling-distribution",
   "type": "requires",
   "to": "estimator",
   "strength": "essential",
   "why": "It describes how an estimator, or any statistic, varies between samples."
  },
  {
   "from": "sampling-distribution",
   "type": "requires",
   "to": "central-limit-theorem",
   "strength": "helpful",
   "why": "The theorem often supplies its approximate shape."
  },
  {
   "from": "sampling-distribution",
   "type": "embodies",
   "to": "frequentism",
   "why": "It describes behaviour over hypothetical repetitions."
  },
  {
   "from": "scientific-realism",
   "type": "part_of",
   "to": "philosophy-of-science",
   "primary": true
  },
  {
   "from": "scientific-realism",
   "type": "requires",
   "to": "truth",
   "strength": "essential",
   "why": "It claims that theories are approximately true."
  },
  {
   "from": "scientific-realism",
   "type": "requires",
   "to": "evidence",
   "strength": "essential",
   "why": "It holds that evidence can support claims about unobservables."
  },
  {
   "from": "scientific-realism",
   "type": "addresses",
   "to": "truth-or-usefulness",
   "why": "It answers that our best theories are at least approximately true."
  },
  {
   "from": "scientific-realism",
   "type": "challenges",
   "to": "instrumentalism",
   "why": "It argues that predictive success would be surprising if theories were not roughly true."
  },
  {
   "from": "scikit-learn",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": true
  },
  {
   "from": "scikit-learn",
   "type": "implements",
   "to": "pca",
   "why": "Through `sklearn.decomposition.PCA`."
  },
  {
   "from": "scikit-learn",
   "type": "implements",
   "to": "least-squares",
   "why": "Through `sklearn.linear_model.LinearRegression`."
  },
  {
   "from": "scikit-learn",
   "type": "implements",
   "to": "cross-validation",
   "why": "Through `sklearn.model_selection`."
  },
  {
   "from": "set",
   "type": "part_of",
   "to": "logic-and-foundations",
   "primary": true
  },
  {
   "from": "spectral-theorem",
   "type": "part_of",
   "to": "linear-algebra",
   "primary": true
  },
  {
   "from": "spectral-theorem",
   "type": "requires",
   "to": "eigenvalues",
   "strength": "essential",
   "why": "It states that a full set of orthogonal eigenvectors exists."
  },
  {
   "from": "spectral-theorem",
   "type": "requires",
   "to": "inner-product",
   "strength": "essential",
   "why": "Orthogonality and symmetry are defined through an inner product."
  },
  {
   "from": "spectral-theorem",
   "type": "requires",
   "to": "matrix",
   "strength": "essential",
   "why": "The finite-dimensional statement concerns symmetric matrices."
  },
  {
   "from": "stability",
   "type": "part_of",
   "to": "control-engineering",
   "primary": true
  },
  {
   "from": "stability",
   "type": "requires",
   "to": "dynamical-system",
   "strength": "essential",
   "why": "It is a property of an equilibrium of a system."
  },
  {
   "from": "stability",
   "type": "requires",
   "to": "limit",
   "strength": "essential",
   "why": "Asymptotic stability is a statement about long-run convergence."
  },
  {
   "from": "stability",
   "type": "requires",
   "to": "eigenvalues",
   "strength": "helpful",
   "why": "For linear systems, eigenvalues decide it."
  },
  {
   "from": "stan",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "stan",
   "type": "implements",
   "to": "mcmc",
   "why": "Its main sampler is an adaptive Hamiltonian Monte Carlo method."
  },
  {
   "from": "stan",
   "type": "implements",
   "to": "bayesian-inference",
   "why": "It produces posterior samples for a model written by the user."
  },
  {
   "from": "statistical-inference",
   "type": "part_of",
   "to": "statistics",
   "primary": true
  },
  {
   "from": "statistical-learning",
   "type": "part_of",
   "to": "statistics",
   "primary": true
  },
  {
   "from": "statistical-model",
   "type": "part_of",
   "to": "statistical-inference",
   "primary": true
  },
  {
   "from": "statistical-model",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": false
  },
  {
   "from": "statistical-model",
   "type": "requires",
   "to": "random-variable",
   "strength": "essential",
   "why": "Data are modelled as realisations of random variables."
  },
  {
   "from": "statistical-model",
   "type": "related_to",
   "to": "underdetermination",
   "label": "exposed to",
   "why": "Different models can fit the same data equally well."
  },
  {
   "from": "strategic-interaction",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "strategic-interaction",
   "type": "requires",
   "to": "decision-problem",
   "strength": "essential",
   "why": "Each participant faces a decision problem."
  },
  {
   "from": "strategic-interaction",
   "type": "specializes",
   "to": "competing-aims",
   "why": "The conflicting aims belong to different agents."
  },
  {
   "from": "surrogate-model",
   "type": "part_of",
   "to": "modelling-and-simulation",
   "primary": true
  },
  {
   "from": "surrogate-model",
   "type": "part_of",
   "to": "statistical-learning",
   "primary": false
  },
  {
   "from": "surrogate-model",
   "type": "requires",
   "to": "numerical-simulation",
   "strength": "essential",
   "why": "It imitates an expensive simulation."
  },
  {
   "from": "surrogate-model",
   "type": "requires",
   "to": "regression",
   "strength": "essential",
   "why": "It is fitted to the inputs and outputs of simulation runs."
  },
  {
   "from": "surrogate-model",
   "type": "addresses",
   "to": "uncertainty-quantification",
   "why": "It makes the many evaluations required affordable."
  },
  {
   "from": "surrogate-model",
   "type": "addresses",
   "to": "generalization",
   "why": "It must predict reliably at inputs that were never simulated."
  },
  {
   "from": "surrogate-model",
   "type": "embodies",
   "to": "approximation",
   "why": "It is an approximation of what is already an approximate model."
  },
  {
   "from": "svd",
   "type": "part_of",
   "to": "linear-algebra",
   "primary": true
  },
  {
   "from": "svd",
   "type": "requires",
   "to": "spectral-theorem",
   "strength": "essential",
   "why": "A standard derivation applies the spectral theorem to $A^\\top A$."
  },
  {
   "from": "svd",
   "type": "requires",
   "to": "matrix",
   "strength": "essential",
   "why": "It is a factorisation of a matrix."
  },
  {
   "from": "svd",
   "type": "embodies",
   "to": "approximation",
   "why": "Truncating it gives optimal low-rank approximations."
  },
  {
   "from": "trade-off",
   "type": "part_of",
   "to": "engineering-design",
   "primary": true
  },
  {
   "from": "trade-off",
   "type": "part_of",
   "to": "decision-theory",
   "primary": false
  },
  {
   "from": "trade-off",
   "type": "addresses",
   "to": "competing-aims",
   "why": "It reframes conflict as a question of how much of one thing to give up for another."
  },
  {
   "from": "truth",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
  },
  {
   "from": "uncertainty-quantification",
   "type": "part_of",
   "to": "modelling-and-simulation",
   "primary": true
  },
  {
   "from": "uncertainty-quantification",
   "type": "requires",
   "to": "mathematical-model",
   "strength": "essential",
   "why": "The uncertainty is that of a model's predictions."
  },
  {
   "from": "uncertainty-quantification",
   "type": "requires",
   "to": "random-variable",
   "strength": "essential",
   "why": "Uncertain quantities are commonly represented as random variables."
  },
  {
   "from": "uncertainty-quantification",
   "type": "related_to",
   "to": "meaning-of-uncertainty",
   "label": "depends on",
   "why": "The aleatory and epistemic distinction echoes the dispute between frequencies and degrees of belief."
  },
  {
   "from": "uncertainty-quantification",
   "type": "related_to",
   "to": "parameter-estimation",
   "label": "inverse direction",
   "why": "Calibration infers uncertain inputs from outputs; propagation goes from inputs to outputs."
  },
  {
   "from": "underdetermination",
   "type": "part_of",
   "to": "philosophy-of-science",
   "primary": true
  },
  {
   "from": "underdetermination",
   "type": "requires",
   "to": "evidence",
   "strength": "essential",
   "why": "It concerns how little evidence may settle."
  },
  {
   "from": "underdetermination",
   "type": "specializes",
   "to": "finite-vantage-point",
   "why": "Limited evidence may leave several theories standing."
  },
  {
   "from": "underdetermination",
   "type": "challenges",
   "to": "falsificationism",
   "why": "A failed test can be blamed on an auxiliary assumption instead of the theory."
  },
  {
   "from": "underdetermination",
   "type": "challenges",
   "to": "scientific-realism",
   "why": "If rival theories fit equally well, success alone does not show which is true."
  },
  {
   "from": "underdetermination",
   "type": "related_to",
   "to": "truth-or-usefulness",
   "label": "sharpens",
   "why": "If evidence cannot single out one theory, it is harder to say that the chosen one is true."
  },
  {
   "from": "utility",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "utility",
   "type": "requires",
   "to": "preference",
   "strength": "essential",
   "why": "Utility represents a preference ordering."
  },
  {
   "from": "utility",
   "type": "requires",
   "to": "function",
   "strength": "essential",
   "why": "It is a function from outcomes to numbers."
  },
  {
   "from": "utility",
   "type": "addresses",
   "to": "competing-aims",
   "why": "It puts different aims on a single scale, if one accepts that they are commensurable."
  },
  {
   "from": "value-of-information",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "value-of-information",
   "type": "requires",
   "to": "expected-utility-theory",
   "strength": "essential",
   "why": "It is a difference between two expected utilities."
  },
  {
   "from": "value-of-information",
   "type": "requires",
   "to": "conditional-probability",
   "strength": "essential",
   "why": "Learning is represented by conditioning."
  },
  {
   "from": "value-of-information",
   "type": "addresses",
   "to": "acting-before-knowing",
   "why": "It says when it is worth waiting to learn more."
  },
  {
   "from": "vector-space",
   "type": "part_of",
   "to": "linear-algebra",
   "primary": true
  },
  {
   "from": "vector-space",
   "type": "requires",
   "to": "set",
   "strength": "essential",
   "why": "A vector space is a set equipped with two operations."
  },
  {
   "from": "vector-space",
   "type": "requires",
   "to": "function",
   "strength": "essential",
   "why": "Its operations, addition and scaling, are functions."
  },
  {
   "from": "vector-space",
   "type": "embodies",
   "to": "linearity",
   "why": "It is the setting in which linear combinations make sense."
  },
  {
   "from": "vector-space",
   "type": "embodies",
   "to": "axiomatic-method",
   "why": "It is defined by axioms, not by what its elements are."
  },
  {
   "from": "verification-and-validation",
   "type": "part_of",
   "to": "modelling-and-simulation",
   "primary": true
  },
  {
   "from": "verification-and-validation",
   "type": "requires",
   "to": "numerical-simulation",
   "strength": "essential",
   "why": "It assesses simulations and the models behind them."
  },
  {
   "from": "verification-and-validation",
   "type": "requires",
   "to": "evidence",
   "strength": "essential",
   "why": "Validation compares predictions with experimental evidence."
  },
  {
   "from": "verification-and-validation",
   "type": "addresses",
   "to": "truth-or-usefulness",
   "why": "It replaces \"is the model true?\" with \"is it accurate enough for this purpose?\""
  },
  {
   "from": "verification-and-validation",
   "type": "related_to",
   "to": "cross-validation",
   "label": "shared principle",
   "why": "Both judge a model against data that were not used to build it."
  },
  {
   "from": "verification-and-validation",
   "type": "related_to",
   "to": "underdetermination",
   "label": "exposed to",
   "why": "Agreement with limited tests does not show that the model is right elsewhere."
  },
  {
   "from": "von-neumann-morgenstern",
   "type": "part_of",
   "to": "decision-theory",
   "primary": true
  },
  {
   "from": "von-neumann-morgenstern",
   "type": "requires",
   "to": "utility",
   "strength": "essential",
   "why": "It proves that a suitable utility function exists."
  },
  {
   "from": "von-neumann-morgenstern",
   "type": "requires",
   "to": "expectation",
   "strength": "essential",
   "why": "Lotteries are ranked by expected utility."
  },
  {
   "from": "von-neumann-morgenstern",
   "type": "embodies",
   "to": "axiomatic-method",
   "why": "It derives a rule of choice from axioms on preference."
  },
  {
   "from": "von-neumann-morgenstern",
   "type": "related_to",
   "to": "expected-utility-theory",
   "label": "main support for",
   "why": "It shifts the debate from the rule itself to whether its axioms are compelling."
  }
 ]
};
