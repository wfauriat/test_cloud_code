---
id: layered-architecture
type: method
title: Layered Architecture
level: standard
part_of:
- systems-and-complexity
- software-engineering
- computer-systems
requires:
- to: coupling
  strength: helpful
  why: Layers restrict which dependencies are allowed.
addresses:
- to: managing-complexity
  why: Someone writing an application need not think about transistors.
embodies:
- to: abstraction
  why: Each layer offers a simpler machine than the one beneath it.
- to: hierarchy
  why: It is a strict form of nested levels.
- to: trade-off
  why: Clarity and independence are paid for in speed and in indirection.
related_to:
- to: functionalism
  label: suggests
  why: The same program can run on very different hardware, a common analogy for minds and brains.
---

Build a system as a stack in which each layer uses only the services of the one below. In computing: transistors, logic gates, processor, operating system, programming language, application. Each layer can be replaced if its interface is kept, at some cost in performance.
