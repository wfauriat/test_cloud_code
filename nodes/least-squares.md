---
id: least-squares
type: method
title: Least Squares
level: standard
part_of:
- statistical-learning
- linear-algebra
requires:
- to: inner-product
  strength: essential
  why: The solution is an orthogonal projection.
- to: matrix
  strength: essential
  why: The problem and its solution are expressed with matrices.
- to: optimization
  strength: essential
  why: It minimises a squared-error objective.
addresses:
- to: regression
  why: It is the standard way to fit a linear regression.
embodies:
- to: linearity
  why: In its basic form the model is linear in its coefficients.
related_to:
- to: maximum-likelihood
  label: coincides with
  why: The two agree when errors are independent and normal with constant variance.
- to: linear-system
  label: reduces to
  why: The best coefficients solve a linear system known as the normal equations.
---

Choose coefficients that minimise the sum of squared residuals. Geometrically, the fitted values are the orthogonal projection of the response onto the span of the predictors.
