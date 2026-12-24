---
id: bayes-decision-rule
type: method
title: Bayes Decision Rule
level: standard
part_of:
- statistical-decision-theory
- statistical-inference
requires:
- to: loss-function
  strength: essential
  why: The rule minimises expected loss.
- to: bayesian-inference
  strength: essential
  why: The expectation is taken over a posterior.
addresses:
- to: choice-under-uncertainty
  why: It turns inference into action.
embodies:
- to: expected-utility-theory
  why: It is expected utility maximisation written in terms of loss.
---

Choose the act that minimises expected loss under the posterior distribution. It keeps two inputs apart: what the data say, and what the errors cost.
