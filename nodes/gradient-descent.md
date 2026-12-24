---
id: gradient-descent
type: method
title: Gradient Descent
level: standard
part_of:
- analysis
- statistical-learning
- artificial-intelligence
requires:
- to: derivative
  strength: essential
  why: The step direction is the negative gradient.
- to: optimization
  strength: essential
  why: It is a procedure for minimising an objective.
addresses:
- to: optimization
  why: It searches for minima of differentiable functions.
embodies:
- to: approximation
  why: Each step trusts a local linear approximation.
---

Repeatedly step in the direction in which the objective decreases fastest. It is simple and scales well, but on non-convex problems it need not reach a global minimum.
