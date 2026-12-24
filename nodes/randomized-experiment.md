---
id: randomized-experiment
type: method
title: Randomised Experiment
level: core
part_of:
- causal-inference
- statistical-inference
requires:
- to: confounding
  strength: essential
  why: Randomisation is a way of removing confounding.
- to: intervention
  strength: essential
  why: The experimenter sets the treatment.
addresses:
- to: causal-identification
  why: It makes a simple comparison of groups causally meaningful.
used_in:
- to: hypothesis-testing
  why: Random assignment itself can supply the distribution needed for a test.
analogous_to:
- to: verification-and-validation
  why: Both must ask whether a result holds outside the conditions that were tested.
references:
- title: Causal Models
  authors: Christopher Hitchcock, Stanford Encyclopedia of Philosophy
  url: https://plato.stanford.edu/entries/causal-models/
  covers: Covers why randomisation removes other influences on treatment.
  checked: '2026-12-24'
- title: The Design of Experiments
  authors: Ronald Aylmer Fisher
  url: https://openlibrary.org/works/OL1153859W
  covers: A classic work on the subject.
  confirmed: '2026-12-24'
---

Assign the treatment by chance, so that the groups differ systematically only in the treatment received. Its conclusions may not carry over to people or conditions outside the study.
