---
id: stan
type: tool
title: Stan
level: detail
part_of:
- statistical-inference
implements:
- to: mcmc
  why: Its main sampler is an adaptive Hamiltonian Monte Carlo method.
- to: bayesian-inference
  why: It produces posterior samples for a model written by the user.
---

A probabilistic programming language: the user writes the model, and Stan samples from its posterior, chiefly with Hamiltonian Monte Carlo.
