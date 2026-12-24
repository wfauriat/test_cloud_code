---
id: reinforcement-learning
type: method
title: Reinforcement Learning
level: standard
part_of:
- artificial-intelligence
- sequential-decisions
requires:
- to: markov-decision-process
  strength: essential
  why: This is its usual formal setting.
- to: exploration-exploitation
  strength: essential
  why: A learner must balance trying and using.
- to: dynamic-programming
  strength: helpful
  why: Many of its algorithms approximate dynamic programming from samples.
addresses:
- to: exploration-exploitation
  why: It provides practical strategies for the dilemma.
embodies:
- to: feedback
  why: Behaviour is adjusted according to its observed results.
related_to:
- to: optimal-control
  label: learning counterpart of
  why: Both seek the best actions over time; here the dynamics need not be known in advance.
---

Learn how to act by trying actions and observing rewards, without being told the right answer. It has mastered board games, but often needs a great deal of experience and a carefully chosen reward.
