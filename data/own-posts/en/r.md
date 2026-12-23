---
title: RDB — The Backbone of Data
genre: data
---

RDB is not merely a storage technology. It is a formal system built on mathematics — specifically set theory and predicate logic — that gives data structure, integrity, and meaning. Understanding why RDB is designed the way it is requires understanding the mathematical principles it is grounded in.


## 1 What Is a Relational Database?


A relational database is a system for organizing data as **relations** — a term borrowed directly from mathematics. A relation is a set of tuples sharing the same attributes, and every table in an RDB is precisely this.


The model was formalized by E.F. Codd in 1970 in his landmark paper _A Relational Model of Data for Large Shared Data Banks_, and its mathematical foundation has remained unchanged ever since.


## 2 Set Theory — The Mathematical Backbone


RDB operations are, at their core, **set operations**. A table is a set; a query is a transformation of sets.


| Set Theory                   | Relational Model (Codd) | RDBMS (Implementation) |
| ---------------------------- | ----------------------- | ---------------------- |
| Set                          | Relation                | Table                  |
| Element                      | Tuple                   | Row / Record           |
| Component / Dimension        | Attribute               | Column                 |
| Domain                       | Domain                  | Data Type              |
| Cardinality (size of set)    | Cardinality             | Row count              |
| Arity (number of components) | Degree                  | Column count           |
| Subset                       | Selection (σ)           | WHERE clause           |
| Projection                   | Projection (π)          | SELECT (columns)       |
| Union                        | Union (∪)               | UNION                  |
| Intersection                 | Intersection (∩)        | INTERSECT              |
| Difference                   | Difference (−)          | EXCEPT / MINUS         |
| Cartesian Product            | Cartesian Product (x)   | CROSS JOIN             |


Three properties of sets carry over directly into how RDB behaves:

- **No duplicates** — A set contains each element at most once. This is the mathematical justification for primary keys.
- **No inherent order** — Sets are unordered. A table has no "natural" row order unless explicitly sorted; any apparent order is an artifact of the engine, not a guarantee.
- **Membership is defined by value** — A tuple belongs to a relation if and only if it satisfies the defining predicate. This is the basis of the WHERE clause.

## 3 Relational Algebra — The Formal Query Language Beneath SQL


Before SQL existed, Codd defined **relational algebra** — a closed system of operations on relations that always produces another relation. SQL is a practical surface language built on top of this algebra.


| Algebraic Operation   | SQL Counterpart  | What It Produces                                                                            |
| --------------------- | ---------------- | ------------------------------------------------------------------------------------------- |
| Selection (σ)         | WHERE            | Rows satisfying a condition                                                                 |
| Projection (π)        | SELECT (columns) | Columns of interest                                                                         |
| Union (∪)             | UNION            | Rows from either relation                                                                   |
| Difference (−)        | EXCEPT           | Rows in one but not the other                                                               |
| Cartesian Product (x) | CROSS JOIN       | All row combinations                                                                        |
| Join (⋈)              | JOIN             | All row combinations (Cartesian product), then filtered to rows satisfying a join condition |
| Rename (ρ)            | AS (alias)       | Relation with renamed attributes                                                            |


The key insight: **every SQL query is a composition of algebraic operations**, and every intermediate result is itself a valid relation. This closure property is what makes complex queries composable and predictable.


## 4 Declarative by Design


RDB queries are **declarative**, not procedural. The query expresses _what_ the desired result is, not _how_ to compute it.


```sql
-- Declare the desired set: customers located in Tokyo
SELECT * FROM customers WHERE city = 'Tokyo';
```


The database engine determines the execution plan — whether to use an index, how to scan, how to join. This separation of _what_ from _how_ is a direct consequence of the mathematical model: you define a set by its membership predicate, not by an algorithm.


This contrasts with procedural paradigms where the programmer explicitly iterates, branches, and accumulates.


## 5 Normalization — Mathematical Rules for Data Integrity


Database normalization is not a convention or best practice born from intuition. It is a set of **mathematically defined conditions** that eliminate redundancy and prevent anomalies.


| Normal Form | Condition                                       | What It Eliminates                           |
| ----------- | ----------------------------------------------- | -------------------------------------------- |
| 1NF         | All attributes are atomic; no repeating groups  | Structural ambiguity                         |
| 2NF         | No partial dependency on a composite key        | Update anomalies from partial key dependence |
| 3NF         | No transitive dependency on a non-key attribute | Redundancy from indirect dependencies        |
| BCNF        | Every determinant is a candidate key            | Remaining anomalies 3NF misses               |


Each normal form is a provable constraint. A schema either satisfies it or it does not — there is no gray area. This is what makes normalization **principled**.


## 6 Why RDB Is Called "Principled"


Many technologies are designed pragmatically — from trial and error, from convention, from what worked in practice. RDB is different: it was derived from a formal mathematical theory first, and implemented second.


This means:

- **Correctness is provable** — Whether a schema is normalized, whether a query is semantically valid, whether a transaction preserves integrity — all of these can be formally verified against the mathematical model.
- **Design decisions have rigorous justification** — The reason to avoid NULL in a primary key, to eliminate transitive dependencies, to represent relationships via foreign keys — none of these are arbitrary conventions. Each follows from the underlying theory.
- **Behavior is predictable** — Because the model is closed under relational algebra, query results are deterministic and composable. There are no hidden side effects.

This is the sense in which RDB is called _principled_: it is not just a useful tool, but a **formal system with well-defined semantics**.


## 7 Summary


RDB earns its place as the backbone of data not by accident, but by design.


