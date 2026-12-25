---
id: gaussian-process
type: concept
title: Gaussian Process
level: detail
part_of:
- probability-theory
- statistical-learning
requires:
- to: stochastic-process
  strength: essential
  why: It is a stochastic process with a particular distribution.
- to: normal-distribution
  strength: essential
  why: Values at any finite set of points are jointly normal.
- to: covariance
  strength: essential
  why: A covariance function encodes how smooth the functions are.
addresses:
- to: regression
  why: Conditioning on data yields predictions with uncertainty.
used_in:
- to: numerical-simulation
  why: It is a common stand-in for costly simulations, because it also reports its own uncertainty.
---

A probability distribution over functions such that the values at any finite set of points are jointly normal. It predicts between observations and says how uncertain each prediction is.
