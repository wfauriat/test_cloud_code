---
id: language-model
type: concept
title: Language Model
level: standard
part_of:
- artificial-intelligence
requires:
- to: conditional-probability
  strength: essential
  why: It estimates the probability of the next element given the context.
- to: transformer
  strength: helpful
  why: Current large models are mostly built on this architecture.
related_to:
- to: entropy
  label: began with
  why: Shannon estimated the entropy of English by predicting its next letter.
- to: knowledge-or-luck
  label: raises anew
  why: It may state something true without anything that clearly counts as a justification.
- to: machine-intelligence
  label: renewed
  why: Conversational systems have made Turing's question practical.
---

A model that assigns probabilities to text, typically by predicting the next word or fragment from what precedes. Large ones acquire wide abilities, but fluent output is not a guarantee of truth.