| Property              | Basis                             |
| --------------------- | --------------------------------- |
| Tables as sets        | Set theory                        |
| No duplicate rows     | Set uniqueness -> Primary keys     |
| No inherent row order | Set unorderedness                 |
| Query operations      | Relational algebra                |
| SQL is declarative    | Mathematical predicate definition |
| Normalization rules   | Formal dependency theory          |
| Integrity constraints | Provable axioms                   |


Every design decision in RDB traces back to a mathematical principle. That is what makes it not just useful, but **theoretically sound** — and why it has remained the dominant model for structured data for over five decades.

## database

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

## Database Keys

A **key** is a column or set of columns that uniquely identifies each row in a table. Keys are the foundation of relational integrity — they ensure that every record is addressable, and they define how tables relate to one another.


---


## Simple Key


A simple key (also called a single-column key) is a primary key composed of exactly one column. That single column alone is sufficient to uniquely identify every row in the table.


**Characteristics:**

- Only one column carries the uniqueness constraint
- Straightforward to reference in foreign keys and JOIN conditions
- Normalization analysis is simpler: partial dependencies (the concern of 2NF) cannot exist, because there is no subset of a single column
- Commonly implemented as an auto-incrementing integer (`id`) or a UUID

**Example:**


```sql
CREATE TABLE users (
  id    INT          PRIMARY KEY,  -- simple key
  name  VARCHAR(100) NOT NULL,
  email VARCHAR(255) UNIQUE
);
```


Here, `id` alone uniquely identifies each user. No other column or combination is needed.


**When to use:**

- When the entity has a natural or surrogate single-column identifier
- When you want to keep foreign key references lean (one column to reference)
- In most standard OLTP tables — users, products, orders, etc.

---


## Composite Key


A composite key (also called a compound key or multi-column key) is a primary key composed of two or more columns. No single column in the set is unique on its own; uniqueness is guaranteed only by the combination.


**Characteristics:**

- Two or more columns together form the uniqueness constraint
- Partial dependencies become possible — a non-key column may depend on only a subset of the composite key, which violates 2NF
- Foreign keys referencing this table must include all columns of the composite key
- Naturally expresses many-to-many relationships when used in junction tables

**Example:**


```sql
CREATE TABLE order_items (
  order_id    INT NOT NULL,
  product_id  INT NOT NULL,
  quantity    INT NOT NULL,
  unit_price  DECIMAL(10, 2) NOT NULL,
  PRIMARY KEY (order_id, product_id)  -- composite key
);
```


Neither `order_id` nor `product_id` is unique alone — one order contains many products, and one product appears in many orders. Only the combination `(order_id, product_id)` uniquely identifies each line item.


**When to use:**

- In junction tables (associative tables) that resolve many-to-many relationships
- When the natural identity of a row is inherently multi-dimensional
- When you want the key itself to enforce a business constraint (e.g., a student can enroll in each course only once)

---


## Comparison


|                         | Simple Key                      | Composite Key                               |
| ----------------------- | ------------------------------- | ------------------------------------------- |
| Number of columns       | 1                               | 2 or more                                   |
| Partial dependency risk | None (2NF always satisfied)     | Possible — must be checked                  |
| Foreign key complexity  | Single column reference         | Multi-column reference                      |
| Typical use case        | Entity tables (users, products) | Junction tables, multi-dimensional identity |
| Common implementation   | Auto-increment integer, UUID    | Natural column combinations                 |


---

## Database Normalization

Normalization is the process of eliminating **data redundancy** to prevent **update anomalies**, grounded in **dependency theory**.

## Update Anomalies

Update anomalies are the class of errors that arise from redundant data storage. There are three kinds.

### Modification anomaly

When the same fact is stored in multiple rows, updating it in one row without updating the others produces contradictory data.


### Deletion anomaly

Deleting a row to remove one fact inadvertently destroys other facts stored in the same row.

### Insertion anomaly

A fact cannot be recorded until another, unrelated fact exists to accompany it in the same row.

## Dependency Theory

Normalization uses dependency theory as its analytical tool — identifying which structural dependencies cause redundancy, then decomposing the relation to remove them.

### Functional dependency (X -> Y)

A set of attributes X functionally determines Y if every tuple with the same value of X also has the same value of Y. Functional dependencies are the basis for 1NF through BCNF.

### Multivalued dependency (X ->> Y)

X multidetermines Y if the set of Y-values associated with any X-value is independent of all other attributes in the relation. Multivalued dependencies are the basis for 4NF.


### Join dependency

A relation has a join dependency when it can be losslessly decomposed into three or more projections and reconstructed by joining them. Join dependencies generalize multivalued dependencies and are the basis for 5NF.


## Normal Forms

### UNF — Unnormalized Form

A relation that has not been normalized at all — it may contain repeating groups, nested structures, or multi-valued cells with no defined primary key.

<details>
<summary>Breaking it down</summary>

Think of a spreadsheet where one cell holds a comma-separated list of phone numbers, or where columns like `Phone1`, `Phone2`, `Phone3` repeat the same kind of data side by side. There is no consistent structure, and no reliable way to identify a single row. UNF is simply the raw, unprocessed state — the starting point before any cleanup begins.


</details>


### 1NF — First Normal Form


Every cell holds exactly one atomic value, and the table has a well-defined primary key.

<details>
<summary>Breaking it down</summary>

If a `Tags` column stores `"red, blue, green"` in one cell, that is a 1NF violation — you cannot query or join against individual tags reliably. The fix is to split those values into separate rows. Similarly, repeating column groups like `Phone1`, `Phone2`, `Phone3` must be collapsed into a child table. Once every cell is indivisible and every row is uniquely identifiable, the relation is in 1NF.


</details>


### 2NF — Second Normal Form


Every non-key attribute depends on the whole primary key, not just part of it.

