---
id: probability-space
type: concept
title: Probability Space
level: core
part_of:
- probability-theory
requires:
- to: set
  strength: essential
  why: Outcomes and events are sets.
embodies:
- to: axiomatic-method
  why: Kolmogorov's formulation derives probability from a few axioms.
related_to:
- to: measure
  label: formal foundation
  why: A probability is a measure of total mass 1, though the discrete case can be learned without measure theory.
- to: frequentism
  label: interpreted by
  why: The axioms are neutral; frequentism is one account of what the numbers mean.
- to: bayesianism
  label: interpreted by
  why: The axioms are neutral; Bayesianism is another account of what the numbers mean.
addresses:
- to: meaning-of-uncertainty
  why: It fixes how probabilities must behave while staying silent on what they mean.
year: 1933
references:
- title: Interpretations of Probability
  authors: Alan Hájek, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/probability-interpret/
  covers: Covers Kolmogorov's axioms and the definition of a probability space.
  checked: '2026-12-24'
- title: An Introduction to Probability Theory and Its Applications
  authors: William Feller
  url: https://openlibrary.org/works/OL146759W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

A set of outcomes, a family of events, and a measure assigning each event a probability, with total 1. Kolmogorov's axioms fix how probabilities behave without saying what they mean.
