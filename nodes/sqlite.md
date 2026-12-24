---
id: sqlite
type: tool
title: SQLite
level: detail
part_of:
- data-management
implements:
- to: database-index
  why: It stores tables and indexes as B-trees.
- to: transaction
  why: Its transactions are atomic even if the program or system crashes.
---

A small open-source relational database that runs inside the application instead of on a server.
