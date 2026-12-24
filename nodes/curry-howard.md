---
id: curry-howard
type: result
title: Curry–Howard Correspondence
level: detail
part_of:
- software-engineering
- logic-and-foundations
requires:
- to: type-system
  strength: essential
  why: One side of the correspondence is a system of types.
- to: proof
  strength: essential
  why: The other side is a system of proofs.
related_to:
- to: intuitionism
  label: natural home in
  why: The basic correspondence is with constructive logic, in which a proof of existence provides an example.
---

Propositions correspond to types, and proofs to programs. Checking a proof and checking the types of a program become the same activity, on which modern proof assistants rely.
