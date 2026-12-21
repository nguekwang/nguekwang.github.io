---
title: database
genre: data
---

https://www.freecodecamp.org/japanese/news/connect-python-with-sql/


design database



manipulate table 



# classification of database

## 1 Relational DB

## 2 Hierarchical DB

## 3 Network DB

## Query languages
### Hierarchical Databases

DL/1 (Data Language/1) — used with IBM's IMS (Information Management System)
  - Navigates parent-child tree structures using PCBs (Program Communication Blocks)
  - Commands: GU (Get Unique), GN (Get Next), GNP (Get Next within Parent), ISRT, DLET, REPL
  - Procedural — you navigate the tree manually, record by record

  GU    PATIENT (PATNO = '12345')
  GNP   VISIT

  No declarative "give me all X" — you walk the hierarchy step by step.

### Network Databases

  CODASYL DML — defined by the CODASYL committee for COBOL-based network DBs (e.g., IDMS)
  - Navigates sets (owner-member relationships, i.e., named edges in the graph)
  - Commands: FIND, FETCH, STORE, MODIFY, ERASE, CONNECT, DISCONNECT

  MOVE '12345' TO PATIENT-ID
  FIND ANY PATIENT
  FIND FIRST MEMBER WITHIN PATIENT-VISIT-SET

  Again, fully procedural cursor-style navigation.

  Key contrast with SQL

  ┌──────────────┬───────────────────────┬────────────────────────┐
  │              │ Hierarchical/Network  │       Relational       │
  ├──────────────┼───────────────────────┼────────────────────────┤
  │ Style        │ Procedural (navigate) │ Declarative (describe) │
  ├──────────────┼───────────────────────┼────────────────────────┤
  │ Unit of work │ One record at a time  │ Set-based              │
  ├──────────────┼───────────────────────┼────────────────────────┤
  │ Path         │ Hard-coded in code    │ Optimizer decides      │
  └──────────────┴───────────────────────┴────────────────────────┘

  This is exactly why Codd's relational model was revolutionary — SQL lets you describe what you want without specifying how to traverse
  the data.
