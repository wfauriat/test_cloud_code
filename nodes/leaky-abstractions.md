---
id: leaky-abstractions
type: problem
title: Leaky Abstractions
level: detail
part_of:
- software-engineering
- systems-and-complexity
requires:
- to: layered-architecture
  strength: essential
  why: The leak occurs between layers.
specializes:
- to: managing-complexity
  why: It marks the limit of hiding detail as a strategy.
related_to:
- to: floating-point
  label: example
  why: Real numbers in a program behave as expected until rounding becomes visible.
- to: approximation
  label: shares its risk with
  why: Both work well until a neglected detail starts to matter.
---

What a layer hides sometimes shows through: a remote file is suddenly slow, a rounding error changes a result. Using a layer then requires understanding the one below, which is just what it was meant to avoid.
