---
id: generalization
type: problem
title: Generalization
part_of:
- statistical-learning
requires:
- to: statistical-model
  strength: essential
  why: It concerns how a fitted model behaves beyond its data.
related_to:
- to: problem-of-induction
  label: operational counterpart
  why: Both ask what entitles us to go from observed cases to unobserved ones; learning theory answers under assumptions about how data arise.
specializes:
- to: finite-vantage-point
  why: It is the question asked of a model fitted to a limited dataset.
---

Ensure that a model performs well on new cases, not only on the data used to fit it. Failure through fitting noise is called overfitting.
