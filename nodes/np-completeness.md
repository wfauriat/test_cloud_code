---
id: np-completeness
type: concept
title: NP-Completeness
level: standard
part_of:
- theory-of-computation
requires:
- to: computational-complexity
  strength: essential
  why: It is a classification by computational cost.
limits:
- to: optimization
  why: Many discrete optimization problems have NP-complete decision versions, so no fast exact method is known.
---

A property of the hardest problems whose solutions can be checked quickly. A fast algorithm for any one of them would give a fast algorithm for all. Many scheduling, routing and design problems belong to this class. The first shown to belong was deciding whether a logical formula can be made true.
