---
id: formal-verification
type: method
title: Formal Verification
level: detail
part_of:
- software-engineering
requires:
- to: program-correctness
  strength: essential
  why: It establishes correctness with respect to a specification.
- to: proof
  strength: essential
  why: The guarantee is a mathematical proof.
addresses:
- to: program-correctness
  why: It covers all inputs, not only those tried.
used_in:
- to: verification-and-validation
  why: Proving that the specification is met does not show that it was the right specification.
---

Prove mathematically that a program or circuit meets its specification. It gives the strongest assurance available, at a high cost, and only with respect to the specification and model used.
