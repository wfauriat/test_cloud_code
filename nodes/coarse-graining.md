---
id: coarse-graining
type: method
title: Coarse-Graining
level: standard
part_of:
- systems-and-complexity
- modelling-and-simulation
requires:
- to: expectation
  strength: helpful
  why: Large-scale quantities are often averages of small-scale ones.
- to: mathematical-model
  strength: essential
  why: It derives one model from another at a finer scale.
addresses:
- to: managing-complexity
  why: It selects the scale at which a system becomes simple.
embodies:
- to: approximation
  why: Detail is dropped in exchange for a usable description.
- to: hierarchy
  why: It connects the descriptions at two levels.
related_to:
- to: law-of-large-numbers
  label: often justified by
  why: Averages over many roughly independent parts fluctuate very little.
- to: continuum
  label: produces
  why: Averaging over many molecules yields smooth density, velocity and temperature.
analogous_to:
- to: dimensionality-reduction
  why: Both keep a few variables that summarise many, and must decide which differences matter.
---

Replace many small-scale details by a few averages that are enough at a larger scale. Temperature and pressure stand for the motion of countless molecules. It works when the discarded detail does not affect the larger scale.
