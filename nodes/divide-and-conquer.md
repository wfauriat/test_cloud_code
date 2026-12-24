---
id: divide-and-conquer
type: method
title: Divide and Conquer
part_of:
- algorithms
requires:
- to: algorithm
  strength: essential
  why: It is a pattern for designing algorithms.
- to: computational-complexity
  strength: helpful
  why: Its benefit shows in how the cost grows with input size.
embodies:
- to: recursion
  why: Each part is solved by the same method.
- to: modularity
  why: The parts are solved independently.
related_to:
- to: dynamic-programming
  label: contrasts with
  why: Dynamic programming is preferred when the smaller problems overlap, so that their solutions can be reused.
---

Split a problem into independent smaller ones of the same kind, solve each, and combine the results. Merge sort and the fast Fourier transform work this way.
