---
id: expectation
type: concept
title: Expectation
level: core
part_of:
- probability-theory
requires:
- to: random-variable
  strength: essential
  why: It averages the values of a random variable.
- to: integral
  strength: essential
  why: For continuous variables the average is an integral.
embodies:
- to: linearity
  why: $E[aX+bY]=aE[X]+bE[Y]$ whenever the expectations exist.
references:
- title: 'Normative Theories of Rational Choice: Expected Utility'
  authors: R. A. Briggs, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/rationality-normative-utility/
  covers: Covers expectation as a probability-weighted average, applied to utility.
  checked: '2026-12-24'
- title: Probability and Random Processes
  authors: Geoffrey R. Grimmett and David R. Stirzaker
  url: https://openlibrary.org/works/OL4105562W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

The probability-weighted average of a random variable. It is linear even when the variables are dependent, which accounts for much of its usefulness.
