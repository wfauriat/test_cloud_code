---
id: sampling-distribution
type: concept
title: Sampling Distribution
level: standard
part_of:
- statistical-inference
requires:
- to: estimator
  strength: essential
  why: It describes how an estimator, or any statistic, varies between samples.
- to: central-limit-theorem
  strength: helpful
  why: The theorem often supplies its approximate shape.
embodies:
- to: frequentism
  why: It describes behaviour over hypothetical repetitions.
---

The distribution a statistic would have over repeated samples from the same process. Standard errors are its standard deviations. When it cannot be derived, the bootstrap approximates it by resampling the data.
