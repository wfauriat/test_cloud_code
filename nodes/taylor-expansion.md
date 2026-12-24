---
id: taylor-expansion
type: method
title: Taylor Expansion
level: standard
part_of:
- analysis
requires:
- to: derivative
  strength: essential
  why: The coefficients are given by derivatives.
- to: polynomial
  strength: essential
  why: The approximation is a polynomial.
addresses:
- to: tractability
  why: A complicated function is replaced by a simple one nearby.
embodies:
- to: approximation
  why: The error shrinks quickly near the point.
- to: local-to-global
  why: It extends information at one point to its surroundings.
used_in:
- to: harmonic-oscillator
  why: Near a minimum, a smooth potential is approximately a parabola.
---

Approximate a smooth function near a point by a polynomial built from its derivatives there. Keeping only the first terms is among the commonest moves in science and engineering.
