---
id: markov-decision-process
type: concept
title: Markov Decision Process
part_of:
- decision-theory
requires:
- to: decision-problem
  strength: essential
  why: It chains decision problems over time.
- to: conditional-probability
  strength: essential
  why: Transitions are probabilities conditional on state and act.
- to: expectation
  strength: essential
  why: The aim is to maximise expected cumulative reward.
---

A sequence of decisions in which each act yields a reward and influences the next state. The future depends on the past only through the current state.
