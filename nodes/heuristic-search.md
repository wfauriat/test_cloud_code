---
id: heuristic-search
type: method
title: Heuristic Search
level: detail
part_of:
- artificial-intelligence
requires:
- to: graph-search
  strength: essential
  why: It extends graph search with estimates of the remaining cost.
addresses:
- to: tractability
  why: Good estimates avoid exploring most of the possibilities.
embodies:
- to: symbolic-ai
  why: Reasoning is treated as search through a space of symbolic states.
---

Look for a solution among a vast number of possibilities, guided by estimates of which are promising. The A* algorithm finds a cheapest path provided its estimates never exceed the true remaining cost.
