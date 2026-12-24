---
id: kalman-filter
type: method
title: Kalman Filter
level: detail
part_of:
- control-engineering
- statistical-inference
requires:
- to: dynamical-system
  strength: essential
  why: A model of the dynamics supplies the prediction.
- to: covariance
  strength: essential
  why: Covariances determine the weights.
- to: bayesian-inference
  strength: helpful
  why: This view explains where the update comes from.
specializes:
- to: bayesian-inference
  why: For linear systems with Gaussian noise, it computes the exact posterior recursively.
addresses:
- to: finite-vantage-point
  why: It infers a hidden state from partial, noisy measurements.
embodies:
- to: feedback
  why: The prediction error corrects the next estimate.
related_to:
- to: gaussian-process
  label: efficient method for one kind of
  why: A linear system driven by Gaussian noise is a Gaussian process, and the filter updates it quickly.
---

Track a hidden, changing state by alternating prediction from a model with correction from noisy measurements. Each source is weighted according to its uncertainty.
