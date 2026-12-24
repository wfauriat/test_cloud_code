---
id: computational-fluid-dynamics
type: method
title: Computational Fluid Dynamics
level: detail
part_of:
- continuum-physics
- modelling-and-simulation
requires:
- to: navier-stokes
  strength: essential
  why: These are the equations solved.
specializes:
- to: numerical-simulation
  why: It is numerical simulation applied to flows.
addresses:
- to: turbulence
  why: It gives usable, though approximate, predictions of turbulent flows.
---

Solve the equations of flow numerically on a mesh. Since the smallest eddies can rarely be resolved, their effect is modelled, and the choice of that model matters.
