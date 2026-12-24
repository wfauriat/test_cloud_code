---
id: requisite-variety
type: result
title: Law of Requisite Variety
level: detail
part_of:
- systems-and-complexity
- control-engineering
requires:
- to: control-problem
  strength: essential
  why: It concerns what a regulator can achieve.
- to: function
  strength: helpful
  why: It follows from counting how responses can be matched to disturbances.
addresses:
- to: managing-complexity
  why: One must either increase the variety of responses or reduce the variety to be faced.
related_to:
- to: entropy
  label: can be stated with
  why: Variety can be measured in bits, which ties regulation to information.
---

Ashby's principle that a regulator needs at least as many distinct responses as there are disturbances to be distinguished. In his words, only variety can destroy variety. Simple controls therefore cannot fully govern a complex system.
