---
id: undecidability
type: result
title: Undecidability of the Halting Problem
level: core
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
analogous_to:
- to: cantors-theorem
  why: 'Both rest on a diagonal argument: assume a complete list, then construct something that differs from every entry.'
limits:
- to: program-correctness
  why: Non-trivial questions about what programs compute are undecidable in general.
references:
- title: Computability and Complexity
  authors: Neil Immerman, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/computability/
  covers: Covers the halting problem and the diagonal argument.
  checked: '2026-12-24'
- title: Introduction to the Theory of Computation
  authors: Michael Sipser
  url: https://openlibrary.org/works/OL19859284W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

No algorithm can decide, for every program and input, whether the program will eventually stop. Many other questions about program behaviour are undecidable as a consequence.
