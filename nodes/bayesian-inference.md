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
---

Combine a prior over parameters with the likelihood to obtain a posterior distribution. Estimates, intervals and predictions are all read from that posterior.
