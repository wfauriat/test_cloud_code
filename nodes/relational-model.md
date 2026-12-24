---
id: relational-model
type: concept
title: Relational Model
level: standard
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
references:
- title: Lecture 1
  authors: Database Systems, Fall 2010, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/resources/mit6_830f10_lec01/
  covers: Covers declarative querying and data independence.
  checked: '2026-12-24'
- title: A Relational Model of Data for Large Shared Data Banks
  authors: E. F. Codd, Communications of the ACM (1970)
  url: https://doi.org/10.1145/362384.362685
  covers: The original paper.
  confirmed: '2026-12-24'
---

Store data as tables, that is, as mathematical relations, and state what is wanted, not how to find it. The system then chooses an efficient way to compute the answer.
