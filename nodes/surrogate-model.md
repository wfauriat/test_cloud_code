---
id: surrogate-model
type: method
title: Surrogate Model
level: detail
part_of:
- modelling-and-simulation
- statistical-learning
requires:
- to: numerical-simulation
  strength: essential
  why: It imitates an expensive simulation.
- to: regression
  strength: essential
  why: It is fitted to the inputs and outputs of simulation runs.
- to: gaussian-process
  strength: helpful
  why: Gaussian processes are a common choice, because they also report their own uncertainty.
addresses:
- to: uncertainty-quantification
  why: It makes the many evaluations required affordable.
- to: generalization
  why: It must predict reliably at inputs that were never simulated.
embodies:
- to: approximation
  why: It is an approximation of what is already an approximate model.
---

Fit a cheap approximation to an expensive simulation from a limited number of runs, then use it in place of the original. Gaussian processes and polynomial expansions are common choices.