<details>
<summary>Breaking it down</summary>

2NF only bites when the primary key is composite (made of two or more columns). Suppose the key is `(OrderID, ProductID)` and one column stores `CustomerName`. If `CustomerName` is determined by `OrderID` alone — regardless of which product — it does not belong in this table. Move it to an `Orders` table keyed by `OrderID` alone. If your primary key is a single column, 2NF is automatically satisfied.


</details>


### 3NF — Third Normal Form


No non-key attribute is determined by another non-key attribute.

<details>
<summary>Breaking it down</summary>

Imagine `EmployeeID → DepartmentID → DepartmentName`. Here `DepartmentName` is not directly tied to `EmployeeID` — it is only reachable through `DepartmentID`, which is itself a non-key column. That chain is a transitive dependency, and 3NF forbids it. The fix is to pull `DepartmentID → DepartmentName` into its own `Departments` table. Each non-key fact should hang directly off the key, with no intermediate hops.


</details>


### BCNF — Boyce–Codd Normal Form


For every non-trivial functional dependency X -> Y, X must be a superkey — no exceptions.

<details>
<summary>Breaking it down</summary>

3NF has a small loophole: it allows a non-superkey to determine a prime attribute (a column that belongs to some candidate key). BCNF closes that loophole entirely. A classic example: in `(Student, Course, Instructor)`, if each instructor teaches only one course then `Instructor → Course` holds — but `Instructor` is not a superkey. BCNF is violated. The trade-off is that decomposing to BCNF can make it impossible to enforce some constraints within a single table, which is why 3NF is sometimes preferred in practice.


</details>


### 4NF — Fourth Normal Form


No non-trivial multivalued dependency exists unless its determinant is a superkey.

<details>
<summary>Breaking it down</summary>

A multivalued dependency (X ->> Y) means the set of Y-values for a given X is completely independent of every other attribute. Consider `(Employee, Skill, Language)` where an employee can have any combination of skills and languages, with neither list depending on the other. Storing all `(Skill, Language)` pairs per employee creates redundant rows even though no functional dependency is broken. 4NF says: split independent multi-valued facts into separate tables — `(Employee, Skill)` and `(Employee, Language)`.


</details>


### 5NF — Fifth Normal Form


Every join dependency in the relation is implied by its candidate keys.

<details>
<summary>Breaking it down</summary>

5NF addresses situations where a table can be losslessly split into three or more smaller tables and then perfectly reconstructed by joining them back — and that decomposition is not forced by the keys alone. The textbook example is a `(Supplier, Part, Project)` table governed by a three-way business rule: a supplier provides a part for a project only if each binary combination (supplier–part, supplier–project, part–project) independently holds. Violating 5NF means redundant rows sneak in through this ternary constraint. In practice, 5NF violations are rare and hard to spot without deep domain knowledge.


</details>


## Key Taxonomy


The four axes below classify the **logical properties** of a key. They are orthogonal to one another and orthogonal to the simple/composite distinction — a full description of any key requires both dimensions.


### Axis 1 — Minimality: Does the key contain only the columns it needs?


Relationship: **Candidate key ⊂ Superkey**. All candidate keys are superkeys, but not all superkeys are candidate keys.


### Axis 2 — Role: Which candidate key is active, and which are not?


| Term              | Definition                                                                                                                                                      |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Superkey**      | Any set of columns that uniquely identifies every row. May contain more columns than necessary. Every key is a superkey by definition.                          |
| **Candidate key** | A superkey with no redundant columns — removing any single column would break uniqueness. This is the minimal form. Every table has at least one candidate key. |


| Term              | Definition                                                                                                                                                 |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Primary key**   | The one candidate key chosen to be the official row identifier for the table. Cannot contain NULL values. Each table has exactly one.                      |
| **Alternate key** | Any candidate key that was not chosen as the primary key. Still enforces uniqueness (typically via a UNIQUE constraint) but is not the primary identifier. |


Relationship: **Primary key** and **Alternate key** are MECE — together they partition the full set of candidate keys with no overlap.


### Axis 3 — Origin: Does the key's value come from the real world, or is it invented?


| Term              | Definition                                                                                                                                                                              |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Natural key**   | A key whose value is derived from real-world data that already exists in the domain — for example, an email address, a national ID number, or an ISBN. Meaningful outside the database. |
| **Surrogate key** | An artificial key generated solely for database purposes — for example, an auto-incrementing integer or a UUID. Carries no business meaning.                                            |


Relationship: **Natural key** and **Surrogate key** are MECE — every key is either derived from the domain or invented, with no overlap.


### Axis 4 — Scope: Does the key identify rows within its own table, or does it reference another table?


| Term            | Definition                                                                                                                                                                                                                                                     |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Foreign key** | A column (or set of columns) in one table whose values must match the primary key (or a unique key) of another table. Enforces referential integrity across tables. A foreign key is not a key of its own table — it is a reference to a key in another table. |


## Mathematical Exposition

## 0 Mathematical Foundations


### 0.1 Formal Definition of a Relation


A **domain** is a set of values.


$D_1, D_2, \ldots, D_n : \text{the domain of each attribute}$


A **relation schema** $R$ is a finite set of attributes:


$R = \{A_1, A_2, \ldots, A_n\}$


A **relation (instance)** $r(R)$ is a finite subset of the Cartesian product:


$r(R) \subseteq D_1 \times D_2 \times \cdots \times D_n$


A **tuple** $t \in r(R)$ is a mapping from each attribute to its domain:


$t: R \rightarrow \bigcup_{i=1}^n D_i \quad \text{s.t.} \quad t(A_i) \in D_i$


