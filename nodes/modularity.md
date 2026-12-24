---
id: modularity
type: idea
title: Modularity
level: core
part_of:
- engineering-design
- systems-and-complexity
- software-engineering
addresses:
- to: tractability
  why: It replaces one large problem with several smaller, nearly independent ones.
- to: managing-complexity
  why: Each part can be understood without understanding the others in full.
analogous_to:
- to: linearity
  why: Both let a whole be handled through its parts; linearity does so exactly, modularity by design.
---

Divide a system into parts that interact only through limited, well-defined interfaces. Each part can then be understood, built and changed largely on its own.
