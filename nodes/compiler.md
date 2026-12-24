---
id: compiler
type: concept
title: Compiler
level: standard
part_of:
- software-engineering
requires:
- to: programming-language
  strength: essential
  why: It translates between languages.
- to: finite-automaton
  strength: helpful
  why: The first stage, splitting text into words, is commonly based on automata.
embodies:
- to: abstraction
  why: It lets programmers ignore the target machine.
- to: hierarchy
  why: It connects two levels of description, and is often built as a chain of intermediate ones.
---

A program that translates programs from one language to another, usually towards the machine, while preserving their meaning and often improving their speed.
