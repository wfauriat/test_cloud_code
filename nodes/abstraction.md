---
id: abstraction
type: idea
title: Abstraction
level: core
part_of:
- software-engineering
- systems-and-complexity
- mathematics
addresses:
- to: managing-complexity
  why: It limits how much must be kept in mind at once.
related_to:
- to: modularity
  label: complements
  why: Modularity divides a system into parts; abstraction decides what each part shows to the others.
- to: axiomatic-method
  label: shared by
  why: Defining objects by their properties alone is abstraction carried out systematically.
- to: hierarchy
  label: repeated to give
  why: Applying abstraction to its own results produces nested levels, each built on the one below.
references:
- title: The Philosophy of Computer Science
  authors: Nicola Angius, Giuseppe Primiero and Raymond Turner, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/computer-science/
  covers: Covers levels of abstraction and the hiding of details.
  checked: '2026-12-24'
- title: Structure and Interpretation of Computer Programs
  authors: Harold Abelson, Gerald Jay Sussman and Julie Sussman
  url: https://openlibrary.org/works/OL3267304W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Ignore the details that do not matter for the purpose at hand, and work with what remains. A good abstraction can be used without knowing what lies beneath, although hidden details sometimes leak through.
