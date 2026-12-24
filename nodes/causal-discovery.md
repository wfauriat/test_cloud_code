---
id: causal-discovery
type: method
title: Causal Discovery
level: detail
part_of:
- causal-inference
requires:
- to: causal-graph
  strength: essential
  why: Its output is one or more causal graphs.
- to: hypothesis-testing
  strength: helpful
  why: Many algorithms rely on tests of conditional independence.
addresses:
- to: causal-identification
  why: It narrows down which causal structures the data allow.
related_to:
- to: underdetermination
  label: limited by
  why: Several graphs can imply exactly the same independences.
---

Search for causal graphs compatible with the independences found in data. In general this yields a class of equivalent graphs, not a single one, and it depends on strong assumptions.
