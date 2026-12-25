---
id: concurrency
type: problem
title: Concurrency
level: standard
part_of:
- computer-systems
requires:
- to: algorithm
  strength: essential
  why: Several algorithms run at the same time and interact.
- to: operating-system
  strength: helpful
  why: Operating systems are where the problem was first met in earnest.
specializes:
- to: managing-complexity
  why: The number of possible interleavings quickly exceeds what anyone can examine.
---

Coordinate activities that overlap in time and share data. Results can depend on tiny differences in timing, so errors may appear rarely and be hard to reproduce. One remedy is the transaction: a group of operations that takes effect entirely or not at all.
