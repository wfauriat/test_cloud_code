---
id: hypothesis-testing
type: method
title: Hypothesis Testing
level: core
part_of:
- statistical-inference
requires:
- to: sampling-distribution
  strength: essential
  why: Surprise is judged against the statistic's distribution under the null.
embodies:
- to: frequentism
  why: It controls error rates over repeated use.
analogous_to:
- to: falsificationism
  why: Both put hypotheses at risk of rejection, but tests reject only probabilistically and usually target a null rather than the theory of interest.
addresses:
- to: knowledge-or-luck
  why: It asks whether a pattern in data could easily have arisen by chance.
related_to:
- to: loss-function
  label: can be read as
  why: Balancing the two kinds of error is implicitly a decision about their relative costs.
---

Measure how surprising the data would be if a null hypothesis were true, and reject it if they are surprising enough. A p-value is not the probability that the null is true.
