---
id: mathematical-induction
type: method
title: Mathematical Induction
level: standard
part_of:
- logic-and-foundations
- discrete-mathematics
requires:
- to: integers
  strength: essential
  why: It relies on every natural number being reached by repeated steps from the first.
- to: proof
  strength: essential
  why: It is a method of proof.
embodies:
- to: recursion
  why: Each case is reduced to the previous one.
related_to:
- to: induction
  label: not to be confused with
  why: Its conclusion is certain, unlike a generalisation from observed cases.
---

Prove a statement for all natural numbers by proving it for the first, and proving that it passes from each number to the next. Despite the name, it is a form of deduction.
