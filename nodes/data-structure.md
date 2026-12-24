---
id: data-structure
type: concept
title: Data Structure
level: standard
part_of:
- algorithms
requires:
- to: algorithm
  strength: essential
  why: It is judged by the algorithms that operate on it.
embodies:
- to: trade-off
  why: Speed in one operation is paid for in another, or in memory.
- to: abstraction
  why: Its users need only its operations, not its internal layout.
references:
- title: 'Lecture 2: data structures'
  authors: Introduction to Algorithms, Spring 2020, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec2/
  covers: Covers interfaces, and which operations each structure makes fast.
  checked: '2026-12-24'
- title: Introduction to Algorithms
  authors: Thomas H. Cormen, Charles E. Leiserson and Ronald L. Rivest
  url: https://openlibrary.org/works/OL4781294W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

A way of organising data in memory so that certain operations are fast. Every choice favours some operations at the expense of others. Hash tables and indexes, for example, find items quickly at the cost of extra memory.
