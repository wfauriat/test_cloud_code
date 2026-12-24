---
id: root-cause-analysis
type: method
title: Root Cause Analysis
level: detail
part_of:
- reliability-engineering
requires:
- to: causation
  strength: essential
  why: It traces the causes of an observed failure.
- to: failure-prevention
  strength: essential
  why: Its purpose is to prevent the failure from recurring.
addresses:
- to: failure-prevention
  why: It turns a past failure into corrective action.
embodies:
- to: feedback
  why: What is learned from a failure changes the system.
related_to:
- to: counterfactual
  label: relies on
  why: It asks whether the failure would have happened without a given condition.
---

After a failure, work back from the event to the conditions that allowed it, so that correcting them prevents a recurrence. The idea of one single root cause can mislead when several conditions combined.
