---
id: estimator
type: concept
title: Estimator
level: standard
part_of:
- statistical-inference
requires:
- to: parameter-estimation
  strength: essential
  why: It is a rule for guessing an unknown parameter.
- to: expectation
  strength: essential
  why: Bias is defined using the estimator's expectation.
specializes:
- to: random-variable
  why: As a function of random data it is itself a random variable.
---

A function of the data used to guess an unknown quantity. Because the data are random the estimator is too, so it can be assessed by its bias and variance.
