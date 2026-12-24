---
id: markov-decision-process
type: concept
title: Markov Decision Process
level: core
part_of:
- sequential-decisions
requires:
- to: decision-problem
  strength: essential
  why: It chains decision problems over time.
- to: conditional-probability
  strength: essential
  why: Transitions are probabilities conditional on state and act.
- to: expectation
  strength: essential
  why: The aim is to maximise expected cumulative reward.
- to: markov-chain
  strength: helpful
  why: It is a Markov chain whose transitions depend on chosen actions.
addresses:
- to: exploration-exploitation
  why: It gives the formal setting in which the dilemma can be stated and, in principle, solved.
references:
- title: 'Lecture 1: introduction to dynamic programming'
  authors: Dynamic Programming and Stochastic Control, Fall 2015, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/6-231-dynamic-programming-and-stochastic-control-fall-2015/resources/mit6_231f15_lec1/
  covers: Covers states, controls and costs, in place of rewards.
  checked: '2026-12-24'
- title: Markov Decision Processes
  authors: Martin L. Puterman
  url: https://openlibrary.org/works/OL3904991W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

A sequence of decisions in which each act yields a reward and influences the next state. The future depends on the past only through the current state.
