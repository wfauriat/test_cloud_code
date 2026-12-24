---
id: channel-capacity
type: result
title: Shannon's Noisy-Channel Theorem
level: standard
part_of:
- information-theory
requires:
- to: entropy
  strength: essential
  why: Capacity is defined through entropies of input and output.
- to: conditional-probability
  strength: essential
  why: A noisy channel is described by conditional probabilities.
- to: law-of-large-numbers
  strength: helpful
  why: The standard proof relies on long sequences behaving typically.
---

Every noisy channel has a capacity. Below that rate, messages can be sent with as little error as desired; above it, they cannot. The surprise was that noise limits speed, not reliability.
