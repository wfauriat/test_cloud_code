---
id: hash-table
type: method
title: Hash Table
level: detail
part_of:
- algorithms
requires:
- to: data-structure
  strength: essential
  why: It is a data structure for looking up values by key.
- to: function
  strength: essential
  why: A hash function maps keys to positions.
embodies:
- to: trade-off
  why: It spends memory, and gives up ordering, to gain speed.
related_to:
- to: one-way-function
  label: related tool
  why: Cryptographic hash functions are a stricter relative, also required to resist deliberate attack.
used_in:
- to: git
  why: Git stores and finds objects by a hash of their content.
---

Compute from each key the place where its value should be stored, so that finding it takes about the same time on average however many items there are.
