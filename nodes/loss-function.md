---
id: loss-function
type: concept
title: Loss Function
level: core
part_of:
- statistical-decision-theory
- statistical-learning
requires:
- to: decision-problem
  strength: essential
  why: It assigns a cost to each combination of act and state.
equivalent_to:
- to: utility
  why: Minimising expected loss and maximising expected utility are the same rule.
used_in:
- to: regression
  why: 'The choice of loss decides the target: squared loss leads to the conditional mean, absolute loss to the conditional median.'
related_to:
- to: evidence
  label: sets the bar for
  why: How much evidence is enough to act on depends on what a mistake would cost.
references:
- title: Class 2
  authors: Statistical Learning Theory and Applications, Spring 2006, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/9-520-statistical-learning-theory-and-applications-spring-2006/resources/class02/
  covers: Covers loss as the price of a wrong prediction, and common choices.
  checked: '2026-12-24'
- title: Statistical Decision Theory and Bayesian Analysis
  authors: James O. Berger
  url: https://openlibrary.org/works/OL4039298W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

A function giving the cost of each act, prediction or estimate when the truth turns out a certain way. It is utility with the sign reversed, and it makes explicit which errors matter most.
