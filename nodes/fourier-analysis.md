---
id: fourier-analysis
type: method
title: Fourier Analysis
level: standard
part_of:
- analysis
- linear-algebra
requires:
- to: integral
  strength: essential
  why: The coefficients are computed as integrals.
- to: inner-product
  strength: essential
  why: The oscillations are orthogonal, so each coefficient is a projection.
- to: complex-numbers
  strength: helpful
  why: The formulas are most compact with complex exponentials.
embodies:
- to: duality
  why: The same signal is described in time or in frequency.
- to: linearity
  why: It writes a function as a sum of simple parts.
used_in:
- to: wave
  why: Any wave can be described as a sum of pure frequencies.
- to: uncertainty-principle
  why: A signal cannot be narrow both in time and in frequency.
year: 1822
---

Decompose a function into pure oscillations of different frequencies. Many problems about signals, heat or vibration become simple in this description.
