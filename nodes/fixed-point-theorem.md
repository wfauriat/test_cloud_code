---
id: fixed-point-theorem
type: result
title: Fixed-Point Theorems
level: detail
part_of:
- analysis
- geometry-and-topology
requires:
- to: continuity
  strength: essential
  why: The functions concerned are continuous.
- to: metric-space
  strength: helpful
  why: Banach's version is stated for complete metric spaces.
used_in:
- to: differential-equation
  why: A standard proof that solutions exist and are unique uses Banach's theorem.
- to: dynamical-system
  why: An equilibrium is a fixed point of the system's evolution.
embodies:
- to: stability
  why: A fixed point is a state that the process leaves unchanged.
---

Conditions under which some point is left unmoved by a function, $f(x)=x$. Banach's version finds it by repetition when the function brings points closer together; Brouwer's guarantees one for continuous functions from a ball to itself.
