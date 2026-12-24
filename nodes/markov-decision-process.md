---
id: markov-decision-process
type: concept
title: Markov Decision Process
level: core
part_of:
- sequential-decisions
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
- to: markov-chain
  strength: helpful
  why: It is a Markov chain whose transitions depend on chosen actions.
addresses:
- to: exploration-exploitation
  why: It gives the formal setting in which the dilemma can be stated and, in principle, solved.
---

A sequence of decisions in which each act yields a reward and influences the next state. The future depends on the past only through the current state.
