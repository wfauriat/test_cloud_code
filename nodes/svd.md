---
id: svd
type: result
title: Singular Value Decomposition
level: standard
part_of:
- linear-algebra
requires:
- to: spectral-theorem
  strength: essential
  why: A standard derivation applies the spectral theorem to $A^\top A$.
- to: matrix
  strength: essential
  why: It is a factorisation of a matrix.
embodies:
- to: approximation
  why: Truncating it gives optimal low-rank approximations.
---

Every real matrix factors as $A=U\Sigma V^\top$: rotate or reflect, scale, then rotate or reflect again. Keeping only the largest singular values gives a best low-rank approximation in the least-squares sense.
