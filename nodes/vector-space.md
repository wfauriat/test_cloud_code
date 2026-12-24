---
id: vector-space
type: concept
title: Vector Space
level: core
part_of:
- linear-algebra
requires:
- to: set
  strength: essential
  why: A vector space is a set equipped with two operations.
- to: function
  strength: essential
  why: Its operations, addition and scaling, are functions.
embodies:
- to: linearity
  why: It is the setting in which linear combinations make sense.
- to: axiomatic-method
  why: It is defined by axioms, not by what its elements are.
references:
- title: 'Session 1.5 summary: spaces'
  authors: Linear Algebra, Fall 2011, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-5sum/
  covers: Covers closure under addition and scaling, and subspaces.
  checked: '2026-12-24'
- title: Linear Algebra Done Right
  authors: Sheldon Axler
  url: https://openlibrary.org/works/OL8059441W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

A set whose elements can be added and scaled under consistent rules. Arrows, lists of numbers, polynomials and functions all qualify, so one theory covers them all.
