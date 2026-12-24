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
year: 1965
references:
- title: Computational Complexity Theory
  authors: Walter Dean, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/computational-complexity/
  covers: Covers growth rates and the main complexity classes.
  checked: '2026-12-24'
- title: Introduction to the Theory of Computation
  authors: Michael Sipser
  url: https://openlibrary.org/works/OL19859284W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

How the time or memory needed to solve a problem grows with the size of the input. Growth matters more than exact counts: doubling the input may double the work, or square it.
