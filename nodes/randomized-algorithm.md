---
id: randomized-algorithm
type: method
title: Randomised Algorithm
level: detail
part_of:
- algorithms
requires:
- to: algorithm
  strength: essential
  why: It is an algorithm with access to randomness.
- to: probability-space
  strength: essential
  why: Its guarantees are stated as probabilities.
related_to:
- to: monte-carlo
  label: includes
  why: Monte Carlo estimation is a randomised algorithm for numerical quantities.
---

Make random choices during the computation, to be fast or simple with high probability whatever the input. Repeating the run can make the chance of error as small as desired.
