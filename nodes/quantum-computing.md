---
id: quantum-computing
type: method
title: Quantum Computing
level: detail
part_of:
- quantum-physics
- theory-of-computation
requires:
- to: entanglement
  strength: essential
  why: It exploits joint states of many units.
- to: algorithm
  strength: essential
  why: Useful results need specially designed algorithms.
- to: interference
  strength: helpful
  why: Interference is what raises the probability of correct answers.
addresses:
- to: what-can-be-computed
  why: It may change what is feasible, though not what is computable.
limits:
- to: public-key-cryptography
  why: A large quantum computer could break the schemes most widely used today.
---

Compute with quantum states, arranging interference so that wrong answers cancel. Large gains are expected for some problems, such as factoring and simulating molecules, but not for all.
