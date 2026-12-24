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
used_in:
- to: neural-network
  why: The softmax function that turns a network's outputs into probabilities has the same form.
related_to:
- to: entropy
  label: maximises
  why: Among distributions with the same average energy, it has the greatest entropy.
influenced:
- to: mcmc
  why: The Metropolis algorithm was devised to sample the states of a physical system at a given temperature.
year: 1868
---

In equilibrium at temperature $T$, a state of energy $E$ has a probability proportional to $e^{-E/kT}$. High-energy states are rare, and become less so as the temperature rises.
