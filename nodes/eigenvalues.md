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
embodies:
- to: invariance
  why: Eigenvectors are the directions a map leaves unchanged.
used_in:
- to: fourier-analysis
  why: Oscillations are the eigenfunctions of operations that do not change over time.
- to: markov-chain
  why: The long-run distribution is an eigenvector of the transition matrix with eigenvalue 1.
- to: quantum-state
  why: The possible results of a measurement are eigenvalues of an operator.
references:
- title: Introduction to Linear Algebra
  authors: Gilbert Strang
  url: https://openlibrary.org/works/OL3285486W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Directions that a linear map only stretches: $Av=\lambda v$ with $v\neq 0$. They reveal how the map acts when repeated or decomposed.
