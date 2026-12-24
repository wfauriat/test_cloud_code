---
id: eigenvalues
type: concept
title: Eigenvalues and Eigenvectors
level: core
part_of:
- linear-algebra
requires:
- to: linear-map
  strength: essential
  why: Eigenvectors are defined by how a linear map acts on them.
- to: matrix
  strength: helpful
  why: They are usually computed from a matrix representation.
- to: determinant
  strength: helpful
  why: They are the roots of the characteristic polynomial, defined by a determinant.
related_to:
- to: stability
  label: determines
  why: The eigenvalues of a linear system decide whether its deviations grow or die out.
embodies:
- to: invariance
  why: Eigenvectors are the directions a map leaves unchanged.
---

Directions that a linear map only stretches: $Av=\lambda v$ with $v\neq 0$. They reveal how the map acts when repeated or decomposed.
