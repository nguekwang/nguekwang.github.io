---
title: Database Normalization
genre: data
---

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
