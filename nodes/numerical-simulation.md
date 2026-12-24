---
id: numerical-simulation
type: method
title: Numerical Simulation
level: core
part_of:
- modelling-and-simulation
requires:
- to: mathematical-model
  strength: essential
  why: A simulation computes the consequences of a model.
- to: differential-equation
  strength: essential
  why: Many engineering simulations solve differential equations.
embodies:
- to: approximation
  why: Continuous equations are replaced by finite computations.
addresses:
- to: tractability
  why: It replaces unavailable exact solutions with computed ones.
---

Solve a model's equations approximately by computer, to observe behaviour that cannot be derived by hand or tested cheaply. It answers questions about the model, and about reality only as far as the model holds.
