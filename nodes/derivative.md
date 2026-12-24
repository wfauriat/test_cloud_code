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
influenced:
- to: limit
  why: Calculus worked for over a century before Cauchy and others gave it a rigorous basis.
used_in:
- to: marginal-reasoning
  why: 'A marginal value is a derivative: the change that one more unit brings.'
year: 1684
references:
- title: 'Lecture 1: derivatives, slope, velocity and rate of change'
  authors: Single Variable Calculus, Fall 2006, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/18-01-single-variable-calculus-fall-2006/resources/lec1/
  covers: Covers the derivative as a limit of slopes, in one dimension.
  checked: '2026-12-24'
- title: Principles of Mathematical Analysis
  authors: Walter Rudin
  url: https://openlibrary.org/works/OL1295436W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

The best linear approximation to a function near a point. In one dimension this is the slope; in several it is a linear map, represented by the Jacobian.
