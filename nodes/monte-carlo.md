---
id: monte-carlo
type: method
title: Monte Carlo Method
level: standard
part_of:
- modelling-and-simulation
- statistical-inference
requires:
- to: random-variable
  strength: essential
  why: Inputs are drawn at random.
- to: law-of-large-numbers
  strength: essential
  why: Averages of independent draws converge to the expectation.
- to: central-limit-theorem
  strength: helpful
  why: It gives the size of the sampling error.
addresses:
- to: uncertainty-quantification
  why: It propagates input uncertainty through any model that can be run.
embodies:
- to: approximation
  why: A finite sample replaces an exact integral.
specializes:
- to: randomized-algorithm
  why: Monte Carlo estimation is a randomised algorithm for numerical quantities.
---

Estimate a quantity by random sampling: draw inputs, compute, and average. The error shrinks like $1/\sqrt{n}$ when the variance is finite, a rate that does not depend on the number of input variables.
