---
id: information-hiding
type: method
title: Information Hiding
level: detail
part_of:
- software-engineering
- systems-and-complexity
requires:
- to: coupling
  strength: essential
  why: Its purpose is to reduce what modules must know of each other.
addresses:
- to: managing-complexity
  why: A change stays inside one module.
embodies:
- to: modularity
  why: It gives a criterion for where to draw the boundaries.
- to: abstraction
  why: An interface states what matters to the user and nothing more.
related_to:
- to: data-structure
  label: classic case
  why: An abstract data type offers operations while hiding its representation.
---

Parnas's rule for dividing a system: give each module one design decision that may change, and hide it behind an interface that will not. Others then depend on what the module promises, not on how it works.
