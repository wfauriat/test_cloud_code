---
id: program-correctness
type: problem
title: Program Correctness
level: core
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
- to: getting-what-we-meant
  why: It is the question asked of programs, where the specification itself may be wrong.
references:
- title: The Philosophy of Computer Science
  authors: Nicola Angius, Giuseppe Primiero and Raymond Turner, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/computer-science/
  covers: Covers specification, verification and what correctness means.
  checked: '2026-12-24'
---

Does a program do what it should? The question is harder than it looks: the specification may be wrong, the possible inputs are too many to try, and no general algorithm can decide it.
