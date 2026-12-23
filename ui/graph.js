window.GRAPH = {
 "nodes": [
  {
   "id": "analysis",
   "type": "field",
   "title": "Analysis",
   "key_nodes": [
    "real-numbers",
    "limit",
    "derivative",
    "integral",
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
   "id": "bayes-theorem",
   "type": "result",
   "title": "Bayes' Theorem",
   "key_nodes": [],
   "summary": "$P(H\\mid E)=P(E\\mid H)P(H)/P(E)$: it reverses the direction of conditioning. As mathematics it is uncontroversial. Dispute begins over whether hypotheses may be given probabilities.",
   "depth": 3,
   "supports": 2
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
   "supports": 0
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
   "id": "central-limit-theorem",
   "type": "result",
   "title": "Central Limit Theorem",
   "key_nodes": [],
   "summary": "Suitably standardised sums of many independent, identically distributed variables with finite variance become approximately normal, whatever the original distribution.",
   "depth": 7,
   "supports": 0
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
   "id": "conditional-probability",
   "type": "concept",
   "title": "Conditional Probability",
   "key_nodes": [],
   "summary": "The probability of $A$ given that $B$ occurred: $P(A\\mid B)=P(A\\cap B)/P(B)$ when $P(B)>0$. It describes how information changes probabilities, and it defines independence as the absence of change.",
   "depth": 2,
   "supports": 4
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
   "id": "covariance",
   "type": "concept",
   "title": "Variance and Covariance",
   "key_nodes": [],
   "summary": "Variance measures spread around the mean; covariance measures how two variables vary together linearly. For several variables they form a symmetric matrix.",
   "depth": 5,
   "supports": 4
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
   "id": "deduction",
   "type": "concept",
   "title": "Deduction",
   "key_nodes": [],
   "summary": "Inference in which true premises guarantee a true conclusion. The guarantee has a price: in an important sense, the conclusion says nothing beyond what the premises already contained.",
   "depth": 1,
   "supports": 4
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
   "supports": 2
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
   "supports": 15
  },
  {
   "id": "expectation",
   "type": "concept",
   "title": "Expectation",
   "key_nodes": [],
   "summary": "The probability-weighted average of a random variable. It is linear even when the variables are dependent, which accounts for much of its usefulness.",
   "depth": 4,
   "supports": 14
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
   "supports": 31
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
   "supports": 15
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
   "supports": 1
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
   "supports": 2
  },
  {
   "id": "limit",
   "type": "concept",
   "title": "Limit",
   "key_nodes": [],
   "summary": "The value a sequence or function approaches as closely as desired. It replaces vague talk of the infinitely small with a precise statement about errors.",
   "depth": 2,
   "supports": 20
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
   "supports": 6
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
   "supports": 4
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
   "id": "normal-distribution",
   "type": "concept",
   "title": "Normal Distribution",
   "key_nodes": [],
   "summary": "The bell-shaped distribution determined by its mean and variance. It appears as the limit of many standardised sums, and it makes many calculations tractable.",
   "depth": 6,
   "supports": 1
  },
  {
   "id": "numpy",
   "type": "tool",
   "title": "NumPy",
   "key_nodes": [],
   "summary": "The standard Python library for numerical arrays, including linear algebra routines. Much of scientific Python builds on it."
  },
  {
   "id": "optimization",
   "type": "problem",
   "title": "Optimization",
   "key_nodes": [],
   "summary": "Find the input that makes a function as small or as large as possible, possibly under constraints. Many statistical methods amount to choosing an objective and then optimizing it.",
   "depth": 2,
   "supports": 4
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
   "id": "probability-space",
   "type": "concept",
   "title": "Probability Space",
   "key_nodes": [],
   "summary": "A set of outcomes, a family of events, and a measure assigning each event a probability, with total 1. Kolmogorov's axioms fix how probabilities behave without saying what they mean.",
   "depth": 1,
   "supports": 27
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
   "id": "random-variable",
   "type": "concept",
   "title": "Random Variable",
   "key_nodes": [],
   "summary": "A function assigning a number to each outcome of a random experiment. Its distribution records how probability is spread over its values.",
   "depth": 2,
   "supports": 21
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
   "supports": 21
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
   "supports": 46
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
   "supports": 12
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
   "supports": 21
  },
  {
   "id": "ultimate-grounds",
   "type": "question",
   "title": "What Can Everything Else Rest On?",
   "key_nodes": [],
   "summary": "Every claim leans on others. Mathematics meets this as the choice of axioms, epistemology as the search for basic beliefs or an alternative to them. Both must accept something without deriving it."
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
   "id": "vector-space",
   "type": "concept",
   "title": "Vector Space",
   "key_nodes": [],
   "summary": "A set whose elements can be added and scaled under consistent rules. Arrows, lists of numbers, polynomials and functions all qualify, so one theory covers them all.",
   "depth": 2,
   "supports": 9
  }
 ],
 "edges": [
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
   "from": "truth",
   "type": "part_of",
   "to": "epistemology",
   "primary": true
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
  }
 ]
};
