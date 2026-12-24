---
id: fault-tree-analysis
type: method
title: Fault Tree Analysis
level: detail
part_of:
- reliability-engineering
requires:
- to: reliability
  strength: essential
  why: It evaluates how component failures lead to system failure.
- to: deduction
  strength: essential
  why: Gates express logical relations between events.
- to: boolean-algebra
  strength: helpful
  why: A fault tree is a Boolean expression of its basic events.
addresses:
- to: failure-prevention
  why: It reveals critical combinations and single points of failure.
embodies:
- to: modularity
  why: A system failure is broken down into simpler events.
analogous_to:
- to: causal-graph
  why: Both represent how causes combine to produce an effect; a fault tree does so with logical gates and a single end event.
---

Start from an unwanted event and work back through the combinations of causes that could produce it, linked by AND and OR gates. With probabilities for the basic events, the top event's probability can be computed.
