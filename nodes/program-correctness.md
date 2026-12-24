---
id: program-correctness
type: problem
title: Program Correctness
level: standard
part_of:
- software-engineering
requires:
- to: algorithm
  strength: essential
  why: What is judged is the behaviour of an algorithm as implemented.
- to: requirement
  strength: essential
  why: Correctness is relative to a specification.
specializes:
- to: managing-complexity
  why: Errors come mostly from interactions no one had in mind.
related_to:
- to: undecidability
  label: limited by
  why: Non-trivial questions about what programs compute are undecidable in general.
---

Does a program do what it should? The question is harder than it looks: the specification may be wrong, the possible inputs are too many to try, and no general algorithm can decide it.
