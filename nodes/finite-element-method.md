---
id: finite-element-method
type: method
title: Finite Element Method
level: standard
part_of:
- modelling-and-simulation
requires:
- to: differential-equation
  strength: essential
  why: It solves differential equations approximately.
- to: vector-space
  strength: essential
  why: The solution is sought in a finite-dimensional space of functions.
- to: matrix
  strength: essential
  why: Assembly produces a matrix system.
- to: integral
  strength: essential
  why: The equations are usually restated in integral form.
- to: linear-system
  strength: essential
  why: Assembly ends in a large linear system to be solved.
specializes:
- to: numerical-simulation
  why: It is one of the main ways to discretise the equations of a model.
embodies:
- to: approximation
  why: The error can usually be reduced by refining the mesh.
- to: modularity
  why: A complicated domain is treated element by element.
- to: local-to-global
  why: Simple local solutions are assembled into a global one.
related_to:
- to: parallel-computing
  label: drives demand for
  why: Large meshes are divided among many processors that exchange data at their boundaries.
- to: elasticity
  label: grew out of
  why: It was developed largely for the analysis of structures.
---

Divide a domain into small elements, approximate the solution by simple functions on each, and assemble the pieces into one large system of equations.
