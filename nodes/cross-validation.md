---
id: cross-validation
type: method
title: Cross-Validation
part_of:
- statistical-learning
requires:
- to: generalization
  strength: essential
  why: Performance on new cases is what it estimates.
addresses:
- to: generalization
  why: It detects overfitting and helps choose between models.
- to: truth-or-usefulness
  why: It judges a model purely by predictive performance, leaving its truth aside.
related_to:
- to: falsificationism
  label: partial analogy
  why: Both test claims on cases that were not used to construct them.
---

Repeatedly fit on part of the data and evaluate on the held-out rest. It estimates predictive performance without needing a new sample.
