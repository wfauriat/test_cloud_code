---
id: p-versus-np
type: problem
title: P versus NP
level: standard
part_of:
- theory-of-computation
requires:
- to: np-completeness
  strength: essential
  why: Settling it for one NP-complete problem settles it for all.
specializes:
- to: what-can-be-computed
  why: It asks where the boundary of feasible computation lies.
related_to:
- to: public-key-cryptography
  label: stakes for
  why: If every problem in NP were efficiently solvable in practice, current public-key systems would be insecure.
---

If a solution can be checked quickly, can it also be found quickly? Most researchers believe not, but no proof is known.
