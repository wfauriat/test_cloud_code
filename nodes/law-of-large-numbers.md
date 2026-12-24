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
references:
- title: 'Normative Theories of Rational Choice: Expected Utility'
  authors: R. A. Briggs, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/rationality-normative-utility/
  covers: Covers what the weak and strong laws say about long-run averages.
  checked: '2026-12-24'
- title: An Introduction to Probability Theory and Its Applications
  authors: William Feller
  url: https://openlibrary.org/works/OL146759W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

The average of many independent, identically distributed observations converges to their expectation, when that expectation is finite. It links theoretical averages to long-run observed ones.
