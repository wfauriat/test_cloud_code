---
id: safety-factor
type: method
title: Safety Factor
level: standard
part_of:
- engineering-design
- reliability-engineering
requires:
- to: requirement
  strength: essential
  why: It adds a margin to a required capacity.
- to: elasticity
  strength: essential
  why: The margin is set between the stress calculated in the part and the stress its material can bear.
addresses:
- to: failure-prevention
  why: The margin absorbs unknown loads, materials and modelling errors.
embodies:
- to: robustness
  why: It protects against errors that have not been identified individually.
related_to:
- to: uncertainty-quantification
  label: implicit alternative to
  why: Probabilistic design replaces a fixed margin with an explicit account of uncertainty.
---

Design for a load larger than the one expected, by a fixed ratio. It is simple and proven in practice, but it covers uncertainty without saying how much uncertainty there is.
