---
id: neural-network
type: concept
title: Neural Network
level: core
part_of:
- artificial-intelligence
- statistical-learning
requires:
- to: function
  strength: essential
  why: It is a composition of simple functions.
- to: matrix
  strength: essential
  why: Each layer multiplies its input by a matrix of weights.
addresses:
- to: regression
  why: It provides a very flexible family of functions to fit.
influenced:
- to: connectionism
  why: Early mathematical models of neurons grew into a general view of intelligence.
- to: cybernetics
  why: The 1943 paper by McCulloch and Pitts was one of its founding texts, and McCulloch chaired its main meetings.
used_in:
- to: dimensionality-reduction
  why: An autoencoder squeezes data through a narrow layer and learns to rebuild it.
year: 1943
references:
- title: Connectionism
  authors: Cameron Buckner and James Garson, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/connectionism/
  covers: Covers units, layers, weights and training.
  checked: '2026-12-24'
- title: Deep Learning
  authors: Ian Goodfellow, Yoshua Bengio and Aaron Courville
  url: https://openlibrary.org/works/OL17801809W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

A function built from layers, each combining its inputs linearly and then applying a simple nonlinear function. Its behaviour is determined by many adjustable weights learned from data. With enough units it can approximate any continuous function on a bounded region.
