---
id: coarse-graining
type: idea
title: Coarse-Graining
level: core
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
analogous_to:
- to: dimensionality-reduction
  why: Both keep a few variables that summarise many, and must decide which differences matter.
used_in:
- to: continuum
  why: Averaging over many molecules yields smooth density, velocity and temperature.
references:
- title: Philosophy of Statistical Mechanics
  authors: Roman Frigg and Charlotte Werndl, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/statphys-statmech/
  covers: Covers dividing states into cells and describing a system by averages.
  checked: '2026-12-24'
---

Replace many small-scale details by a few averages that are enough at a larger scale. Temperature and pressure stand for the motion of countless molecules. It works when the discarded detail does not affect the larger scale.
