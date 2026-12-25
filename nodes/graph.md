---
id: graph
type: concept
title: Graph
level: core
part_of:
- discrete-mathematics
- algorithms
requires:
- to: set
  strength: essential
  why: It is a set of nodes and a set of pairs of nodes.
embodies:
- to: abstraction
  why: It keeps only which things are connected.
equivalent_to:
- to: relation
  why: A directed graph on a set is the same information as a relation on it.
references:
- title: 'Chapter 5: graph theory'
  authors: Mathematics for Computer Science, Fall 2010, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/mit6_042jf10_chap05/
  covers: Covers the definition of a graph, and directed edges.
  checked: '2026-12-24'
- title: Graph Theory
  authors: Reinhard Diestel
  url: https://openlibrary.org/works/OL20667591W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

A set of nodes joined by edges, with or without direction. It describes anything made of things and relations between them: roads, networks, dependencies, or this knowledge graph. How the connections are arranged matters in itself: a few highly connected nodes can carry a disease, a rumour or a failure to all the rest.
