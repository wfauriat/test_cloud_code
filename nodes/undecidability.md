---
id: undecidability
type: result
title: Undecidability of the Halting Problem
part_of:
- theory-of-computation
requires:
- to: turing-machine
  strength: essential
  why: The result is stated and proved for a precise model of computation.
- to: proof
  strength: essential
  why: It is a proof by contradiction that a general decider would refute itself.
addresses:
- to: what-can-be-computed
  why: It exhibits a well-defined problem that no algorithm solves.
related_to:
- to: church-turing-thesis
  label: made general by
  why: The thesis extends the result from Turing machines to every effective method.
---

No algorithm can decide, for every program and input, whether the program will eventually stop. Many other questions about program behaviour are undecidable as a consequence.
