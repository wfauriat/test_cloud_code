---
id: software-testing
type: method
title: Software Testing
level: standard
part_of:
- software-engineering
requires:
- to: program-correctness
  strength: essential
  why: It looks for violations of correctness.
addresses:
- to: program-correctness
  why: It finds errors cheaply, without proving that none remain.
analogous_to:
- to: falsificationism
  why: A passed test does not prove the program right, while one failed test proves it wrong.
---

Run a program on chosen inputs and compare the results with what is expected. Dijkstra's remark still holds: testing can show the presence of bugs, never their absence.
