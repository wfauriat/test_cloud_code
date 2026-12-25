---
id: bias-variance-decomposition
type: result
title: Bias–Variance Decomposition
level: standard
part_of:
- statistical-learning
requires:
- to: estimator
  strength: essential
  why: It analyses the error of an estimated quantity.
- to: covariance
  strength: essential
  why: One of its terms is a variance.
addresses:
- to: generalization
  why: It identifies distinct sources of error on new data.
embodies:
- to: trade-off
  why: Reducing one source of error often raises the other.
supports:
- to: parsimony
  why: The variance cost of flexible models gives a predictive reason to favour simplicity in some settings.
---

Expected squared prediction error splits into squared bias, variance and irreducible noise. More flexible models often lower bias while raising variance, although very large models can depart from the simple U-shaped picture. Regularisation uses this deliberately: it pulls estimates towards simpler values, accepting a little bias for a large cut in variance.
