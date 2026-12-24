---
id: computational-complexity
type: concept
title: Computational Complexity
level: core
part_of:
- theory-of-computation
- algorithms
requires:
- to: algorithm
  strength: essential
  why: It measures the resources algorithms use.
- to: function
  strength: essential
  why: Cost is expressed as a function of input size.
- to: limit
  strength: helpful
  why: Asymptotic notation describes behaviour for large inputs.
addresses:
- to: what-can-be-computed
  why: It separates what is computable in principle from what is feasible.
related_to:
- to: tractability
  label: gives a precise sense to
  why: Polynomial growth is the usual formal stand-in for tractable.
---

How the time or memory needed to solve a problem grows with the size of the input. Growth matters more than exact counts: doubling the input may double the work, or square it.
