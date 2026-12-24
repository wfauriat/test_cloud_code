---
id: pytorch
type: tool
title: PyTorch
level: detail
part_of:
- artificial-intelligence
implements:
- to: automatic-differentiation
  why: It records operations and computes gradients in reverse mode.
- to: backpropagation
  why: Calling `backward()` computes the gradients of a loss.
- to: gradient-descent
  why: Its `torch.optim` module provides stochastic gradient descent and variants.
---

An open-source Python library for building and training neural networks, with automatic differentiation and support for graphics processors.
