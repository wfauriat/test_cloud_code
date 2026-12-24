---
id: public-key-cryptography
type: method
title: Public-Key Cryptography
level: standard
part_of:
- security
requires:
- to: one-way-function
  strength: essential
  why: It relies on operations that are hard to reverse without the secret key.
- to: adversarial-security
  strength: essential
  why: It is designed to resist an eavesdropper.
- to: modular-arithmetic
  strength: helpful
  why: Classic schemes such as RSA compute with remainders of very large numbers.
addresses:
- to: adversarial-security
  why: It protects confidentiality and authenticity over open networks.
related_to:
- to: quantum-computing
  label: threatened by
  why: A large quantum computer could break the schemes most widely used today.
---

Use a pair of keys: one published for encrypting, one kept secret for decrypting. Two people can then communicate privately without having shared a secret beforehand. It also makes digital signatures possible.
