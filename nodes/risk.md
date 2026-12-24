---
id: risk
type: concept
title: Risk
level: core
part_of:
- reliability-engineering
- rational-choice
requires:
- to: probability-space
  strength: essential
  why: One component of risk is likelihood.
- to: loss-function
  strength: essential
  why: The other component is the severity of the consequences.
- to: expectation
  strength: helpful
  why: The common summary, probability times consequence, is an expected loss.
related_to:
- to: risk-aversion
  label: motivates
  why: Treating rare catastrophes as worse than their expected loss reflects a form of risk aversion.
---

What could go wrong, how likely it is, and how bad it would be. Reducing it to probability times consequence is convenient, but treats frequent small losses and rare catastrophes as equivalent.
