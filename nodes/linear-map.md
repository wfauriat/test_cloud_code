---
id: linear-map
type: concept
title: Linear Map
level: standard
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
---

A function between vector spaces satisfying $f(ax+by)=af(x)+bf(y)$. It is fully determined by its action on a basis.
