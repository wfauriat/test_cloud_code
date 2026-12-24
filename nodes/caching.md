---
id: caching
type: method
title: Caching
level: detail
part_of:
- computer-systems
requires:
- to: stored-program-computer
  strength: essential
  why: It bridges the gap in speed between processor and memory.
embodies:
- to: trade-off
  why: It exchanges space and simplicity for speed.
related_to:
- to: dynamic-programming
  label: shared trick
  why: Both store results to avoid computing or fetching them again.
---

Keep copies of data likely to be needed again in a place that is faster to reach. It works because programs tend to reuse recent data. The difficulty is knowing when a copy is out of date.
