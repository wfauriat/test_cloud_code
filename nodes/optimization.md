---
id: optimization
type: problem
title: Optimization
level: core
part_of:
- analysis
- statistical-learning
requires:
- to: function
  strength: essential
  why: The objective being optimized is a function.
related_to:
- to: tractability
  label: recurring form
  why: Many hard questions are made workable by restating them as optimization problems.
- to: decision-problem
  label: shared form
  why: Choosing the best act becomes optimization once every act has a single score.
- to: convexity
  label: made easy by
  why: When the problem is convex, any local minimum is a global one.
analogous_to:
- to: least-action
  why: Both single out one possibility by comparing the value of a quantity over all of them, although nature is not thereby choosing.
---

Find the input that makes a function as small or as large as possible, possibly under constraints. Many statistical methods amount to choosing an objective and then optimizing it.
