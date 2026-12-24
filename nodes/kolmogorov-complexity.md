---
id: kolmogorov-complexity
type: concept
title: Kolmogorov Complexity
level: detail
part_of:
- information-theory
- theory-of-computation
requires:
- to: turing-machine
  strength: essential
  why: Programs are run on a fixed universal machine.
related_to:
- to: undecidability
  label: uncomputable for similar reasons
  why: A method to compute it would lead to a contradiction much like the halting problem's.
- to: entropy
  label: individual counterpart of
  why: Entropy describes a source on average; this describes a single object.
---

The length of the shortest program that produces a given object. An object is random, in this sense, if nothing shorter than itself describes it. No algorithm can compute it in general.
