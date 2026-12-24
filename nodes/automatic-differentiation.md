---
id: automatic-differentiation
type: method
title: Automatic Differentiation
level: detail
part_of:
- artificial-intelligence
- modelling-and-simulation
requires:
- to: derivative
  strength: essential
  why: It applies the chain rule.
- to: algorithm
  strength: essential
  why: It transforms one computation into another that yields derivatives.
used_in:
- to: design-optimization
  why: Gradients of large simulations with respect to many design variables become affordable.
---

Compute the derivatives of a program by applying the chain rule to each elementary step. The result is exact up to rounding, unlike finite differences.
