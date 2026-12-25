---
id: value-of-information
type: concept
title: Value of Information
level: standard
part_of:
- statistical-decision-theory
requires:
- to: expected-utility-theory
  strength: essential
  why: It is a difference between two expected utilities.
- to: conditional-probability
  strength: essential
  why: Learning is represented by conditioning.
addresses:
- to: acting-before-knowing
  why: It says when it is worth waiting to learn more.
used_in:
- to: exploration-exploitation
  why: Exploring is worthwhile when what is learned can improve later choices.
related_to:
- to: entropy
  label: differs from
  why: Bits measure how much is learned, not whether it could change a decision.
---

How much better one expects to do by learning something before choosing. Information that could not change the decision has no value for that decision, however interesting it is.
