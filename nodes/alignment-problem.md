---
id: alignment-problem
type: problem
title: Alignment Problem
level: standard
part_of:
- artificial-intelligence
- ethics
requires:
- to: optimization
  strength: essential
  why: The difficulty comes from optimising an imperfect objective.
- to: utility
  strength: helpful
  why: What we want is often modelled as a utility or reward function.
specializes:
- to: what-ought-we-do
  why: It requires saying which values a system should serve.
- to: getting-what-we-meant
  why: It is the question asked of machines capable enough to exploit any gap in what we said.
related_to:
- to: requirement
  label: extreme case of
  why: A requirement that is wrong or incomplete is met faithfully, with bad results.
- to: control-dilemma
  label: sharp case of
  why: The goals of a system are easiest to change before anyone can see how it will behave at scale.
- to: shaping-or-shaped
  label: makes urgent
  why: A capable system may come to steer the aims it was meant to serve.
- to: program-correctness
  label: harder form of
  why: Both ask whether a system does what was meant, but here the intention is much harder to write down.
---

Make a capable system pursue what we actually want. Stated objectives are usually incomplete, and a strong optimiser can satisfy the letter of an objective while defeating its purpose.
