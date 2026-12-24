---
id: loss-function
type: concept
title: Loss Function
level: core
part_of:
- statistical-decision-theory
- statistical-learning
requires:
- to: decision-problem
  strength: essential
  why: It assigns a cost to each combination of act and state.
related_to:
- to: utility
  label: negative of
  why: Minimising expected loss and maximising expected utility are the same rule.
---

A function giving the cost of each act, prediction or estimate when the truth turns out a certain way. It is utility with the sign reversed, and it makes explicit which errors matter most.
