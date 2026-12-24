---
id: central-limit-theorem
type: result
title: Central Limit Theorem
level: core
part_of:
- probability-theory
requires:
- to: normal-distribution
  strength: essential
  why: The normal distribution is the limit.
- to: covariance
  strength: essential
  why: The theorem needs finite variance, which sets the scale.
- to: limit
  strength: essential
  why: It is a statement about convergence in distribution.
embodies:
- to: approximation
  why: In practice it is used as an approximation for finite samples.
---

Suitably standardised sums of many independent, identically distributed variables with finite variance become approximately normal, whatever the original distribution.
