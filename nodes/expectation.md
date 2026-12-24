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
---

The probability-weighted average of a random variable. It is linear even when the variables are dependent, which accounts for much of its usefulness.
