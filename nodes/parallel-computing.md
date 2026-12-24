---
id: parallel-computing
type: method
title: Parallel Computing
level: standard
part_of:
- computer-systems
- modelling-and-simulation
requires:
- to: concurrency
  strength: essential
  why: Parallel tasks must be coordinated.
- to: divide-and-conquer
  strength: helpful
  why: Work must first be divided into parts that are nearly independent.
addresses:
- to: tractability
  why: It brings larger problems within reach without changing how their cost grows.
used_in:
- to: finite-element-method
  why: Large meshes are divided among many processors that exchange data at their boundaries.
- to: transformer
  why: A transformer processes all positions at the same time during training, which suits parallel hardware.
- to: computational-fluid-dynamics
  why: Large flow simulations run on thousands of processors.
---

Use many processors at once to solve a problem faster. Amdahl's law sets the limit: the part that cannot be shared out bounds the total speed-up for a problem of fixed size.
