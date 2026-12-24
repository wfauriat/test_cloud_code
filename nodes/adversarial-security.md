---
id: adversarial-security
type: problem
title: Security against Adversaries
level: core
part_of:
- security
requires:
- to: requirement
  strength: essential
  why: Security is stated as properties that must hold.
specializes:
- to: strategic-interaction
  why: Attacker and defender each respond to what the other may do.
analogous_to:
- to: failure-prevention
  why: Failures occur by chance, while attacks are chosen.
related_to:
- to: minimax
  label: calls for
  why: Designing against the worst case is natural when an opponent chooses the case.
references:
- title: 'Lecture 1: introduction, threat models'
  authors: Computer Systems Security, Fall 2014, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/6-858-computer-systems-security-fall-2014/resources/mit6_858f14_lec1/
  covers: Covers adversaries, threat models and the weakest link.
  checked: '2026-12-24'
- title: Security Engineering
  authors: Ross J. Anderson
  url: https://openlibrary.org/works/OL8229364W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Keep a system safe from someone who looks for its weakest point. Unlike accidents, attacks adapt to the defence, so average behaviour offers little comfort.
