---
id: universal-approximation
type: result
title: Universal Approximation Theorem
level: detail
part_of:
- artificial-intelligence
requires:
- to: neural-network
  strength: essential
  why: It describes what neural networks can represent.
- to: limit
  strength: essential
  why: It is a statement about arbitrarily close approximation.
embodies:
- to: approximation
  why: It guarantees that a small enough error is attainable.
---

A network with one hidden layer and a suitable activation can approximate any continuous function on a bounded closed region as closely as desired, given enough units. It does not say how many, nor how to find the weights.
