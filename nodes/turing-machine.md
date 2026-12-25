---
id: turing-machine
type: concept
title: Turing Machine
level: core
part_of:
- theory-of-computation
requires:
- to: algorithm
  strength: essential
  why: It is a precise model of what following an algorithm means.
- to: set
  strength: helpful
  why: Its states, symbols and rules are given as finite sets.
addresses:
- to: what-can-be-computed
  why: It gives a definite meaning to "computable".
influenced:
- to: functionalism
  why: The idea that a mind is to the brain as a program is to a machine began with this model.
- to: stored-program-computer
  why: Turing's universal machine, which reads its own instructions, was known to designers of the first computers, though how much it influenced them is debated.
- to: machine-intelligence
  why: If all calculation can be mechanised, the next question was whether thinking can.
- to: computational-complexity
  why: Time and memory were first measured as steps and tape of this machine.
- to: mind-as-computation
  why: It showed how a purely mechanical process can carry out reasoning.
year: 1936
references:
- title: Turing Machines
  authors: Liesbeth De Mol, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/turing-machine/
  covers: Covers the machine, its unlimited tape and the Church–Turing thesis.
  checked: '2026-12-24'
- title: On Computable Numbers, with an Application to the Entscheidungsproblem
  authors: A. M. Turing, Proceedings of the London Mathematical Society (1937)
  url: https://doi.org/10.1112/plms/s2-42.1.230
  covers: The original paper.
  confirmed: '2026-12-24'
- title: Introduction to the Theory of Computation
  authors: Michael Sipser
  url: https://openlibrary.org/works/OL19859284W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

An idealised computer: a finite set of rules reading and writing symbols on an unlimited tape. Despite its simplicity, no known realistic model of computation can compute more functions. One such machine, called universal, can imitate any other when given its description: this is why a single computer can run every program.
