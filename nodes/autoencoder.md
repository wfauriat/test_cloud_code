---
id: autoencoder
type: method
title: Autoencoder
level: detail
part_of:
- statistical-learning
- artificial-intelligence
requires:
- to: gradient-descent
  strength: essential
  why: It is trained by gradient-based optimization.
- to: function
  strength: essential
  why: Encoder and decoder are parametrised functions that are composed.
- to: pca
  strength: helpful
  why: PCA is the linear reference case that makes the idea intuitive.
- to: neural-network
  strength: essential
  why: It is a neural network trained to reproduce its input.
addresses:
- to: dimensionality-reduction
  why: A narrow internal layer forces a compact representation.
related_to:
- to: pca
  label: generalizes
  why: With linear layers and squared error, an optimal autoencoder spans the PCA subspace, though not necessarily its individual axes.
---

A neural network trained to reproduce its input through a constrained internal representation, which then serves as a learned encoding. Nonlinear layers let it capture curved structure.
