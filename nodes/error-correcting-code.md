---
id: error-correcting-code
type: method
title: Error-Correcting Codes
level: detail
part_of:
- information-theory
requires:
- to: channel-capacity
  strength: helpful
  why: The theorem states what the best codes can achieve.
- to: function
  strength: essential
  why: A code is a mapping from messages to longer codewords.
embodies:
- to: robustness
  why: The message survives a limited amount of damage.
analogous_to:
- to: redundancy
  why: Both add more than is strictly needed so that partial failure can be tolerated.
---

Add structured redundancy to a message so that errors can be detected and corrected. Used in storage, mobile communication and deep-space transmission.
