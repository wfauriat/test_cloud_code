---
id: dynamic-programming
type: method
title: Dynamic Programming
level: standard
part_of:
- sequential-decisions
- control-engineering
- algorithms
requires:
- to: optimization
  strength: essential
  why: Each stage solves a smaller optimization problem.
- to: markov-decision-process
  strength: helpful
  why: It is the most common setting in which the method is taught.
addresses:
- to: choice-under-uncertainty
  why: It solves sequential decisions under uncertainty.
influenced:
- to: reinforcement-learning
  why: Modern reinforcement learning joined Bellman's equations with learning by trial and error.
embodies:
- to: recursion
  why: Each problem is solved from smaller versions of itself, whose solutions are stored and reused.
year: 1953
---

Solve a sequential problem by working back from the end: the best plan from any state uses the best plan from the state that follows. Its cost grows quickly with the number of state variables.
