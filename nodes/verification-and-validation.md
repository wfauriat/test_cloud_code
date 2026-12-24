---
id: verification-and-validation
type: method
title: Verification and Validation
level: standard
part_of:
- modelling-and-simulation
requires:
- to: numerical-simulation
  strength: essential
  why: It assesses simulations and the models behind them.
- to: evidence
  strength: essential
  why: Validation compares predictions with experimental evidence.
addresses:
- to: truth-or-usefulness
  why: It replaces "is the model true?" with "is it accurate enough for this purpose?"
analogous_to:
- to: cross-validation
  why: Both judge a model against data that were not used to build it.
related_to:
- to: underdetermination
  label: exposed to
  why: Agreement with limited tests does not show that the model is right elsewhere.
---

Verification asks whether the equations are solved correctly; validation asks whether they are the right equations for the intended use. A simulation can pass the first and fail the second.
