---
id: transformer
type: method
title: Transformer
level: detail
part_of:
- artificial-intelligence
requires:
- to: neural-network
  strength: essential
  why: It is a neural network architecture.
- to: inner-product
  strength: essential
  why: Relevance is computed with inner products between vectors.
related_to:
- to: parallel-computing
  label: well suited to
  why: All positions can be processed at the same time during training.
- to: emergence
  label: debated case of
  why: Whether large models gain abilities abruptly with scale, or only appear to because of how they are measured, is disputed.
---

A neural network architecture in which each element of a sequence weighs all the others by relevance, a mechanism called attention. It processes sequences in parallel and is the basis of current language models.
