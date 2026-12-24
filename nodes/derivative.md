---
id: derivative
type: concept
title: Derivative
level: core
part_of:
- analysis
requires:
- to: limit
  strength: essential
  why: It is defined as a limit of difference quotients.
- to: linear-map
  strength: helpful
  why: In several variables the derivative is a linear map.
embodies:
- to: linearity
  why: It replaces a function locally with a linear one.
- to: approximation
  why: It is an approximation whose error vanishes faster than the step.
- to: local-to-global
  why: It captures the behaviour of a function near one point.
references:
- title: Principles of Mathematical Analysis
  authors: Walter Rudin
  url: https://openlibrary.org/works/OL1295436W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

The best linear approximation to a function near a point. In one dimension this is the slope; in several it is a linear map, represented by the Jacobian.
