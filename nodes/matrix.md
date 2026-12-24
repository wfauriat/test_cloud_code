---
id: matrix
type: concept
title: Matrix
level: core
part_of:
- linear-algebra
requires:
- to: linear-map
  strength: essential
  why: The rules of matrix multiplication make sense as composition of linear maps.
used_in:
- to: graph
  why: A graph can be stored as an adjacency matrix, whose eigenvalues reveal aspects of its structure.
---

A rectangular array of numbers. Once bases are chosen it represents a linear map, and matrix multiplication corresponds to composing maps. It also serves as a plain table of data.
