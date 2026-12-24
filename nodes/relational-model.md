---
id: relational-model
type: concept
title: Relational Model
level: core
part_of:
- data-management
requires:
- to: set
  strength: essential
  why: A relation is a set of rows.
- to: relation
  strength: essential
  why: A table is a relation in the mathematical sense.
embodies:
- to: abstraction
  why: Queries do not depend on how the data are stored.
---

Store data as tables, that is, as mathematical relations, and state what is wanted, not how to find it. The system then chooses an efficient way to compute the answer.
