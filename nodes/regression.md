---
id: regression
type: problem
title: Regression
level: core
part_of:
- statistical-learning
- statistical-inference
requires:
- to: function
  strength: essential
  why: The target is a function from predictors to a typical response.
- to: expectation
  strength: essential
  why: The most common target is the conditional expectation of the response.
related_to:
- to: causal-identification
  label: does not settle
  why: A regression describes association; reading a coefficient as an effect needs causal assumptions.
year: 1886
references:
- title: Regression
  authors: Statistics for Applications, Fall 2016, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/18-650-statistics-for-applications-fall-2016/resources/lecture-7-regression/
  covers: Covers linear regression and model selection.
  checked: '2026-12-24'
- title: The Elements of Statistical Learning
  authors: Trevor Hastie, Robert Tibshirani and Jerome Friedman
  url: https://openlibrary.org/works/OL4147338W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Describe or predict how a response varies with other variables. It can serve prediction or explanation, and the two goals can call for different models.
