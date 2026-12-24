---
id: pid-control
type: method
title: PID Control
level: detail
part_of:
- control-engineering
requires:
- to: control-problem
  strength: essential
  why: It is a solution to a control problem.
- to: derivative
  strength: essential
  why: One term uses the rate of change of the error.
- to: integral
  strength: essential
  why: One term uses the accumulated error.
- to: harmonic-oscillator
  strength: helpful
  why: A controlled system often responds like a damped oscillator, overshooting before it settles.
addresses:
- to: control-problem
  why: It drives the error towards zero.
embodies:
- to: feedback
  why: It acts on the measured error.
---

Correct a system according to its present error, the accumulated past error and the current rate of change of the error. It is widely used in industry because it needs little knowledge of the system.
