---
id: entropy
type: concept
title: Entropy
level: core
part_of:
- information-theory
requires:
- to: random-variable
  strength: essential
  why: It is a property of a random variable's distribution.
- to: expectation
  strength: essential
  why: It is the expected value of $-\log_2 p(X)$.
related_to:
- to: meaning-of-uncertainty
  label: quantifies
  why: It measures how much uncertainty a distribution contains, without deciding what probabilities mean.
- to: thermodynamic-entropy
  label: shares its formula with
  why: Statistical mechanics uses Shannon's expression, up to a constant, for a distribution over microscopic states. Whether the two therefore measure the same thing is still argued over.
influenced:
- to: language-model
  why: Shannon estimated the entropy of English by predicting its next letter.
- to: mind-as-computation
  why: Psychologists of the 1950s borrowed from information theory to measure what the mind can handle.
- to: limited-attention
  why: Psychologists of the 1950s borrowed from communication engineers the idea of a channel with a limited capacity.
used_in:
- to: requisite-variety
  why: Variety can be measured in bits, which ties regulation to information.
year: 1948
references:
- title: 'Chapter 1: information measures, entropy and divergence'
  authors: Information Theory, Spring 2016, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/resources/mit6_441s16_chapter_1/
  covers: Covers the definition, when it is zero and when it is largest.
  checked: '2026-12-24'
- title: A Mathematical Theory of Communication
  authors: C. E. Shannon, Bell System Technical Journal (1948)
  url: https://doi.org/10.1002/j.1538-7305.1948.tb01338.x
  covers: The original paper.
  confirmed: '2026-12-24'
- title: Elements of Information Theory
  authors: Thomas M. Cover and Joy A. Thomas
  url: https://openlibrary.org/works/OL21500808W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

The average uncertainty of a random variable, $H(X)=-\sum_x p(x)\log_2 p(x)$, in bits. It is largest when all outcomes are equally likely and zero when the outcome is certain.
