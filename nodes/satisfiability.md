---
id: satisfiability
type: problem
title: Boolean Satisfiability
level: detail
part_of:
- theory-of-computation
requires:
- to: boolean-algebra
  strength: essential
  why: The formula is a Boolean expression.
- to: np-completeness
  strength: helpful
  why: It is the original example of an NP-complete problem.
specializes:
- to: what-can-be-computed
  why: It is a standard case of a problem easy to check but apparently hard to solve in general.
---

Given a logical formula, is there an assignment of true and false that makes it true? It was the first problem shown to be NP-complete, yet modern solvers handle many very large practical cases.
