---
id: selection-bias
type: concept
title: Selection Bias
level: standard
part_of:
- statistical-inference
- causal-inference
requires:
- to: conditional-probability
  strength: essential
  why: What is observed is conditional on having been selected.
addresses:
- to: finite-vantage-point
  why: It names one way in which a limited view is also a slanted one.
limits:
- to: law-of-large-numbers
  why: A larger sample settles on the wrong value if the way of sampling is slanted.
related_to:
- to: randomized-experiment
  label: only partly removed by
  why: Assigning by chance balances the groups compared, but not who agreed to take part.
- to: confounding
  label: distinct from
  why: 'Both create misleading associations: one through a shared cause, the other through who gets observed.'
references:
- title: Causality
  authors: Judea Pearl
  url: https://openlibrary.org/works/OL4624596W
  covers: A standard book on cause and data.
  confirmed: '2026-12-24'
---

How cases came to be observed can matter more than how many there are. If being seen depends on what is studied, as when only the firms that survived are examined, the data mislead, and collecting more of them in the same way does not help. The first question to ask of data is how they arose.
