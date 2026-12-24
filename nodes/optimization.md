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
analogous_to:
- to: least-action
  why: Both single out one possibility by comparing the value of a quantity over all of them, although nature is not thereby choosing.
references:
- title: Lecture 1
  authors: Optimization Methods, Fall 2009, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/15-093j-optimization-methods-fall-2009/resources/mit15_093j_f09_lec01/
  covers: Covers objectives, constraints and formulation.
  checked: '2026-12-24'
- title: Convex Optimization
  authors: Stephen Boyd and Lieven Vandenberghe
  url: https://openlibrary.org/works/OL16921774W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Find the input that makes a function as small or as large as possible, possibly under constraints. Many statistical methods amount to choosing an objective and then optimizing it.
