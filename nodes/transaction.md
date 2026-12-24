---
id: transaction
type: concept
title: Transaction
level: detail
part_of:
- data-management
requires:
- to: concurrency
  strength: essential
  why: It protects against interference between simultaneous operations.
addresses:
- to: concurrency
  why: It lets each user reason as if working alone.
embodies:
- to: robustness
  why: A failure leaves the data in a consistent state.
---

A group of operations that takes effect entirely or not at all, even if the system crashes halfway or others are working on the same data.
