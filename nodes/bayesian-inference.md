---
id: bayesian-inference
type: method
title: Bayesian Inference
level: core
part_of:
- statistical-inference
requires:
- to: bayes-theorem
  strength: essential
  why: The posterior is obtained from Bayes' theorem.
- to: likelihood
  strength: essential
  why: The likelihood carries the information in the data.
addresses:
- to: parameter-estimation
  why: The posterior describes which parameter values are plausible.
embodies:
- to: bayesianism
  why: It assigns probabilities to parameters.
references:
- title: Philosophy of Statistics
  authors: Jan-Willem Romeijn, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/statistics/
  covers: Covers priors, posteriors and how results are reported.
  checked: '2026-12-24'
- title: Bayesian Data Analysis
  authors: Andrew Gelman, John B. Carlin and Hal S. Stern
  url: https://openlibrary.org/works/OL12630389W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Combine a prior over parameters with the likelihood to obtain a posterior distribution. Estimates, intervals and predictions are all read from that posterior.
