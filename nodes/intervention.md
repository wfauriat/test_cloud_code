---
id: intervention
type: concept
title: Intervention
level: standard
part_of:
- causal-inference
requires:
- to: causation
  strength: essential
  why: An intervention reveals or defines causal influence.
- to: conditional-probability
  strength: essential
  why: It is understood by contrast with conditioning.
related_to:
- to: decision-problem
  label: what an act is
  why: To choose an act is to intervene, so good decisions need causal knowledge and not only predictions.
- to: intentional-action
  label: abstract form of
  why: To act is to change something from outside its usual causes.
---

Setting a variable from outside instead of observing the value it takes. Pearl writes $P(Y\mid do(X=x))$, which in general differs from $P(Y\mid X=x)$.
