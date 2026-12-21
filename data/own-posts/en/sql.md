---
title: SQL
genre: data
---

### SQL (Structured Query Language)

SQL is divided into four sublanguages, each with a distinct responsibility.

**DDL** defines the structure of the database — it creates, modifies, and drops tables, indexes, and views.

**DML** operates on the data inside those structures — selecting, inserting, updating, and deleting records.

**TCL** manages the boundaries of transactions, allowing changes made by DML to be committed permanently or rolled back as a unit.

**DCL** sits across all three layers as a permission system, controlling which users and roles are allowed to execute DDL, DML, or TCL operations in the first place.

The dependency flows in one direction: DDL must exist before DML has anything to act on, and DML must produce changes before TCL has anything to commit or roll back. DCL is the only sublanguage that does not depend on the others — it governs them all.

| Sublanguage | Full Name | Primary Responsibility | Depends On |
| --- | --- | --- | --- |
| DDL | Data Definition Language | Define and manage database object structures | — |
| DML | Data Manipulation Language | Read and write data within those structures | DDL |
| TCL | Transaction Control Language | Commit or roll back DML changes as atomic units | DML |
| DCL | Data Control Language | Grant and revoke execution rights across all layers | — (governs all) |
