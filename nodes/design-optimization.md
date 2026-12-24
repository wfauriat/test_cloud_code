---
id: design-optimization
type: method
title: Design Optimization
level: detail
part_of:
- engineering-design
requires:
- to: optimization
  strength: essential
  why: It casts design as an optimization problem.
- to: requirement
  strength: essential
  why: Requirements become constraints and objectives.
- to: mathematical-model
  strength: essential
  why: Candidate designs are evaluated with a model.
- to: pareto-optimality
  strength: helpful
  why: With several objectives, the result is a set of Pareto-optimal designs.
addresses:
- to: design-problem
  why: It searches a parametrised family of designs.
embodies:
- to: trade-off
  why: Constraints and competing objectives must be balanced.
---

Describe a design by variables, state an objective and constraints, and search for the best combination numerically. The result is only as good as the model and the objective chosen.