The **projection** of a tuple onto an attribute set $X \subseteq R$:


$t[X] = \{(A, t(A)) \mid A \in X\}$


---


### 0.2 Formal Definition of Functional Dependency


For attribute sets $X, Y \subseteq R$:


$X \rightarrow Y \iff \forall t_1, t_2 \in r(R): t_1[X] = t_2[X] \Rightarrow t_1[Y] = t_2[Y]$


**Trivial FD:** $Y \subseteq X \Rightarrow X \rightarrow Y$ (always holds)


**Non-trivial FD:** $X \rightarrow Y$ where $Y \not\subseteq X$


---


### 0.3 Armstrong's Axioms


A **sound and complete** inference system for functional dependencies:


**A1 (Reflexivity):** $Y \subseteq X \Rightarrow X \rightarrow Y$


**A2 (Augmentation):** $X \rightarrow Y \Rightarrow XZ \rightarrow YZ \quad (XZ = X \cup Z)$


**A3 (Transitivity):** $X \rightarrow Y,\ Y \rightarrow Z \Rightarrow X \rightarrow Z$


Derived rules:


$X \rightarrow Y,\ X \rightarrow Z \Rightarrow X \rightarrow YZ \quad \text{(Union)}$


$X \rightarrow YZ \Rightarrow X \rightarrow Y,\ X \rightarrow Z \quad \text{(Decomposition)}$


$X \rightarrow Y,\ WY \rightarrow Z \Rightarrow WX \rightarrow Z \quad \text{(Pseudo-transitivity)}$


---


### 0.4 Attribute Closure and FD Closure


**Attribute closure** $X^+$**:**


$X^+ = \{A \mid X \rightarrow A \text{ is derivable from } F\}$


Fixed-point algorithm:


$X^+_0 = X, \quad X^+_{i+1} = X^+_i \cup \{A \mid \exists (V \rightarrow W) \in F: V \subseteq X^+_i, A \in W\}$


**FD closure** $F^+$**:** $F^+ = \{X \rightarrow Y \mid Y \subseteq X^+\}$


---


### 0.5 Definition of Keys


**Superkey** $K$: $K \rightarrow R$ (i.e., $K^+ = R$)


**Candidate Key** $K$: $K \rightarrow R$ and $\nexists K' \subsetneq K: K' \rightarrow R$ (minimal superkey)


**Non-prime attribute:** an attribute not contained in any candidate key


**Prime attribute:** an attribute contained in at least one candidate key


---


## First Normal Form (1NF)


### Formal Definition


A relation $r(R)$ is in **1NF** if and only if:


$\forall A_i \in R,\ \forall t \in r(R): t(A_i) \in D_i \quad \text{where } D_i \text{ is an atomic domain}$


**An atomic domain satisfies:**


$D_i \neq \mathcal{P}(S),\quad D_i \neq S^*,\quad D_i \neq \text{Rel}(S)$


(i.e., not a power set, not a sequence, not a nested relation)


### Decomposition Operation


A tuple $t$ with a non-atomic value $t(A) = \{v_1, \ldots, v_k\}$ is expanded into:


$t \mapsto \{t_1, \ldots, t_k\} \quad \text{where } t_j[A] = v_j,\ t_j[R \setminus \{A\}] = t[R \setminus \{A\}]$


---


## Second Normal Form (2NF)


### Formal Definition


**Full functional dependency:**


$X \xrightarrow{f} Y \iff X \rightarrow Y \quad \text{and} \quad \nexists X' \subsetneq X: X' \rightarrow Y$


**Partial functional dependency:**


$X \xrightarrow{p} Y \iff X \rightarrow Y \quad \text{and} \quad \exists X' \subsetneq X: X' \rightarrow Y$


**2NF condition:**


$\forall A \in R \setminus \text{CK},\ \forall K \in \mathcal{CK}: K \xrightarrow{f} A$


(Every non-prime attribute is fully functionally dependent on every candidate key)


### Lossless Decomposition Condition


Either $R_1 \cap R_2 \rightarrow R_1$ or $R_1 \cap R_2 \rightarrow R_2$ must hold.


$r(R) = \pi_{R_1}(r) \bowtie \pi_{R_2}(r)$


---


## Third Normal Form (3NF)


### Formal Definition


**Transitive functional dependency:**


$X \rightarrow Z$ is transitive $\iff \exists Y$ s.t. $X \rightarrow Y,\ Y \not\rightarrow X,\ Y \rightarrow Z,\ Z \not\subseteq X,\ Z \not\subseteq Y$


**General formal definition of 3NF:**


$\forall (X \rightarrow A) \in F^+,\ A \notin X \Rightarrow \left( X \text{ is a superkey} \right) \lor \left( A \text{ is a prime attribute} \right)$


**Canonical cover** $F_c$**:** $F_c \equiv F$ with single attributes on the right-hand side, no extraneous attributes on the left, and no redundant FDs.


Unlike BCNF, 3NF always **guarantees a dependency-preserving decomposition**.


---


## Boyce-Codd Normal Form (BCNF)


### Formal Definition


$\forall (X \rightarrow Y) \in F^+,\ Y \not\subseteq X \Rightarrow X^+ = R \quad \text{(X is a superkey)}$


BCNF eliminates the exception in 3NF that allows $A$ to be a prime attribute.


### Difference from 3NF — Example


Given $R = \{A, B, C\}$ with candidate keys $\{A,B\}$ and $\{B,C\}$, and $A \rightarrow C$:

- $A$ is not a superkey: $A^+ = \{A,C\} \neq R$
- $C$ is a prime attribute: it belongs to candidate key $\{B,C\}$

-> **Satisfies 3NF** ($C$ is prime) / **Violates BCNF** ($A$ is not a superkey)


