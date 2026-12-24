---
id: operating-system
type: concept
title: Operating System
level: standard
part_of:
- computer-systems
requires:
- to: stored-program-computer
  strength: essential
  why: It manages the resources of such a machine.
embodies:
- to: abstraction
  why: Files and processes hide the details of disks and processors.
addresses:
- to: managing-complexity
  why: Programs need not know about each other or about the hardware.
related_to:
- to: layered-architecture
  label: a layer in
  why: It stands between the hardware and the applications.
---

The software that shares a machine's processor, memory and devices among programs, and gives each the impression of having the machine to itself.
