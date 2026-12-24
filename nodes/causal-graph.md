---
id: causal-graph
type: concept
title: Causal Graph
level: core
part_of:
- causal-inference
requires:
- to: causation
  strength: essential
  why: Arrows stand for direct causal influence.
- to: conditional-probability
  strength: essential
  why: The graph implies conditional independences.
- to: graph
  strength: helpful
  why: It is a directed graph without cycles.
addresses:
- to: causal-identification
  why: It shows whether, and by which adjustment, an effect can be identified.
embodies:
- to: modularity
  why: Each variable has its own mechanism, which can be changed without altering the others.
related_to:
- to: potential-outcomes
  label: complementary framework
  why: The two languages can express many of the same assumptions, with different strengths in practice.
---

A diagram with variables as nodes and direct causal influences as arrows, without cycles. It makes assumptions explicit and implies which variables should be independent given others.
