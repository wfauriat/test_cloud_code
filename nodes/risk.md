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
references:
- title: Risk
  authors: Sven Ove Hansson, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/risk/
  covers: Covers several definitions of risk, including probability times severity.
  checked: '2026-12-24'
- title: On the Quantitative Definition of Risk
  authors: Stanley Kaplan and B. John Garrick, Risk Analysis (1981)
  url: https://doi.org/10.1111/j.1539-6924.1981.tb01350.x
  covers: The classic engineering definition.
  confirmed: '2026-12-24'
---

What could go wrong, how likely it is, and how bad it would be. Reducing it to probability times consequence is convenient, but treats frequent small losses and rare catastrophes as equivalent.
