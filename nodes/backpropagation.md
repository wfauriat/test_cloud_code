---
id: backpropagation
type: method
title: Backpropagation
level: standard
part_of:
- artificial-intelligence
requires:
- to: neural-network
  strength: essential
  why: It computes the gradients of a network's error.
- to: derivative
  strength: essential
  why: It is an organised use of the chain rule.
- to: gradient-descent
  strength: helpful
  why: The gradients are used to train the network.
specializes:
- to: automatic-differentiation
  why: It is the reverse mode applied to neural networks.
---

Compute how the error of a neural network depends on every weight by passing derivatives backward from output to input. All the derivatives cost only a small multiple of one evaluation of the network.
