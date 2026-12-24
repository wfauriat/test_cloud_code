---
id: causal-identification
type: problem
title: From Association to Causation
level: core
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
- to: underdetermination
  why: Different causal structures can produce the same observed distribution.
references:
- title: Causal Models
  authors: Christopher Hitchcock, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/causal-models/
  covers: Covers what can and cannot be inferred about causes from probabilities.
  checked: '2026-12-24'
---

Determine when a causal effect can be computed from the data available, and under which assumptions. More data of the same kind does not help if the effect is not identified.
