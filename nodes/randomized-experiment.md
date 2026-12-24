---
id: randomized-experiment
type: method
title: Randomised Experiment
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
related_to:
- to: hypothesis-testing
  label: justifies
  why: Random assignment itself can supply the distribution needed for a test.
- to: verification-and-validation
  label: shared concern
  why: Both must ask whether a result holds outside the conditions that were tested.
---

Assign the treatment by chance, so that the groups differ systematically only in the treatment received. Its conclusions may not carry over to people or conditions outside the study.