$\text{BCNF} \subsetneq \text{3NF}$


Decomposition into BCNF **does not guarantee dependency preservation** (the primary reason practitioners often stop at 3NF).


---


## Fourth Normal Form (4NF)


### Formal Definition of Multivalued Dependency (MVD)


Let $Z = R \setminus XY$:


$X \twoheadrightarrow Y \iff \forall t_1, t_2 \in r(R): t_1[X] = t_2[X] \Rightarrow \exists t_3 \in r(R):$


$t_3[X] = t_1[X],\quad t_3[Y] = t_1[Y],\quad t_3[Z] = t_2[Z]$


"When $X$ values are equal, the set of $Y$ values and the set of $Z$ values exist **independently**."


**Relationship between FD and MVD:** $X \rightarrow Y \Rightarrow X \twoheadrightarrow Y$ (FD is a special case of MVD)


**Fagin's Theorem (equivalence of MVD and lossless decomposition):**


$X \twoheadrightarrow Y \iff r(R) = \pi_{XY}(r) \bowtie \pi_{XZ}(r)$


### Formal Definition of 4NF


$\forall (X \twoheadrightarrow Y) \in D^+,\ Y \not\subseteq X,\ XY \neq R \Rightarrow X^+ = R$


### MVD Inference Rules


$X \twoheadrightarrow Y \Rightarrow X \twoheadrightarrow R \setminus XY \quad \text{(Complementation)}$


$X \twoheadrightarrow Y,\ X \twoheadrightarrow Z \Rightarrow X \twoheadrightarrow Y \cup Z \quad \text{(Union)}$


$X \twoheadrightarrow Y,\ Y \twoheadrightarrow Z \Rightarrow X \twoheadrightarrow Z \setminus Y \quad \text{(Pseudo-transitivity)}$


---


## Fifth Normal Form (5NF)


### Formal Definition of Join Dependency (JD)


For $R_1, R_2, \ldots, R_k \subseteq R$ with $\bigcup_i R_i = R$:


$\bowtie\{R_1, R_2, \ldots, R_k\} \iff r(R) = \pi_{R_1}(r) \bowtie \pi_{R_2}(r) \bowtie \cdots \bowtie \pi_{R_k}(r)$


**Relationship between MVD and JD:**


$X \twoheadrightarrow Y \iff \bowtie\{XY,\ X(R \setminus Y)\} \quad \text{(a 2-way JD is equivalent to an MVD)}$


JD generalizes MVD to k-way splits ($k \geq 3$).


### Formal Definition of 5NF (PJNF)


$\forall \bowtie\{R_1,\ldots,R_k\} \in JD^+: \text{trivial} \lor \forall i,\ R_i \supseteq K \text{ for some candidate key } K$


---


## Sixth Normal Form (6NF)


### Problem Setting: Temporal Databases


**Temporal relation:**


$r^T(R) \subseteq D_1 \times \cdots \times D_n \times \mathbb{T} \times \mathbb{T} \quad \text{(where $[t_s, t_e)$ is a valid-time interval)}$


In temporal data, splitting time intervals breaks ordinary join dependencies:


$\pi_{XY}(r^T) \bowtie \pi_{XZ}(r^T) \neq r^T$


### Formal Definition of 6NF


$r(R) \text{ is in 6NF} \iff |R \setminus K| \leq 1 \quad \text{(at most one non-prime attribute)}$


### Decomposition Form


A schema $R(K, A_1, \ldots, A_n, T_s, T_e)$ is decomposed into:


$R_i(K, A_i, T_s, T_e) \quad \forall i = 1, \ldots, n$


Since 5NF cannot guarantee temporal consistency (snapshot equivalence), 6NF becomes necessary.


---


## Summary: The Hierarchy of Normal Forms


$\text{6NF} \subsetneq \text{5NF} \subsetneq \text{4NF} \subsetneq \text{BCNF} \subsetneq \text{3NF} \subsetneq \text{2NF} \subsetneq \text{1NF}$


| Normal Form | Constraint Type                                          | Formal Condition                                            |               |         |
| ----------- | -------------------------------------------------------- | ----------------------------------------------------------- | ------------- | ------- |
| 1NF         | Domain constraint                                        | $D_i$ is atomic                                             |               |         |
| 2NF         | FD constraint (no partial dependency)                    | $\nexists K' \subsetneq K: K' \rightarrow A$                |               |         |
| 3NF         | FD constraint (no transitive dependency, with exception) | $X \rightarrow A \Rightarrow X$ is SK $\lor$ $A$ is prime   |               |         |
| BCNF        | FD constraint (no exception)                             | $X \rightarrow A \Rightarrow X$ is SK                       |               |         |
| 4NF         | MVD constraint                                           | $X \twoheadrightarrow Y \Rightarrow X$ is SK                |               |         |
| 5NF         | JD constraint                                            | All $\bowtie\{R_i\}$ are trivial or contain a candidate key |               |         |
| 6NF         | Temporal JD constraint                                   | $`\                                                         | R setminus K\ | leq 1`$ |


### Trade-offs


$\text{Higher normalization} \uparrow \Rightarrow \begin{cases} \text{Redundancy} \downarrow \\ \text{Update anomalies} \downarrow \\ \text{JOIN cost} \uparrow \\ \text{Query complexity} \uparrow \end{cases}$


In practice, schemas are typically designed to **3NF or BCNF**, with intentional **denormalization** applied as needed to meet performance requirements.

## Table Relationships

In a relational database, tables rarely exist in isolation. A **relationship** defines how rows in one table correspond to rows in another. Relationships are enforced through **foreign keys** — a column in one table that references the primary key of another.

