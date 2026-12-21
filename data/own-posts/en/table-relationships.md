---
title: Table Relationships
genre: data
---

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
