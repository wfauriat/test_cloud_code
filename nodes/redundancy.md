---
id: redundancy
type: method
title: Redundancy
level: standard
part_of:
- reliability-engineering
requires:
- to: reliability
  strength: essential
  why: It aims to raise system reliability.
- to: conditional-probability
  strength: essential
  why: Its benefit depends on whether failures are independent.
addresses:
- to: failure-prevention
  why: A single component failure no longer stops the system.
embodies:
- to: robustness
  why: The system tolerates the loss of a part.
---

Provide more components than are strictly needed, so that the system survives the failure of some. The benefit depends on failures being independent, and shared causes often undermine this.
