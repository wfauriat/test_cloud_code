---
id: type-system
type: concept
title: Type System
level: standard
part_of:
- software-engineering
requires:
- to: programming-language
  strength: essential
  why: It is part of the definition of a language.
- to: set
  strength: helpful
  why: A type can be pictured, to a first approximation, as a set of values.
addresses:
- to: program-correctness
  why: It rules out whole classes of errors automatically.
---

Rules that classify the values in a program and reject operations that make no sense, such as adding a number to a customer. Many errors are thus caught before the program runs.