There are three fundamental relationship types, classified by the cardinality between the two sides.

## One-to-One (1:1)

A single row in Table A corresponds to exactly one row in Table B, and vice versa. Neither side can have more than one matching row on the other side.

**How it is implemented:** A foreign key is placed on either side, and a `UNIQUE` constraint is added to that foreign key column to prevent multiple rows from referencing the same parent row.


**When to use it:**

- Splitting a wide table for performance reasons (keeping rarely accessed columns in a separate table)
- Isolating sensitive data (e.g., storing credentials separately from user profiles)
- Representing optional extensions of an entity (e.g., a user may or may not have a billing profile)

**Example:** Each user has at most one passport record; each passport record belongs to exactly one user.


```sql
CREATE TABLE users (
  id    INT PRIMARY KEY,
  name  VARCHAR(100) NOT NULL
);

CREATE TABLE passports (
  id       INT PRIMARY KEY,
  user_id  INT UNIQUE NOT NULL,  -- UNIQUE enforces the 1:1 constraint
  number   VARCHAR(50) NOT NULL,
  FOREIGN KEY (user_id) REFERENCES users (id)
);
```


| Cardinality | Parent side | Child side |
| ----------- | ----------- | ---------- |
| 1:1         | 0 or 1 row  | 0 or 1 row |


---


## One-to-Many (1:N)


A single row in Table A can correspond to many rows in Table B, but each row in Table B corresponds to exactly one row in Table A. This is the most common relationship type in relational databases.


**How it is implemented:** A foreign key is placed on the "many" side (Table B), referencing the primary key of the "one" side (Table A). No `UNIQUE` constraint is added to the foreign key, allowing multiple rows to reference the same parent.


**When to use it:**

- Any entity that owns a collection of subordinate records
- Parent-child hierarchies

**Example:** One user can place many orders; each order belongs to exactly one user.


```sql
CREATE TABLE users (
  id    INT PRIMARY KEY,
  name  VARCHAR(100) NOT NULL
);

CREATE TABLE orders (
  id       INT PRIMARY KEY,
  user_id  INT NOT NULL,  -- no UNIQUE: many orders can share the same user_id
  amount   DECIMAL(10, 2) NOT NULL,
  FOREIGN KEY (user_id) REFERENCES users (id)
);
```


| Cardinality | Parent side | Child side     |
| ----------- | ----------- | -------------- |
| 1:N         | 1 row       | 0 or more rows |


---


## Many-to-Many (M:N)


A single row in Table A can correspond to many rows in Table B, and a single row in Table B can also correspond to many rows in Table A. This relationship cannot be represented directly with a single foreign key on either side.


**How it is implemented:** A third table — called a **junction table** (also: associative table, bridge table, or linking table) — is introduced. It holds two foreign keys, one referencing each of the two tables, and its primary key is typically the composite of those two foreign keys.


**When to use it:**

- Any relationship where both sides can have multiple counterparts
- Enrollment, tagging, membership, role assignment, etc.

**Example:** One student can enroll in many courses; one course can have many students.


```sql
CREATE TABLE students (
  id    INT PRIMARY KEY,
  name  VARCHAR(100) NOT NULL
);

CREATE TABLE courses (
  id    INT PRIMARY KEY,
  title VARCHAR(100) NOT NULL
);

-- Junction table
CREATE TABLE enrollments (
  student_id  INT NOT NULL,
  course_id   INT NOT NULL,
  enrolled_at DATE NOT NULL,
  PRIMARY KEY (student_id, course_id),  -- composite key
  FOREIGN KEY (student_id) REFERENCES students (id),
  FOREIGN KEY (course_id)  REFERENCES courses  (id)
);
```


The junction table can carry its own attributes — in this case, `enrolled_at` records when the enrollment occurred.


| Cardinality | Side A         | Side B         |
| ----------- | -------------- | -------------- |
| M:N         | 0 or more rows | 0 or more rows |

## Summary

| Relationship | Cardinality | Foreign Key Placement     | Unique Constraint on FK   |
| ------------ | ----------- | ------------------------- | ------------------------- |
| One-to-One   | 1 : 1       | Either side               | Yes                       |
| One-to-Many  | 1 : N       | The "many" side           | No                        |
| Many-to-Many | M : N       | Junction table (both FKs) | No (composite PK instead) |


## Self-Referencing Relationships

A table can also relate to itself. This is called a **self-referencing** (or recursive) relationship, and is used to model hierarchies within a single entity type.

**Example:** An employee table where each employee may have a manager — who is also an employee.

```sql
CREATE TABLE employees (
  id         INT PRIMARY KEY,
  name       VARCHAR(100) NOT NULL,
  manager_id INT,  -- references another row in the same table
  FOREIGN KEY (manager_id) REFERENCES employees (id)
);
```

The top-level row (the CEO, or root node) has `manager_id = NULL`, indicating no parent.

| Pattern              | Description                                                          |
| -------------------- | -------------------------------------------------------------------- |
| Self-referencing 1:N | Tree / hierarchy (org chart, file system, category tree)             |
| Self-referencing M:N | Graph (social network, dependency graph) — requires a junction table |

## Transactions

A **transaction** is a logical unit of work that groups one or more database operations. Everything in this directory answers the same question at five widening scopes: what a transaction guarantees, how it ends, how it survives a crash, how it coexists with other transactions, and how it spans machines.

The five layers are the classification axis for this directory, and each depends on the one before it. An outcome is only meaningful given atomicity; recovery only replays committed outcomes; concurrency control only matters once outcomes interleave; distributed coordination only arises once a single outcome spans nodes.

