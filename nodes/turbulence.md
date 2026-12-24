---
id: turbulence
type: problem
title: Turbulence
level: standard
part_of:
- continuum-physics
- systems-and-complexity
requires:
- to: navier-stokes
  strength: essential
  why: Turbulent flows are thought to be solutions of these equations.
- to: expectation
  strength: helpful
  why: It is usually described by averages.
specializes:
- to: tractability
  why: Resolving every scale exceeds any computer for most practical flows.
related_to:
- to: chaos
  label: high-dimensional relative of
  why: Small differences grow, so only statistical prediction is possible over long times.
- to: near-decomposability
  label: resists
  why: Its scales interact continuously, with no clear gap at which to separate them.
---

Fast flows break into swirling motion over a wide range of scales, irregular in detail but regular in its statistics. The equations are known, yet predicting such flows efficiently remains an open problem.
