---
id: database-index
type: method
title: Database Index
level: detail
part_of:
- data-management
requires:
- to: data-structure
  strength: essential
  why: It is a data structure kept alongside the data.
- to: relational-model
  strength: helpful
  why: It is most commonly used to speed up queries on tables.
embodies:
- to: trade-off
  why: Faster reads are paid for with slower writes and extra storage.
---

An auxiliary structure, often a balanced tree, that finds matching records without reading the whole table. It speeds up reading and slows down writing.
