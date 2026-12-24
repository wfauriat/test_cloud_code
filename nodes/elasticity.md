---
id: elasticity
type: concept
title: Elasticity
level: standard
part_of:
- continuum-physics
requires:
- to: continuum
  strength: essential
  why: The solid is treated as continuous.
- to: newtons-laws
  strength: essential
  why: Internal forces must balance or accelerate the material.
- to: matrix
  strength: helpful
  why: Stress and strain at a point are represented by symmetric matrices.
embodies:
- to: linearity
  why: Hooke's law is a proportionality.
used_in:
- to: safety-factor
  why: Calculated stresses are compared with the strength of the material.
influenced:
- to: finite-element-method
  why: The method was developed largely to calculate how structures deform.
year: 1678
---

How solids deform under load and spring back. For small deformations, stress is proportional to strain, which is the basis of most structural calculations.
