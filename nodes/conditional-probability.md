---
id: conditional-probability
type: concept
title: Conditional Probability
level: core
part_of:
- probability-theory
requires:
- to: probability-space
  strength: essential
  why: It is a ratio of probabilities of events.
references:
- title: Interpretations of Probability
  authors: Alan Hájek, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/probability-interpret/
  covers: Covers the definition as a ratio, and its condition.
  checked: '2026-12-24'
- title: An Introduction to Probability Theory and Its Applications
  authors: William Feller
  url: https://openlibrary.org/works/OL146759W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

The probability of $A$ given that $B$ occurred: $P(A\mid B)=P(A\cap B)/P(B)$ when $P(B)>0$. It describes how information changes probabilities, and it defines independence as the absence of change.
