---
id: normal-accidents
type: position
title: Normal Accidents
level: detail
part_of:
- systems-and-complexity
- reliability-engineering
requires:
- to: coupling
  strength: essential
  why: Tight coupling lets failures spread before anyone can intervene.
- to: failure-prevention
  strength: essential
  why: It is a claim about the limits of preventing failure.
addresses:
- to: failure-prevention
  why: It answers that some systems cannot be made safe enough by adding protections.
limits:
- to: redundancy
  why: Redundancy adds parts and interactions, and so adds complexity as well.
- to: failure-prevention
  why: Some failures arise from interactions that no one could reasonably have foreseen.
related_to:
- to: problem-of-many-hands
  label: makes harder
  why: When an accident arises from interactions, no single person's action explains it.
---

Perrow's thesis that in systems both tightly coupled and interactively complex, serious accidents are to be expected, however careful the operators. Added safety devices may even create new unforeseen interactions.
