---
id: one-way-function
type: concept
title: One-Way Function
level: standard
part_of:
- security
requires:
- to: function
  strength: essential
  why: It is a function with a particular computational property.
- to: computational-complexity
  strength: essential
  why: '"Easy" and "infeasible" refer to computational cost.'
related_to:
- to: p-versus-np
  label: existence would settle
  why: If one-way functions exist, then P is not equal to NP.
---

A function that is easy to compute but infeasible to reverse. Several candidates are in daily use, but no one has proved that such functions exist.
