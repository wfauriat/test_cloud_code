---
id: central-limit-theorem
type: result
title: Central Limit Theorem
level: standard
part_of:
- probability-theory
requires:
- to: normal-distribution
  strength: essential
  why: The normal distribution is the limit.
- to: covariance
  strength: essential
  why: The theorem needs finite variance, which sets the scale.
- to: limit
  strength: essential
  why: It is a statement about convergence in distribution.
embodies:
- to: approximation
  why: In practice it is used as an approximation for finite samples.
references:
- title: 'Reading 6b: central limit theorem and the law of large numbers'
  authors: Introduction to Probability and Statistics, Spring 2022, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class06-prep-b_pdf/
  covers: Covers the statement, standardisation and worked examples.
  checked: '2026-12-24'
- title: An Introduction to Probability Theory and Its Applications
  authors: William Feller
  url: https://openlibrary.org/works/OL146759W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Suitably standardised sums of many independent, identically distributed variables with finite variance become approximately normal, whatever the original distribution.
