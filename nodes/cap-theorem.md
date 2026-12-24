---
id: cap-theorem
type: result
title: CAP Theorem
level: detail
part_of:
- computer-systems
- data-management
requires:
- to: distributed-consensus
  strength: helpful
  why: Both concern agreement in the presence of failures.
- to: network-protocol
  strength: essential
  why: It concerns systems whose messages may be lost.
addresses:
- to: competing-aims
  why: It shows that two desirable guarantees cannot be had together during a split.
embodies:
- to: trade-off
  why: Consistency is exchanged against availability.
---

When a network splits, a distributed data store cannot both answer every request and guarantee that every answer is up to date. Designers must choose which to give up while the split lasts.
