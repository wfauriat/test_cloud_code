---
id: floating-point
type: concept
title: Floating-Point Arithmetic
level: detail
part_of:
- computer-systems
- modelling-and-simulation
requires:
- to: real-numbers
  strength: essential
  why: It is a finite approximation of the real numbers.
embodies:
- to: approximation
  why: Nearly every operation involves rounding.
related_to:
- to: numerical-simulation
  label: limits the accuracy of
  why: Rounding errors add to those of the model and the discretisation.
- to: linear-system
  label: matters for
  why: Rounding errors can be greatly amplified when a system is ill-conditioned.
---

Real numbers represented with a fixed number of digits and a movable point. Most results are rounded, so ordinary rules such as associativity can fail, and small errors can sometimes grow large.
