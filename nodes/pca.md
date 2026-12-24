---
id: pca
type: method
title: Principal Component Analysis
level: standard
part_of:
- statistical-learning
requires:
- to: covariance
  strength: essential
  why: The directions are eigenvectors of the covariance matrix.
- to: spectral-theorem
  strength: essential
  why: It guarantees that those directions exist and are orthogonal.
- to: svd
  strength: helpful
  why: In practice it is usually computed by an SVD of the centred data.
addresses:
- to: dimensionality-reduction
  why: It keeps the directions of greatest variance.
embodies:
- to: linearity
  why: It only considers linear projections.
equivalent_to:
- to: autoencoder
  why: With linear layers and squared error, an optimal autoencoder spans the same subspace as PCA, though not necessarily along the same axes.
---

Find orthogonal directions along which centred data vary most, and keep the first few. Equivalently, find the subspace with the smallest squared reconstruction error.
