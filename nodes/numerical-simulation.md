---
id: numerical-simulation
type: method
title: Numerical Simulation
level: standard
part_of:
- modelling-and-simulation
requires:
- to: mathematical-model
  strength: essential
  why: A simulation computes the consequences of a model.
- to: differential-equation
  strength: essential
  why: Many engineering simulations solve differential equations.
- to: conservation
  strength: helpful
  why: Many schemes are built, and checked, by whether they conserve mass and energy.
embodies:
- to: approximation
  why: Continuous equations are replaced by finite computations.
addresses:
- to: tractability
  why: It replaces unavailable exact solutions with computed ones.
used_in:
- to: turbulence
  why: Flow simulations model the smallest eddies, since they can rarely be resolved.
references:
- title: Computer Simulations in Science
  authors: Eric Winsberg and Ramon Alvarado, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/simulations-science/
  covers: Covers what simulations are, and their verification and validation.
  checked: '2026-12-24'
- title: Verification and Validation in Scientific Computing
  authors: William L. Oberkampf and Christopher J. Roy
  url: https://openlibrary.org/works/OL25782073W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Solve a model's equations approximately by computer, to observe behaviour that cannot be derived by hand or tested cheaply. It answers questions about the model, and about reality only as far as the model holds. When each run is costly, a cheap approximation fitted to a few runs, called a surrogate model, can stand in for it.
