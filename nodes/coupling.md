---
id: coupling
type: concept
title: Coupling and Cohesion
level: standard
part_of:
- systems-and-complexity
- software-engineering
requires:
- to: graph
  strength: helpful
  why: Dependencies between parts can be drawn as a directed graph.
addresses:
- to: managing-complexity
  why: It shows where a system is hard to change, and why.
related_to:
- to: modularity
  label: measures the quality of
  why: A division into modules is good when little needs to cross between them.
---

Coupling is how strongly parts depend on each other; cohesion is how well the contents of one part belong together. Low coupling with high cohesion keeps the effects of a change local.
