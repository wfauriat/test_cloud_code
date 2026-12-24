---
id: dowhy
type: tool
title: DoWhy
level: detail
part_of:
- causal-inference
implements:
- to: backdoor-adjustment
  why: It finds valid adjustment sets from a graph and estimates effects with them.
- to: instrumental-variables
  why: It can identify and estimate effects using instruments.
related_to:
- to: falsificationism
  label: in the spirit of
  why: Its refutation step deliberately tries to break an estimate.
---

An open-source Python library for causal analysis that asks the user to state assumptions as a graph, then identifies, estimates and tries to refute an effect.
