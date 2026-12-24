---
id: no-free-lunch
type: result
title: No Free Lunch Theorem
level: detail
part_of:
- artificial-intelligence
- statistical-learning
requires:
- to: generalization
  strength: essential
  why: It concerns performance on unseen cases.
- to: expectation
  strength: essential
  why: Performance is averaged over problems.
addresses:
- to: finite-vantage-point
  why: It shows that data alone, without assumptions, do not favour any prediction.
analogous_to:
- to: problem-of-induction
  why: Both show that nothing follows about unseen cases without some assumption linking them to the seen ones.
---

Averaged over all possible problems, every learning algorithm does equally well on unseen cases. Success therefore depends on assumptions that match the problems actually met.
