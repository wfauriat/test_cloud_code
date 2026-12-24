---
id: data-compression
type: problem
title: Data Compression
level: standard
part_of:
- information-theory
requires:
- to: entropy
  strength: essential
  why: Entropy gives the best achievable average length.
analogous_to:
- to: dimensionality-reduction
  why: Both look for a shorter representation that keeps what matters.
related_to:
- to: generalization
  label: linked to
  why: Finding a short description of data requires finding its regularities, which is also what learning needs.
- to: kolmogorov-complexity
  label: bounded by
  why: No method can describe an object more briefly than its shortest description.
---

Represent data with fewer bits, exactly or with an acceptable loss. Entropy sets the limit: no lossless code can use fewer bits per symbol on average than the entropy of the source.
