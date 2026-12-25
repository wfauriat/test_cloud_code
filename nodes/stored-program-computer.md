---
id: stored-program-computer
type: concept
title: Stored-Program Computer
level: core
part_of:
- computer-systems
requires:
- to: algorithm
  strength: essential
  why: It carries out algorithms given as instructions.
- to: boolean-algebra
  strength: essential
  why: Its circuits compute Boolean functions.
analogous_to:
- to: turing-machine
  why: A universal Turing machine likewise reads a description of the machine to imitate, but has unlimited memory.
year: 1945
references:
- title: The Modern History of Computing
  authors: B. Jack Copeland, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/computing-history/
  covers: Covers the origin of the stored-program concept.
  checked: '2026-12-24'
- title: Computer Organization and Design
  authors: John L. Hennessy and David A. Patterson
  url: https://openlibrary.org/works/OL2664272W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

A machine that keeps its instructions in the same memory as its data, so that changing the program changes what the machine does. Nearly all computers descend from this design. Since memory is slower than the processor, copies of data likely to be needed again are kept close by, which is called caching.
