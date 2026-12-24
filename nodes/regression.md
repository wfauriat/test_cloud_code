---
id: regression
type: problem
title: Regression
level: core
part_of:
- statistical-learning
- statistical-inference
requires:
- to: function
  strength: essential
  why: The target is a function from predictors to a typical response.
- to: expectation
  strength: essential
  why: The most common target is the conditional expectation of the response.
related_to:
- to: causal-identification
  label: does not settle
  why: A regression describes association; reading a coefficient as an effect needs causal assumptions.
---

Describe or predict how a response varies with other variables. It can serve prediction or explanation, and the two goals can call for different models.
