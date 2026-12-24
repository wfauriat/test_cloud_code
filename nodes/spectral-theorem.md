---
id: spectral-theorem
type: result
title: Spectral Theorem
level: standard
part_of:
- linear-algebra
requires:
- to: eigenvalues
  strength: essential
  why: It states that a full set of orthogonal eigenvectors exists.
- to: inner-product
  strength: essential
  why: Orthogonality and symmetry are defined through an inner product.
- to: matrix
  strength: essential
  why: The finite-dimensional statement concerns symmetric matrices.
---

Every real symmetric matrix has an orthonormal basis of eigenvectors with real eigenvalues, so $A=Q\Lambda Q^\top$. In that basis the map is pure independent scaling.
