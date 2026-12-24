---
id: generalization
type: problem
title: Generalization
level: core
part_of:
- statistical-learning
requires:
- to: statistical-model
  strength: essential
  why: It concerns how a fitted model behaves beyond its data.
analogous_to:
- to: problem-of-induction
  why: Both ask what entitles us to go from observed cases to unobserved ones; learning theory answers under assumptions about how data arise.
specializes:
- to: finite-vantage-point
  why: It is the question asked of a model fitted to a limited dataset.
references:
- title: Class 2
  authors: Statistical Learning Theory and Applications, Spring 2006, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/9-520-statistical-learning-theory-and-applications-spring-2006/resources/class02/
  covers: Covers empirical and expected error, and regularisation.
  checked: '2026-12-24'
- title: The Elements of Statistical Learning
  authors: Trevor Hastie, Robert Tibshirani and Jerome Friedman
  url: https://openlibrary.org/works/OL4147338W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Ensure that a model performs well on new cases, not only on the data used to fit it. Failure through fitting noise is called overfitting.
