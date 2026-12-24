---
id: failure-prevention
type: problem
title: Preventing Failure
level: core
part_of:
- reliability-engineering
requires:
- to: requirement
  strength: essential
  why: Failure means no longer meeting a requirement.
specializes:
- to: acting-before-knowing
  why: Protection must be chosen before the failures it guards against have been observed.
related_to:
- to: problem-of-induction
  label: practical case
  why: A record without accidents does not by itself show that the next period will be safe.
- to: normal-accidents
  label: limited by
  why: Some failures arise from interactions that no one could reasonably have foreseen.
---

Keep a system from causing harm or ceasing to work, including through combinations of events that no one has seen together. Absence of past failures is limited evidence of safety.
