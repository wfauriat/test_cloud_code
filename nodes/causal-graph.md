---
id: causal-graph
type: concept
title: Causal Graph
level: standard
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
references:
- title: Causal Models
  authors: Christopher Hitchcock, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/causal-models/
  covers: Covers directed acyclic graphs and the Markov condition.
  checked: '2026-12-24'
- title: Causality
  authors: Judea Pearl
  url: https://openlibrary.org/works/OL4624596W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

A diagram with variables as nodes and direct causal influences as arrows, without cycles. It makes assumptions explicit and implies which variables should be independent given others. It also shows which variables to adjust for, and which not. Some methods search for graphs that fit the independences found in data, but they usually return several.
