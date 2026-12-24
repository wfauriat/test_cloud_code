---
id: kl-divergence
type: concept
title: Kullback–Leibler Divergence
level: detail
part_of:
- information-theory
requires:
- to: entropy
  strength: essential
  why: It extends entropy to the comparison of two distributions.
- to: expectation
  strength: essential
  why: It is an expected log-ratio of probabilities.
related_to:
- to: loss-function
  label: used as
  why: The cross-entropy loss used to train classifiers differs from it only by a term that does not depend on the model.
---

A measure of how far one distribution is from another: the extra bits needed, on average, when data from one are coded as if they came from the other. It is not symmetric, so it is not a distance.
