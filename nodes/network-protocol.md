---
id: network-protocol
type: concept
title: Layered Network Protocols
level: standard
part_of:
- computer-systems
requires:
- to: graph
  strength: helpful
  why: A network is a graph through which messages are routed.
embodies:
- to: modularity
  why: Layers interact only through fixed interfaces.
- to: abstraction
  why: Each layer hides how the one below delivers messages.
related_to:
- to: feedback
  label: relies on
  why: TCP adjusts its sending rate according to signs of congestion.
specializes:
- to: layered-architecture
  why: The internet protocols are a standard example of a layered design.
---

Agreed rules for exchanging messages between machines. The internet stacks them in layers, each relying only on the one below, so that a new application does not require a new network.
