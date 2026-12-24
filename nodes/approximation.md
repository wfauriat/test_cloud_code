---
id: approximation
type: idea
title: Approximation
level: core
part_of:
- analysis
addresses:
- to: tractability
  why: It trades exactness for a simpler object with controlled error.
used_in:
- to: local-to-global
  why: The local picture is commonly a linear or polynomial approximation.
references:
- title: 'Chapter 3: interpolation'
  authors: Introduction to Numerical Analysis, Spring 2012, MIT OpenCourseWare
  url: https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/resources/mit18_330s12_chapter3/
  covers: Covers one main case, polynomial approximation, and its error.
  checked: '2026-12-24'
- title: Approximation Theory and Approximation Practice
  authors: Lloyd N. Trefethen
  url: https://openlibrary.org/works/OL20285964W
  covers: A standard book on the subject.
  confirmed: '2026-12-24'
---

Replace an intractable object with a simpler one while controlling the error. Limits, derivatives, numerical methods and large-sample statistics all follow this pattern.
