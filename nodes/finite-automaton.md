---
id: finite-automaton
type: concept
title: Finite Automaton
level: detail
part_of:
- theory-of-computation
requires:
- to: set
  strength: essential
  why: It is defined by finite sets of states and symbols.
- to: function
  strength: essential
  why: A transition function gives the next state.
analogous_to:
- to: dynamical-system
  why: Both consist of a state and a rule for its evolution; here the states and steps are discrete and driven by input.
related_to:
- to: turing-machine
  label: weaker model than
  why: Adding an unlimited tape to a finite control gives a Turing machine.
---

A machine with a fixed number of states that moves between them as it reads input. It is weaker than a Turing machine because its memory is bounded, but questions about it can be answered mechanically.
