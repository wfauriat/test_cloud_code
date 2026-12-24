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
related_to:
- to: dimensionality-reduction
  label: kindred problem
  why: Both look for a shorter representation that keeps what matters.
- to: generalization
  label: linked to
  why: Finding a short description of data requires finding its regularities, which is also what learning needs.
---

Represent data with fewer bits, exactly or with an acceptable loss. Entropy sets the limit: no lossless code can use fewer bits per symbol on average than the entropy of the source.
