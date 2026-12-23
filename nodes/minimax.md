---
id: minimax
type: method
title: Minimax Rule
part_of:
- decision-theory
requires:
- to: loss-function
  strength: essential
  why: It compares acts by their maximum loss.
addresses:
- to: choice-under-uncertainty
  why: It gives a rule when no probabilities are trusted.
embodies:
- to: robustness
  why: It guarantees a level of performance across all the states considered.
---

Choose the act whose worst possible outcome is least bad. It needs no probabilities, at the price of being guided by scenarios that may be very unlikely.
