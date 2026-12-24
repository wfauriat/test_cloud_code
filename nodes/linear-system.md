---
id: linear-system
type: problem
title: Systems of Linear Equations
level: standard
part_of:
- linear-algebra
requires:
- to: matrix
  strength: essential
  why: The system is written as $Ax=b$.
embodies:
- to: linearity
  why: Each equation is linear in the unknowns.
related_to:
- to: numerical-simulation
  label: core step of
  why: Discretised equations usually lead to large linear systems.
---

Find the values that satisfy several linear equations at once. Gaussian elimination solves them systematically, and a large share of scientific computing ends in this problem.
