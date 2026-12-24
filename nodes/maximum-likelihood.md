---
id: maximum-likelihood
type: method
title: Maximum Likelihood
level: standard
part_of:
- statistical-inference
requires:
- to: likelihood
  strength: essential
  why: It maximises the likelihood function.
- to: estimator
  strength: essential
  why: It produces an estimator.
- to: optimization
  strength: essential
  why: Finding the maximum is an optimization problem.
addresses:
- to: parameter-estimation
  why: It gives a general recipe for point estimates.
related_to:
- to: kl-divergence
  label: equivalent to minimising
  why: Maximising likelihood minimises the divergence from the observed distribution to the model.
---

Choose the parameter values under which the observed data are most probable. Under regularity conditions the estimates are consistent and asymptotically normal.
