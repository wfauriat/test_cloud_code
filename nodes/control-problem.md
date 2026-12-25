---
id: control-problem
type: problem
title: Control Problem
level: core
part_of:
- control-engineering
requires:
- to: dynamical-system
  strength: essential
  why: What is controlled is a dynamical system.
- to: newtons-laws
  strength: helpful
  why: Most systems first studied in control obey the laws of motion.
specializes:
- to: acting-before-knowing
  why: Inputs are chosen before all disturbances are known.
references:
- title: Lecture 1
  authors: Feedback Control Systems, Fall 2010, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/16-30-feedback-control-systems-fall-2010/resources/mit16_30f10_lec01/
  covers: Covers stabilisation, regulation, tracking and disturbances.
  checked: '2026-12-24'
---

Choose inputs so that a system follows a desired behaviour despite disturbances and an imperfect model. The commonest answer, PID control, corrects according to the present error, its accumulation over time and its rate of change.
