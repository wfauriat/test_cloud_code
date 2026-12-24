---
id: graph-search
type: method
title: Graph Search and Shortest Paths
level: standard
part_of:
- algorithms
requires:
- to: graph
  strength: essential
  why: It explores the nodes and edges of a graph.
- to: algorithm
  strength: essential
  why: It is a family of algorithms.
related_to:
- to: dynamic-programming
  label: same principle
  why: Shortest paths contain shortest sub-paths, which is the property dynamic programming relies on.
---

Explore a graph systematically from a starting node, to find what can be reached or the cheapest route. Dijkstra's algorithm always extends the closest unfinished node, which is valid when no edge has negative cost.
