---
id: dimensionality-reduction
type: problem
title: Dimensionality Reduction
level: standard
part_of:
- statistical-learning
requires:
- to: vector-space
  strength: essential
  why: Data points are treated as vectors in a high-dimensional space.
specializes:
- to: tractability
  why: It makes high-dimensional data workable by discarding what matters least.
---

Represent high-dimensional data with fewer variables while keeping the structure that matters. Methods differ mainly in what they count as structure. PCA looks for the best flat summary; an autoencoder, a neural network trained to reproduce its input through a narrow layer, can also capture curved ones.
