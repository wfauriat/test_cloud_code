---
id: law-of-large-numbers
type: result
title: Law of Large Numbers
level: core
part_of:
- probability-theory
requires:
- to: expectation
  strength: essential
  why: The expectation is what the average converges to.
- to: limit
  strength: essential
  why: The statement is one of convergence.
supports:
- to: frequentism
  why: It connects probabilities with long-run frequencies, though it already presupposes probability and so cannot define it.
analogous_to:
- to: induction
  why: It licenses generalising from samples, but only once a stable random mechanism is assumed.
addresses:
- to: finite-vantage-point
  why: It shows when averages of growing samples settle on the true expectation.
used_in:
- to: coarse-graining
  why: Averages over many roughly independent parts fluctuate very little.
---

The average of many independent, identically distributed observations converges to their expectation, when that expectation is finite. It links theoretical averages to long-run observed ones.
