---
id: incompleteness-theorems
type: result
title: Gödel's Incompleteness Theorems
level: core
part_of:
- logic-and-foundations
requires:
- to: proof
  strength: essential
  why: The theorems concern what formal proofs in a system can reach.
- to: axiomatic-method
  strength: essential
  why: Their subject is axiomatic systems themselves.
- to: truth
  strength: helpful
  why: Distinguishing true from provable is central to the usual interpretation.
limits:
- to: axiomatic-method
  why: They show that no single such system can settle every arithmetical question.
- to: integers
  why: Arithmetic of the natural numbers is the standard case in which some truths escape any given axiom system.
addresses:
- to: ultimate-grounds
  why: They limit how far a formal system can serve as a complete, self-certifying foundation.
related_to:
- to: undecidability
  label: closely tied to
  why: A complete, consistent and effectively axiomatised arithmetic would yield a procedure to decide halting, which cannot exist.
challenges:
- to: formalism
  why: The theorems are widely taken to show that Hilbert's programme cannot succeed as first conceived.
influenced:
- to: turing-machine
  why: Turing took up Gödel's device of representing statements and rules as numbers.
year: 1931
references:
- title: Gödel’s Incompleteness Theorems
  authors: Panu Raatikainen, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/goedel-incompleteness/
  covers: Covers both theorems, and truths that cannot be proved.
  checked: '2026-12-24'
- title: A Mathematical Introduction to Logic
  authors: Herbert B. Enderton
  url: https://openlibrary.org/works/OL20135604W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Any consistent, effectively axiomatised system able to express enough arithmetic contains statements it can neither prove nor refute. Such a system also cannot prove its own consistency. Truth and provability therefore come apart.
