---
id: entropy
type: concept
title: Entropy
level: core
part_of:
- information-theory
requires:
- to: random-variable
  strength: essential
  why: It is a property of a random variable's distribution.
- to: expectation
  strength: essential
  why: It is the expected value of $-\log_2 p(X)$.
related_to:
- to: meaning-of-uncertainty
  label: quantifies
  why: It measures how much uncertainty a distribution contains, without deciding what probabilities mean.
analogous_to:
- to: thermodynamic-entropy
  why: Shannon's expression has the form found in statistical mechanics. How deep the connection goes is discussed, but the two are closely linked.
influenced:
- to: language-model
  why: Shannon estimated the entropy of English by predicting its next letter.
used_in:
- to: requisite-variety
  why: Variety can be measured in bits, which ties regulation to information.
---

The average uncertainty of a random variable, $H(X)=-\sum_x p(x)\log_2 p(x)$, in bits. It is largest when all outcomes are equally likely and zero when the outcome is certain.
