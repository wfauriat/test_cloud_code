---
id: uncertainty-quantification
type: problem
title: Uncertainty Quantification
level: standard
part_of:
- modelling-and-simulation
requires:
- to: mathematical-model
  strength: essential
  why: The uncertainty is that of a model's predictions.
- to: random-variable
  strength: essential
  why: Uncertain quantities are commonly represented as random variables.
related_to:
- to: meaning-of-uncertainty
  label: depends on
  why: The aleatory and epistemic distinction echoes the dispute between frequencies and degrees of belief.
- to: parameter-estimation
  label: inverse direction
  why: Calibration infers uncertain inputs from outputs; propagation goes from inputs to outputs.
- to: turbulence
  label: important for
  why: Simplified models of turbulence are a major source of uncertainty in flow simulations.
---

Determine how uncertainty in inputs, parameters and the model itself carries over to predictions. It is common to separate variability that cannot be reduced (aleatory) from ignorance that can (epistemic).
