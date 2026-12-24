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
---

The average uncertainty of a random variable, $H(X)=-\sum_x p(x)\log_2 p(x)$, in bits. It is largest when all outcomes are equally likely and zero when the outcome is certain.
