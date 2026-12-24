---
id: heuristic
type: method
title: Heuristics and Approximation Algorithms
level: standard
part_of:
- algorithms
requires:
- to: computational-complexity
  strength: essential
  why: They are used when exact solutions are too costly.
addresses:
- to: optimization
  why: They give usable solutions to hard optimization problems.
- to: tractability
  why: They exchange optimality for speed.
embodies:
- to: approximation
  why: The answer is close to the best, not equal to it.
analogous_to:
- to: bounded-rationality
  why: Both settle for good enough because the best is too expensive to find.
---

Accept a good solution in place of the best one when finding the best costs too much. Approximation algorithms guarantee how far from optimal they can be; heuristics usually do not. Guided search, as in route planning, uses estimates to explore the promising options first.