| Layer | Concern | File |
| --- | --- | --- |
| 0 | Foundational concept — what a transaction is, ACID | `acid.md` |
| 1 | Outcome control — commit and rollback | `commit-rollback.md` |
| 2 | Failure recovery — roll-forward | `roll-forward.md` |
| 3 | Concurrency control — shared and exclusive locks | `locks.md` |
| 4 | Distributed coordination — 2-phase commit | `two-phase-commit.md` |

## Concept Map

```
Transaction
├── Outcome Control
│   ├── Commit         → save permanently
│   └── Rollback       → discard changes
├── Recovery
│   └── Roll-forward   → replay after crash
├── Concurrency
│   ├── Shared Lock    → read only, shareable
│   └── Exclusive Lock → read/write, exclusive
└── Distribution
    └── 2-Phase Commit → atomic across nodes
```

## Related

The SQL surface for these concepts — `BEGIN`, `COMMIT`, `ROLLBACK`, `SAVEPOINT` — is the TCL sublanguage, documented in `../SQL/tcl.md`.

---

# What Is a Transaction

A **transaction** is a logical unit of work that groups one or more database operations. It follows the **ACID** properties:

- **Atomicity** — All operations succeed together, or none of them do.
- **Consistency** — The database moves from one valid state to another.
- **Isolation** — Concurrent transactions do not interfere with each other.
- **Durability** — Once committed, changes persist even after a system crash.

> Think of a transaction as a "contract" between the application and the database.

---

# Commit and Rollback

Commit and rollback are the two possible **endings** of a transaction — the layer that controls its outcome.

## Commit

- Finalizes all changes made during the transaction.
- Writes changes permanently to the database.
- Once committed, the changes cannot be undone by normal rollback.

## Rollback

- Cancels all changes made during the transaction.
- Restores the database to the state it was in before the transaction began.
- Triggered manually (application-level) or automatically (on error or deadlock).

| Action | Outcome |
| --- | --- |
| Commit | Changes are saved permanently |
| Rollback | Changes are discarded |

---

# Roll-forward

Roll-forward is a **recovery mechanism** used after a system crash.

## How It Works

1. The DB restores from the last known good **backup**.
2. It then **replays** committed transactions recorded in the **transaction log** (WAL — Write-Ahead Log).
3. The DB is brought up to the state it was in just before the crash.

## Rollback vs. Roll-forward

|  | Rollback | Roll-forward |
| --- | --- | --- |
| Trigger | Explicit cancel / error during TX | Crash recovery |
| Direction | Undo changes | Redo committed changes |
| Scope | Within a single transaction | Across many transactions |

> Roll-forward answers: *"What committed work was lost due to a crash?"*

---

# Locks

When multiple transactions run simultaneously, **locks** prevent data conflicts.

## Shared Lock (S-Lock)

- Allows **reading** the data.
- Multiple transactions can hold a shared lock on the same resource **simultaneously**.
- Blocks any exclusive lock (i.e., no writes allowed while shared locks exist).

## Exclusive Lock (X-Lock)

- Allows **reading and writing** the data.
- Only **one** transaction can hold an exclusive lock on a resource at a time.
- Blocks all other locks — both shared and exclusive.

## Compatibility Matrix

|  | S-Lock requested | X-Lock requested |
| --- | --- | --- |
| **S-Lock held** | OK Compatible | NG Blocked |
| **X-Lock held** | NG Blocked | NG Blocked |

> Rule of thumb: *Readers can share; writers need exclusive access.*

## Deadlock

A deadlock occurs when two transactions each hold a lock the other needs. The DB resolves this by rolling back one of the transactions automatically.

---

# 2-Phase Commit (2PC)

2PC is a protocol used when a **single transaction spans multiple nodes** (e.g., microservices, sharded databases).

## Why It Exists

In a distributed system, you cannot issue a simple `COMMIT` because each node is independent. 2PC ensures **all-or-nothing** atomicity across nodes.

## The Two Phases

**Phase 1 — Prepare (Voting)**

1. The **Coordinator** sends a `PREPARE` message to all **Participants**.
2. Each Participant checks if it can commit (validates, locks resources, writes to log).
3. Each Participant replies with `VOTE-YES` or `VOTE-NO`.

**Phase 2 — Commit or Abort (Decision)**

- If **all** Participants vote YES -> Coordinator sends `COMMIT` to all.
- If **any** Participant votes NO -> Coordinator sends `ABORT` (rollback) to all.

## Message Flow

```
Coordinator          Participant A     Participant B
    |--- PREPARE -------->|                 |
    |--- PREPARE ----------------->         |
    |<-- VOTE YES --------|                 |
    |<-- VOTE YES ----------------->        |
    |--- COMMIT --------->|                 |
    |--- COMMIT ----------------->          |
```

## Known Limitation

2PC has a **blocking problem**: if the Coordinator crashes after Phase 1, Participants are left in an uncertain "prepared" state until recovery. This is addressed by 3PC or Paxos/Raft-based protocols in modern systems.

## 3-step database design processs

```yaml
layout: '@layout/Layout.astro'
```

## 概念設計(3-Step Database Design Process)
現実世界->（データ構造抽出、モデル化）->概念モデル
This step involves creating a high-level data model that captures the main entities, attributes, and relationships in the database
**Entity-Relationship (ER) diagram**を作る概念データモデルの作成
実世界のデータをその意味や関係を崩さず。

### E-R model

概念データモデルの作成は、実世界のデータをその意味や関係を崩さずに行う。対応関係と主キー・外部キーの設計はここで固める。

