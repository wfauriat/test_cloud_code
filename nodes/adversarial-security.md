---
id: adversarial-security
type: problem
title: Security against Adversaries
level: core
part_of:
- security
requires:
- to: requirement
  strength: essential
  why: Security is stated as properties that must hold.
specializes:
- to: strategic-interaction
  why: Attacker and defender each respond to what the other may do.
analogous_to:
- to: failure-prevention
  why: Failures occur by chance, while attacks are chosen.
related_to:
- to: minimax
  label: calls for
  why: Designing against the worst case is natural when an opponent chooses the case.
---

Keep a system safe from someone who looks for its weakest point. Unlike accidents, attacks adapt to the defence, so average behaviour offers little comfort.
