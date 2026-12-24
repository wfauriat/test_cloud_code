---
id: markov-chain
type: concept
title: Markov Chain
level: standard
part_of:
- probability-theory
requires:
- to: stochastic-process
  strength: essential
  why: It is a stochastic process without memory beyond its present state.
- to: conditional-probability
  strength: essential
  why: Transitions are conditional probabilities.
related_to:
- to: eigenvalues
  label: analysed with
  why: The long-run distribution is an eigenvector of the transition matrix with eigenvalue 1.
- to: finite-automaton
  label: random relative of
  why: Both move between states, one by chance and the other according to its input.
---

A random process whose next step depends only on where it is now, not on how it got there. Under mild conditions it settles into a long-run distribution that does not depend on the start.
