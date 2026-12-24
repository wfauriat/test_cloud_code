---
id: linear-map
type: concept
title: Linear Map
level: core
part_of:
- linear-algebra
requires:
- to: vector-space
  strength: essential
  why: Its domain and codomain are vector spaces.
specializes:
- to: function
  why: It is a function that preserves addition and scaling.
- to: homomorphism
  why: Linear maps are the structure-preserving maps of vector spaces.
embodies:
- to: linearity
  why: Its defining equation is linearity itself.
references:
- title: 'Session 3.6 summary: linear transformations and their matrices'
  authors: Linear Algebra, Fall 2011, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses3-6sum/
  covers: Covers the definition, and how a basis gives the matrix.
  checked: '2026-12-24'
---

A function between vector spaces satisfying $f(ax+by)=af(x)+bf(y)$. It is fully determined by its action on a basis.
