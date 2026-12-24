---
id: instrumental-variables
type: method
title: Instrumental Variables
level: detail
part_of:
- causal-inference
requires:
- to: confounding
  strength: essential
  why: It is used when confounders cannot be measured.
- to: regression
  strength: essential
  why: Its standard form combines two regressions.
addresses:
- to: causal-identification
  why: It identifies an effect under different assumptions from adjustment.
---

Use a variable that shifts the treatment, affects the outcome only through it, and shares no common cause with the outcome. It then acts like a natural experiment, even when some confounders are unmeasured.
