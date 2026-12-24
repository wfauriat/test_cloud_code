---
id: convexity
type: concept
title: Convexity
level: standard
part_of:
- analysis
- geometry-and-topology
requires:
- to: function
  strength: essential
  why: Convexity is a property of functions and sets.
- to: vector-space
  strength: helpful
  why: Segments between points are defined in a vector space.
addresses:
- to: optimization
  why: It marks out a large class of problems that can be solved reliably.
related_to:
- to: risk-aversion
  label: mirror image
  why: A risk-averse agent has a concave utility function, which is a convex one turned upside down.
embodies:
- to: duality
  why: A closed convex set can be described by its points or by the half-spaces that contain it.
---

A set is convex if it contains the segment between any two of its points; a function is convex if its graph never rises above its chords. Convex problems have no misleading local minima.
