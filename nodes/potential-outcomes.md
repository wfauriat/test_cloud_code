---
id: potential-outcomes
type: concept
title: Potential Outcomes
level: standard
part_of:
- causal-inference
requires:
- to: counterfactual
  strength: essential
  why: The unobserved outcomes are counterfactual.
- to: random-variable
  strength: essential
  why: Potential outcomes are treated as random variables.
- to: expectation
  strength: essential
  why: The usual target is an average effect.
addresses:
- to: causal-identification
  why: It states precisely what is to be estimated and what must be assumed.
---

Give each unit one outcome for every treatment it might receive; the causal effect is the difference between them. Only one is ever observed, so effects are usually estimated as averages.
