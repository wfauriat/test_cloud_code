---
id: agent-based-model
type: method
title: Agent-Based Modelling
level: detail
part_of:
- systems-and-complexity
- modelling-and-simulation
requires:
- to: numerical-simulation
  strength: helpful
  why: It is a form of simulation, often without underlying equations.
- to: mathematical-model
  strength: essential
  why: The agents and their rules form a model.
embodies:
- to: emergence
  why: Collective patterns are produced, not written into the model.
addresses:
- to: order-without-design
  why: It tests whether simple rules for individuals are enough to produce the pattern.
---

Simulate many individuals that follow simple rules, and observe what happens overall. It is suited to systems with no convenient equations, but many different rules may produce the same pattern.
