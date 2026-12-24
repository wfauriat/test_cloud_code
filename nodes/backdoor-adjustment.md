---
id: backdoor-adjustment
type: method
title: Back-Door Adjustment
level: detail
part_of:
- causal-inference
requires:
- to: causal-graph
  strength: essential
  why: The graph determines which variables to adjust for.
- to: confounding
  strength: essential
  why: It removes the confounding due to measured variables.
addresses:
- to: causal-identification
  why: It recovers an effect from observational data if the graph is right.
---

Compare units that share the same values of suitable common causes, then average over those values. A causal graph shows which variables suffice, and warns that adjusting for the wrong ones can create bias.
