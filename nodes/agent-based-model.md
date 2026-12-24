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
related_to:
- to: underdetermination
  label: exposed to
  why: Reproducing a pattern does not show that the assumed rules are the real ones.
---

Simulate many individuals that follow simple rules, and observe what happens overall. It is suited to systems with no convenient equations, but many different rules may produce the same pattern.