## 論理設計
概念モデル->データベースで表現可能な形式にする->論理モデル
The logical design step refines the conceptual model into a logical schema. This schema is a detailed representation that includes table structures, primary and foreign keys, normalization of the database, and constraints but still remains independent of the specific database management system (DBMS) or physical considerations. The logical design is aligned with the **Conceptual Schema (Logical Level)**, similar to the conceptual design, but goes deeper into defining the logical details.
### 正規化

## 物理設計
論理モデル->実装する具体的な設計->物理モデル
In the physical design step, the logical schema is transformed into a physical schema that defines how the data will be stored in a specific DBMS. This includes decisions on file organization, indexing strategies, partitioning, clustering, and other performance optimization techniques. The physical design corresponds to the **Internal Schema (Physical Level)** of the 3-layer schema architecture.

# 3-layer schema architecture
まず、三つのスキーマを列挙します。スキーマとは、「概念」という意味ですが、この言葉の意味はあまり気にしなくて良いです。「データベースを設計・運営する中で三つのことを分けて頭に入れておくといいよ」という先人からのメッセージだと思ってください。
## 物理的スキーマ
## 概念スキーマ
## 外部スキーマ

物理的スキーマがあって、その外側にデータ同士の関係があって、最も外側に簡単に変えられる**外部スキー**マがある。
(also known as the **ANSI/SPARC architecture** (proposed by the American National Standards Institute's Standards Planning and Requirements Committee))
## External Schema (View Level)
ビュー
Represenpts how different user groups or applications view the data. Each external schema provides a tailored view of the database, including only the data relevant to a specific user group or application. This level offers data abstraction and security by hiding certain data from certain users.
## Conceptual Schema (Logical Level)
Provides a community user view. This level describes the logical structure of the entire database, including the entities, attributes, and relationships. It abstracts the database structure from the underlying physical storage details and focuses on the data requirements and constraints of the organization.
## Internal Schema (Physical Level)
Describes how the data is physically stored in the database. This level deals with physical storage structures, access methods, file organization, indexing, and other low-level details necessary for efficient data storage and retrieval.

---

# Database practice

A toy schema used to practice designing tables and foreign-key relationships, split into three sub-exercises: `clerk-db-practice`, `commodity-db-practice`, and `purchase-db-practice`.

## clerk db-practice

| Name | Tags |
| --- | --- |
| Sato | |
| Suzuki | |
| Takahashi | |

## commodity db-practice

| Name | Price |
| --- | --- |
| pen | 100 |
| eraser | 70 |
| pencil | 10 |

## purchase db-practice

Links a purchase to the clerk who handled it, by ID (foreign key into `clerk-db-practice`).

| ID | clerk db-practice |
| --- | --- |
| 1 | Suzuki |
| 2 | |
| 3 | |

---

# Database Index

In the context of databases, an **index** is a data structure that enhances the speed of data retrieval operations on a database table. Think of it like an index in a book, which allows you to quickly find the page number associated with a specific topic or keyword without having to read through every page. 

### Key Points About Database Indexes

1. **Purpose**: The primary purpose of a database index is to improve query performance by reducing the amount of data the database management system (DBMS) needs to scan to find the desired results. This is particularly useful for large tables where a full table scan (reading every row) would be very slow.

2. **Structure**: Database indexes are typically implemented using data structures like **B-trees** (or their variants, like B+ trees) or **hash tables**. 
   - **B-trees** are balanced tree data structures that keep data sorted and allow for efficient insertion, deletion, and search operations.
   - **Hash tables** use a hash function to map keys to specific locations in a table, making them very fast for exact match queries but less efficient for range queries.

3. **Types of Indexes**:
   - **Primary Index**: Built on a primary key. Each table can have only one primary index, and it uniquely identifies each row in the table.
   - **Secondary (or Non-Clustered) Index**: An additional index created on a table column that is not the primary key. A table can have multiple secondary indexes.
   - **Clustered Index**: Organizes the physical storage of data in the table according to the index key. A table can have only one clustered index because it determines the physical order of the data.
   - **Unique Index**: Ensures that all values in the indexed column(s) are unique. It can be created on any column to enforce uniqueness.
   - **Full-Text Index**: Optimized for querying large text fields. It supports full-text queries like searching for words or phrases in text columns.
   - **Bitmap Index**: Used in data warehousing for columns with low cardinality (few distinct values). It uses bitmaps and is efficient for complex queries with many AND/OR conditions.

4. **How Indexes Work**: When a query is executed, the DBMS uses the index to quickly locate the rows that match the query conditions. Instead of scanning every row, the DBMS follows the index to find the matching rows directly, thus saving time and resources.

5. **Trade-offs**: While indexes significantly improve read operations (such as `SELECT` queries), they can have some downsides:
   - **Increased Storage**: Indexes require additional disk space. More indexes mean more storage is used.
   - **Slower Write Operations**: Indexes need to be updated every time data in the indexed columns is modified. This can make `INSERT`, `UPDATE`, and `DELETE` operations slower.
   - **Maintenance**: Indexes can become fragmented over time and may need to be rebuilt or reorganized periodically to maintain performance.

6. **Index Selection**: Choosing the right index depends on the specific queries that the database needs to support. For example:
   - Use a **clustered index** for columns that are frequently searched with range queries (e.g., date ranges).
   - Use a **hash index** for exact match queries on unique columns.
   - Use a **full-text index** for text-heavy columns where full-text searches are required.

### Practical Example

Imagine a table `Customers` with columns `CustomerID` (Primary Key), `Name`, `Email`, and `City`. If you frequently query customers based on their `Email`, you might create a secondary index on the `Email` column. This would allow the DBMS to quickly locate the specific customers using their email without scanning the entire table.

Would you like to know more about any specific type of database index or how to implement them in a specific DBMS like SQL Server, MySQL, or PostgreSQL?
