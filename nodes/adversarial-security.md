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
related_to:
- to: failure-prevention
  label: harder relative of
  why: Failures occur by chance, while attacks are chosen.
- to: minimax
  label: calls for
  why: Designing against the worst case is natural when an opponent chooses the case.
---

Keep a system safe from someone who looks for its weakest point. Unlike accidents, attacks adapt to the defence, so average behaviour offers little comfort.
