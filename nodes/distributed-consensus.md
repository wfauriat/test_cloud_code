---
id: distributed-consensus
type: problem
title: Distributed Consensus
level: detail
part_of:
- computer-systems
requires:
- to: concurrency
  strength: essential
  why: The machines act at the same time without a common clock.
- to: network-protocol
  strength: essential
  why: They can communicate only by exchanging messages.
specializes:
- to: acting-before-knowing
  why: Each machine must act without being sure of the state of the others.
related_to:
- to: redundancy
  label: needed for
  why: Replicated copies are useful only if they can be kept in agreement.
---

Get several machines to agree on a value although some may fail and messages may be delayed or lost. In a fully asynchronous system no deterministic protocol can guarantee termination if even one machine may crash.
