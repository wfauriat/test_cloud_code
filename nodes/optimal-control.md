---
id: optimal-control
type: method
title: Optimal Control
part_of:
- control-engineering
requires:
- to: control-problem
  strength: essential
  why: It is a control problem with an explicit cost.
- to: optimization
  strength: essential
  why: It minimises a cost over possible inputs.
- to: dynamic-programming
  strength: helpful
  why: Dynamic programming is one of its two classical approaches.
addresses:
- to: control-problem
  why: It selects the best input according to the stated cost.
embodies:
- to: trade-off
  why: The cost weighs performance against effort.
related_to:
- to: markov-decision-process
  label: same structure
  why: Both optimise a sequence of actions acting on an evolving state.
---

Choose inputs over time to minimise a total cost, such as tracking error plus energy used, subject to the system's dynamics.
