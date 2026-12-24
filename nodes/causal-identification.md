---
id: causal-identification
type: problem
title: From Association to Causation
level: standard
part_of:
- causal-inference
requires:
- to: causation
  strength: essential
  why: What is sought is a causal effect.
- to: conditional-probability
  strength: essential
  why: Associations in data are expressed as conditional probabilities.
specializes:
- to: why-things-happen
  why: It is the question asked of data.
- to: finite-vantage-point
  why: 'What we observe is only part of what we need: never what would have happened otherwise.'
related_to:
- to: underdetermination
  label: instance of
  why: Different causal structures can produce the same observed distribution.
---

Determine when a causal effect can be computed from the data available, and under which assumptions. More data of the same kind does not help if the effect is not identified.
