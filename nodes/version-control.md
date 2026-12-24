---
id: version-control
type: method
title: Version Control
level: detail
part_of:
- software-engineering
requires:
- to: graph
  strength: helpful
  why: The history in Git is a directed acyclic graph of versions.
addresses:
- to: managing-complexity
  why: It keeps parallel work by many people coherent.
related_to:
- to: prototyping
  label: makes safe
  why: Experiments cost little when any change can be undone.
---

Record every change to a set of files, with its author and reason, so that work can be combined, compared and undone.
