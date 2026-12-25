---
id: failure-prevention
type: problem
title: Preventing Failure
level: core
part_of:
- reliability-engineering
requires:
- to: requirement
  strength: essential
  why: Failure means no longer meeting a requirement.
- to: energy
  strength: helpful
  why: Much physical harm comes from energy released where it was not meant to go.
specializes:
- to: acting-before-knowing
  why: Protection must be chosen before the failures it guards against have been observed.
related_to:
- to: problem-of-induction
  label: practical case
  why: A record without accidents does not by itself show that the next period will be safe.
embodies:
- to: feedback
  why: What is learned from a failure changes the next design.
references:
- title: Accident models, STAMP, systems theory
  authors: System Safety, Spring 2016, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/16-863j-system-safety-spring-2016/resources/mit16_863js16_lecnotes2/
  covers: Covers accidents from component failure and from component interaction.
  checked: '2026-12-24'
- title: To Engineer Is Human
  authors: Henry Petroski
  url: https://openlibrary.org/works/OL112186W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Keep a system from causing harm or ceasing to work. The two differ: accidents can arise from interactions between parts even though none of them has failed. Absence of past failures is limited evidence of safety. Past failures are among the best evidence there is, whether one works back from an accident to the conditions that allowed it, or forward through the combinations of causes that could bring one about.
