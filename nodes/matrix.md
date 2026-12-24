---
id: matrix
type: concept
title: Matrix
level: standard
part_of:
- linear-algebra
requires:
- to: linear-map
  strength: essential
  why: The rules of matrix multiplication make sense as composition of linear maps.
used_in:
- to: graph
  why: A graph can be stored as an adjacency matrix, whose eigenvalues reveal aspects of its structure.
references:
- title: 'Session 3.6 summary: linear transformations and their matrices'
  authors: Linear Algebra, Fall 2011, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses3-6sum/
  covers: Covers how a choice of basis turns a linear map into a matrix.
  checked: '2026-12-24'
- title: Introduction to Linear Algebra
  authors: Gilbert Strang
  url: https://openlibrary.org/works/OL3285486W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

A rectangular array of numbers. Once bases are chosen it represents a linear map, and multiplying matrices corresponds to composing maps. The determinant of a square matrix tells how it scales volumes, and whether it can be inverted.
