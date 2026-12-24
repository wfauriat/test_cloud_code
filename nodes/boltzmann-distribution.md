---
id: boltzmann-distribution
type: concept
title: Boltzmann Distribution
level: standard
part_of:
- thermal-physics
requires:
- to: statistical-mechanics
  strength: essential
  why: It is the basic distribution of the theory.
- to: random-variable
  strength: essential
  why: It is a probability distribution over states.
related_to:
- to: neural-network
  label: borrowed by
  why: The softmax function that turns a network's outputs into probabilities has the same form.
- to: entropy
  label: maximises
  why: Among distributions with the same average energy, it has the greatest entropy.
---

In equilibrium at temperature $T$, a state of energy $E$ has a probability proportional to $e^{-E/kT}$. High-energy states are rare, and become less so as the temperature rises.
