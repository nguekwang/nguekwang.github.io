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

## SQL > DDL

## Create

DDL Create operations define new database objects.

**Commands**

| Command | Description |
|---|---|
| `CREATE TABLE IF NOT EXISTS {table_name} ({column_definitions})` | Define a new table, skipping without error if it already exists |
| `CREATE INDEX IF NOT EXISTS {index_name} ON {table_name} ({columns})` | Create an index, skipping without error if it already exists |
| `CREATE TABLE {table_name} AS SELECT {columns} FROM {source_table}` | Create a new table from the result of a query |
| `CREATE INDEX {index_name} ON {table_name} ({columns})` | Create an index on specified columns of a table |
| `CREATE VIEW {view_name} AS {select_query}` | Define a virtual table based on a SELECT query |
| `CREATE SCHEMA {schema_name}` | Create a namespace to organize database objects |
| `CREATE SEQUENCE {sequence_name}` | Define an auto-incrementing number generator |


**Clauses**

| Clause | Used in | Description |
|---|---|---|
| `AS` | `CREATE VIEW`, `CREATE TABLE {table_name} AS SELECT {columns} FROM {source_table}` | Define the query that backs the view or new table |
| `ON` | `CREATE INDEX` | Specify the table and columns the index is built on |
| `IF NOT EXISTS` | `CREATE TABLE`, `CREATE INDEX`, etc. | Skip creation without error if the object already exists |
| `CONSTRAINT` | `CREATE TABLE` | Declare a named constraint (PRIMARY KEY, FOREIGN KEY, UNIQUE, CHECK) on a column or table |
| `DEFAULT` | `CREATE TABLE` | Set the default value for a column when no value is provided on insert |
| `REFERENCES` | `CREATE TABLE` | Define the target table and column for a foreign key constraint |

**Example: CREATE TABLE**

```sql
CREATE TABLE users (
  id       INT          PRIMARY KEY,
  name     VARCHAR(100) NOT NULL,
  email    VARCHAR(255) UNIQUE,
  status   VARCHAR(20)  DEFAULT 'active',
  created_at DATE
);
```
**Example: CREATE INDEX**

```sql
CREATE INDEX idx_users_email ON users (email);
```


**Example: CREATE VIEW**


```sql
CREATE VIEW active_users AS
SELECT id, name, email
FROM users
WHERE status = 'active';
```


## Read


DDL Read operations inspect the structure of database objects.


**Commands**


| Command | Description |
|---|---|
| `SHOW TABLES` | List all tables in the current schema |
| `DESCRIBE {table_name}` / `DESC {table_name}` | Show column definitions of a table |
| `SHOW CREATE TABLE {table_name}` | Display the DDL statement used to create a table |
| `SELECT {columns} FROM INFORMATION_SCHEMA.{view_name} WHERE {condition}` | Query metadata about tables, columns, constraints |


**Clauses**


| Clause | Used in | Description |
|---|---|---|
| `FROM` | `SELECT {columns} FROM INFORMATION_SCHEMA.{view_name} WHERE {condition}` | Specify which metadata view to query |
| `WHERE` | `SELECT {columns} FROM INFORMATION_SCHEMA.{view_name} WHERE {condition}` | Filter metadata results by table name, schema, etc. |


**Example: DESCRIBE**


```sql
DESCRIBE users;
```


**Example: INFORMATION_SCHEMA**


```sql
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'users';
```


## Update


DDL Update operations modify the structure of existing database objects.


**Commands**


| Command | Description |
|---|---|
| `ALTER TABLE {table_name} ADD COLUMN {column_name} {data_type}` | Add a new column |
| `ALTER TABLE {table_name} DROP COLUMN {column_name}` | Remove a column |
| `ALTER TABLE {table_name} MODIFY {column_name} {new_data_type}` | Change a column data type or constraint |
| `ALTER TABLE {table_name} RENAME COLUMN {old_name} TO {new_name}` | Rename a column |
| `ALTER TABLE {table_name} ADD CONSTRAINT {constraint_name} {constraint_definition}` | Add a primary key, foreign key, or unique constraint |
| `ALTER TABLE {table_name} DROP CONSTRAINT {constraint_name}` | Remove a constraint |
| `RENAME TABLE {old_table_name} TO {new_table_name}` | Rename a table to a new name |
| `COMMENT ON {object_type} {object_name} IS '{comment}'` | Add or update a description on a table or column |


**Clauses**


| Clause | Used in | Description |
|---|---|---|
| `ADD COLUMN` | `ALTER TABLE` | Append a new column definition |
| `DROP COLUMN` | `ALTER TABLE` | Remove an existing column |
| `MODIFY / ALTER COLUMN` | `ALTER TABLE` | Change a column's data type or constraints |
| `RENAME COLUMN` | `ALTER TABLE` | Rename a column |
| `ADD CONSTRAINT` | `ALTER TABLE` | Attach a new constraint to the table |
| `DROP CONSTRAINT` | `ALTER TABLE` | Remove an existing constraint |
| `TO` | `RENAME TABLE` | Specify the new name for the table |


**Example: ALTER TABLE ADD COLUMN**


```sql
ALTER TABLE users ADD COLUMN age INT;
```


**Example: ALTER TABLE RENAME COLUMN**


```sql
ALTER TABLE users RENAME COLUMN name TO full_name;
```


**Example: ADD CONSTRAINT**


```sql
ALTER TABLE orders
ADD CONSTRAINT fk_user FOREIGN KEY (user_id) REFERENCES users (id);
```


## Delete


DDL Delete operations remove database objects entirely.


**Commands**


| Command | Description |
|---|---|
| `DROP TABLE IF EXISTS {table_name}` | Permanently delete a table and all its data, skipping if it does not exist |
| `DROP INDEX IF EXISTS {index_name}` | Remove an index, skipping if it does not exist |
| `DROP VIEW IF EXISTS {view_name}` | Remove a view, skipping if it does not exist |
| `DROP SCHEMA IF EXISTS {schema_name}` | Remove a schema and all objects within it, skipping if it does not exist |
| `DROP SEQUENCE IF EXISTS {sequence_name}` | Remove a sequence, skipping if it does not exist |


**Clauses**


| Clause | Used in | Description |
|---|---|---|
| `IF EXISTS` | `DROP TABLE`, `DROP VIEW`, etc. | Skip the error if the object does not exist |
| `CASCADE` | `DROP TABLE`, `DROP SCHEMA` | Automatically drop dependent objects (views, constraints) along with the target |
| `RESTRICT` | `DROP TABLE`, `DROP SCHEMA` | Prevent deletion if dependent objects exist |


**Example: DROP TABLE**


```sql
DROP TABLE IF EXISTS users;
```


**Example: DROP VIEW**


```sql
DROP VIEW IF EXISTS active_users;
```

## SQL > DML

## Notation

### DISTINCT vs ALL

| Keyword | Behavior |
|---|---|
| `DISTINCT` | Removes duplicate rows from the result |
| `ALL` (default) | Keeps all rows, including duplicates |

### Logical operators
- `... AND ...`
- `... OR ...`
- `NOT ...`

### Comparison operators

| Operator | Meaning |
|---|---|
| `A < B` | Less than |
| `A > B` | Greater than |
| `A <= B` | Less than or equal |
| `A >= B` | Greater than or equal |
| `A = B` | Equal |
| `A <> B` / `A != B` | Not equal |

### NULL predicates
- `IS NULL`
- `IS NOT NULL`

### Range / pattern predicates
- `BETWEEN _ AND _`
- `LIKE` / `NOT LIKE`

### ORDER BY
```sql
ORDER BY {column} {DESC|ASC}
```

### Aggregate functions + GROUP BY
```sql
SELECT {columns}, COUNT(*)
FROM {table}
GROUP BY {columns}
```

## CRUD

### Create

| Command | Description |
|---|---|
| `INSERT INTO {table_name} ({columns}) VALUES ({values})` | Insert one or more rows with literal values |
| `INSERT INTO {table_name} ({columns}) SELECT {columns} FROM {source_table}` | Insert rows derived from a query result |
| `INSERT INTO {table_name} DEFAULT VALUES` | Insert a single row using all column defaults |

### Read

| Phase | Written Order |
|---|---|
| 1 | `SELECT` |
| 2 | `FROM` |
| 3 | `JOIN` |
| 4 | `WHERE` |
| 5 | `GROUP BY` |
| 6 | `HAVING` |
| 7 | `ORDER BY` |
| 8 | `LIMIT` |

| Phase | Execution Order | Description |
|---|---|---|
| 1 | `FROM` | Specify the table |
| 2 | `JOIN` | Specify the tables to join |
| 3 | `ON`, `USING` | Specify the condition to join |
| 4 | `WHERE` | Filter rows |
| 5 | `GROUP BY` / Aggregate functions | Define the aggregation unit / change the record granularity |
| 6 | `HAVING` | Filter rows after change the record granularity |
| 7 | `SELECT` | Select columns |
| 8 | `ORDER BY` | Sort |
| 9 | `LIMIT` | Specify the number of rows |


#### JOINs

**How JOINs Work Under the Hood**

All JOIN types can be understood as a two-step process built on top of a CROSS JOIN.

Step 1 — Start with a CROSS JOIN.

**CROSS JOIN** returns the **Cartesian product** of both tables — every row from the left table is paired with every row from the right table. No ON condition is required or applicable.

```sql
SELECT *
FROM {table_a}
CROSS JOIN {table_b};
```

The engine begins by pairing every row in Table A with every row in Table B, producing a full Cartesian product. No condition is evaluated yet; columns from both tables are placed side by side (they are never merged — even shared column names remain as separate columns).

Step 2 — Filter rows using the `ON` clause.

Rows that satisfy the ON condition are considered matches. How non-matching rows are handled depends on the JOIN type:

| Behavior | JOIN type |
|---|---|
| Discard all non-matching rows (treat NULLs in the ON condition as non-matches) | `INNER JOIN` |
| Keep non-matching rows from the `FROM` table; fill the other side with NULL | `LEFT OUTER JOIN` |
| Keep non-matching rows from the `JOIN` table; fill the other side with NULL | `RIGHT OUTER JOIN` |
| Keep non-matching rows from **both** tables; fill the opposite side with NULL | `FULL OUTER JOIN` |
| Skip Step 2 entirely — return the raw Cartesian product | `CROSS JOIN` |

**Important: columns are never fused techniclaly**
The ON clause specifies which values to compare, but it does not merge the two columns into one. Both `A.id` and `B.id` remain in the result set. If you want only one of them, exclude the other explicitly in the `SELECT` clause.

- If columns' name are the same, `USING({column_name})` is available.
- When `LEFT JOIN`, `RIGHT JOIN`, `FULL JOIN` are done, empty colmn gets `NULL`.

```sql
-- Both id columns are present in the result
SELECT *
FROM A
LEFT JOIN B ON A.id = B.id;
-- Result columns: A.id | A.name | B.id | B.score

-- Selecting only A.id hides B.id — but does not merge them
SELECT A.id, A.name, B.score
FROM A
LEFT JOIN B ON A.id = B.id;
```

**Miscellaneous takeaways**
- Without `ON` clause, you get a cartesian product.
- Join on **indexed columns** whenever possible — it dramatically improves performance.

| JOIN Type | Returns | ON Condition Required? |
|---|---|---|
| INNER JOIN | Rows with matches in **both** tables | Yes |
| LEFT JOIN | All left rows + matched right rows (NULLs for unmatched) | Yes |
| RIGHT JOIN | All right rows + matched left rows (NULLs for unmatched) | Yes |
| FULL OUTER JOIN | All rows from both tables (NULLs for unmatched on either side) | Yes |
| CROSS JOIN | Cartesian product — every row x every row | No |
| SELF JOIN | Table joined to itself (requires aliases). Implemented via any JOIN type — commonly `LEFT JOIN` (includes unmatched rows) or `INNER JOIN` (matched rows only). | Yes |

A `JOIN` combines rows from two or more tables based on a related column between them. It is the primary way to query data spread across multiple tables in a relational database.

| | | Description |
|---|---|---|
| 1 | `INNER JOIN` | Returns only rows that have matching values in **both** tables. |
| 2 | `LEFT OUTER JOIN` | Returns **all rows from the left table**, plus matched rows from the right. Unmatched right-side rows appear as NULL. |
| 3 | `RIGHT OUTER JOIN` | Returns **all rows from the right table**, plus matched rows from the left. Unmatched left-side rows appear as NULL. |
| 4 | `FULL OUTER JOIN` | Returns **all rows from both tables**. Unmatched rows on either side appear as NULL. |
| * | `SELF JOIN` | Joins a table **to itself**. Use aliases to distinguish the two "copies". Useful for hierarchical or relational data within a single table (e.g., employees and their managers). SELF JOIN is not a separate keyword — it is implemented using any JOIN type (commonly `LEFT JOIN` or `INNER JOIN`) with the same table aliased twice. |

## Joining More Than Two Tables
Chain JOIN clauses one after another. Each JOIN links a new table to the existing result set.

## UNION
In the set theory, every element is unique in every set. Therefore, `UNION` indicates `UNION DISTINCT` by default.
```sql
SELECT {column}, {column}, ... FROM {table}
UNION
SELECT {column}, {column}, ... FROM {table}
UNION
SELECT {column}, {column}, ... FROM {table}
...
```

```sql
SELECT {column}, {column}, ... FROM {table}
UNION ALL
SELECT {column}, {column}, ... FROM {table}
UNION ALL
SELECT {column}, {column}, ... FROM {table}
...
```


## Window function

Window function = computes a value across a set of rows related to the current row, but returns one value **per row** (does not collapse rows).

Usable in: `SELECT`, `ORDER BY` only. Not allowed in `WHERE`, `HAVING`, `GROUP BY` — wrap in a subquery or CTE to filter on window results.

### OVER() clause

```sql
function() OVER (
    PARTITION BY col_any              -- optional
    ORDER BY col_any [ASC|DESC]       -- optional for some, required for others
    ROWS|RANGE BETWEEN ... AND ...    -- optional frame clause
)
```

All three sub-clauses are optional. `OVER()` with nothing inside is valid — it means "apply over the entire result set as one window."

#### PARTITION BY

| | |
|---|---|
| Present | Divides rows into independent groups; the function resets for each group |
| Absent | Entire result set is treated as one group |

Accepts: column references, expressions (same as `GROUP BY`)

```sql
-- with PARTITION BY: rank resets per department
RANK() OVER (PARTITION BY dept_varchar ORDER BY salary_int DESC)

-- without PARTITION BY: rank across all rows
RANK() OVER (ORDER BY salary_int DESC)
```

#### ORDER BY

| Function | ORDER BY required? |
|---|:---:|
| `RANK`, `DENSE_RANK`, `ROW_NUMBER` | OK |
| `LAG`, `LEAD` | OK |
| `FIRST_VALUE`, `LAST_VALUE` | optional (meaningless without it) |
| `SUM`, `COUNT`, `AVG` as window functions | optional |

#### Frame clause (ROWS / RANGE)

Defines which rows relative to the current row are included in the window. Only meaningful when `ORDER BY` is present.

```sql
ROWS|RANGE BETWEEN <start> AND <end>
```

| Boundary keyword | Meaning |
|---|---|
| `UNBOUNDED PRECEDING` | First row of the partition |
| `n PRECEDING` | `n` rows before the current row |
| `CURRENT ROW` | The current row |
| `n FOLLOWING` | `n` rows after the current row |
| `UNBOUNDED FOLLOWING` | Last row of the partition |

```sql
-- running total (default frame when ORDER BY is present)
SUM(amount_int) OVER (ORDER BY date_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)

-- 3-row moving average
AVG(price_int) OVER (ORDER BY date_date ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING)
```

`ROWS` counts physical rows; `RANGE` includes all rows with the same ORDER BY value as the current row (handles ties).

### Comparison with other function types

| | Scalar | Aggregate | Window |
|---|---|---|---|
| Looks at | 1 row | N rows -> 1 group | N rows (a window) |
| Collapses rows? | No | Yes | No |
| Returns | 1 value per input row | 1 value per group | 1 value per input row |
| Requires | — | `GROUP BY` or `SELECT` alone | `OVER (...)` |
| `WHERE` | OK | NG | NG |
| `HAVING` | OK | OK | NG |
| `SELECT` | OK | OK | OK |
| `ORDER BY` | OK | OK | OK |

### Common window functions

| Function | Signature | Synopsis | Example |
|---|---|---|---|
| `ROW_NUMBER` | `ROW_NUMBER()` | Sequential integer per row, no ties | `ROW_NUMBER() OVER (ORDER BY score_int DESC)` |
| `RANK` | `RANK()` | Rank with gaps on ties (1, 1, 3…) | `RANK() OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `DENSE_RANK` | `DENSE_RANK()` | Rank without gaps on ties (1, 1, 2…) | `DENSE_RANK() OVER (ORDER BY score_int DESC)` |
| `FIRST_VALUE` | `FIRST_VALUE(col_any)` | Value of `col` from the first row in the window | `FIRST_VALUE(score_int) OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `LAST_VALUE` | `LAST_VALUE(col_any)` | Value of `col` from the last row in the window | `LAST_VALUE(score_int) OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `LAG` | `LAG(col_any, n_int)` | Value of `col` from `n` rows before the current row | `LAG(price_int, 1) OVER (ORDER BY date_date)` |
| `LEAD` | `LEAD(col_any, n_int)` | Value of `col` from `n` rows after the current row | `LEAD(price_int, 1) OVER (ORDER BY date_date)` |


# Update
| Command | Description |
|---|---|
| `MERGE INTO {target_table} USING {source_table} ON {condition} WHEN MATCHED THEN {update_action} WHEN NOT MATCHED THEN {insert_action}` | Insert when no match exists; update when a match is found |

# Delete
| Command | Description |
|---|---|
| `DELETE FROM {table_name} WHERE {condition}` | Remove all rows one by one (transactional, slow) |


## Scalar expression

Scalar function is a subset of scalar expression. Anything that evaluates to a single value per row is a scalar expression — and all of them are usable in the same clause positions.
### Column reference

### Literal
- `'hello'`
- `42`

### Arithmetic expression
- `price * 1.1`

### Scalar function
- `UPPER(col)`
- `CONCAT(a, b)`
- `REPLACE(s, x, y)`

### Conditional expression
```sql
-- With `ELSE`
CASE
  WHEN ... THEN ... 
  WHEN ... THEN ... 
  WHEN ... THEN ... 
  ELSE ...
END

-- Without `ELSE`
CASE
  WHEN ... THEN ... 
  WHEN ... THEN ... 
  WHEN ... THEN ... 
END
```

Example — flag non-NULL values as 1:
```sql
CASE WHEN {column} IS NOT NULL THEN 1 ELSE NULL END AS {alias}
```

### COALESCE
`COALESCE(value1, value2, ...)` — returns the first non-NULL argument. Common use: substituting a default value for NULL.

```sql
COALESCE(discount, 0)
-- returns `discount` if not NULL, otherwise 0
```

### Scalar function 
Scalar function = takes one (or more) value(s) in, returns one value out — one row at a time.

Usable wherever a column name (expression) is valid: `SELECT`, `WHERE`, `ON`, `GROUP BY`, `HAVING`, `ORDER BY`, `VALUES`, `SET`.

```sql
CONCAT(s1_varchar, s2_varchar, ...)
-- Joins two or more strings into one

CONCAT('Hello', ' ', 'World')
-- 'Hello World'

s1_varchar || s2_varchar
-- avoid in MySQL — means `OR` by default

'Hello' || ' World'
-- 'Hello World'
```

```sql
SUBSTRING(s_varchar, start_int, length_int)
-- Extracts a portion of a string starting at `start`, up to `length` characters

SUBSTRING('Hello World', 7, 5)
-- 'World'
```

```sql
SPLIT_PART(s_varchar, delimiter_varchar, n_int)
-- Splits `s` by `delimiter` and returns the `n`-th part (PostgreSQL only)

SPLIT_PART('a,b,c', ',', 2)`
-- 'b'
```

```sql
REPLACE(s_varchar, from_varchar, to_varchar)
-- Replaces every occurrence of `from` with `to`

`REPLACE('foo bar foo', 'foo', 'baz')
-- 'baz bar baz'
```

```sql
UPPER(s_varchar)
LOWER(s_varchar)
-- Converts all characters to uppercase / lowercase

UPPER('hello')
-- 'HELLO'

LOWER('HELLO')
-- 'hello'

```sql
LPAD(s_varchar, len_int, fill_varchar)
RPAD(s_varchar, len_int, fill_varchar)
-- Pads `s` on the left / right with `fill` until the total length reaches `len`

LPAD('42', 5, '0')
RPAD('42', 5, '0')
-- '00042'
-- '42000'
```
```sql
CAST(s_any AS target_type)
-- Converts a value to a different data type

CAST('42' AS INT)
CAST(42 AS VARCHAR)
-- `42`'42'

## Logic
- `IN({predicate})`
- `

## SQL > DCL

## Overview — DCL Target Objects


```mermaid
graph TD
    DCL["🔐 DCL Operations"]

    DCL --> USER["👤 User\nアカウント"]
    DCL --> ROLE["🎭 Role\n権限のセット"]
    DCL --> PRIV["🗝️ Privilege\nアクセス許可"]

    USER -->|"GRANT role TO user"| ROLE
    ROLE -->|"GRANT privilege TO role"| PRIV

    PRIV --> P1["SELECT"]
    PRIV --> P2["INSERT"]
    PRIV --> P3["UPDATE"]
    PRIV --> P4["DELETE"]

    style DCL fill:#4A90D9,color:#fff
    style USER fill:#7B68EE,color:#fff
    style ROLE fill:#E8873A,color:#fff
    style PRIV fill:#5BA85A,color:#fff
```


## Create


DCL Create operations grant access privileges to users or roles.


| Command | Description |
|---|---|
| `GRANT {privilege} ON {object} TO {user_or_role}` | Give a user or role specific privileges on a database object |
| `CREATE USER {username} WITH PASSWORD '{password}'` | Create a new database user account |
| `CREATE ROLE {role_name}` | Define a named set of privileges that can be assigned to users |


**Example: GRANT**


```sql
GRANT SELECT, INSERT ON users TO analyst;
```


**Example: GRANT via ROLE**


```sql
CREATE ROLE read_only;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO read_only;
GRANT read_only TO alice;
```


## Read


DCL Read operations inspect current privileges and role assignments.


| Command | Description |
|---|---|
| `SHOW GRANTS FOR {user_or_role}` | Display privileges granted to a user or role |
| `SELECT {columns} FROM information_schema.role_table_grants WHERE {condition}` | Query privilege metadata from system catalog |


**Example: SHOW GRANTS**


```sql
SHOW GRANTS FOR analyst;
```


**Example: information_schema**


```sql
SELECT grantee, privilege_type, table_name
FROM information_schema.role_table_grants
WHERE table_name = 'users';
```


## Update


DCL Update operations modify existing user accounts or roles.


| Command | Description |
|---|---|
| `ALTER USER {username} WITH {option}` | Change a user's password or account settings |
| `ALTER ROLE {role_name} {option}` | Modify role attributes |


**Example: ALTER USER**


```sql
ALTER USER analyst WITH PASSWORD 'new_password';
```


## Delete


DCL Delete operations revoke privileges or remove users and roles.


| Command | Description |
|---|---|
| `REVOKE {privilege} ON {object} FROM {user_or_role}` | Remove specific privileges from a user or role |
| `DROP USER IF EXISTS {username}` | Delete a database user account |
| `DROP ROLE {role_name}` | Remove a role definition |


**Example: REVOKE**


```sql
REVOKE INSERT ON users FROM analyst;
```


**Example: DROP USER**


```sql
DROP USER IF EXISTS analyst;
```

## SQL > TCL

Transaction Control Language


## Create


TCL Create operations initiate a new transaction or establish a savepoint.


| Command | Description |
|---|---|
| `BEGIN` / `START TRANSACTION {isolation_level}` | Start a new transaction block |
| `SAVEPOINT {savepoint_name}` | Create a named checkpoint within a transaction |


**Example: BEGIN**


```sql
BEGIN;
INSERT INTO orders (user_id, amount) VALUES (1, 5000);
UPDATE users SET order_count = order_count + 1 WHERE id = 1;
```


**Example: SAVEPOINT**


```sql
BEGIN;
INSERT INTO orders (user_id, amount) VALUES (1, 5000);
SAVEPOINT before_update;
UPDATE users SET order_count = order_count + 1 WHERE id = 1;
```


## Read


TCL Read operations inspect the current transaction state.


| Command | Description |
|---|---|
| `SHOW TRANSACTION ISOLATION LEVEL` | Display the current isolation level setting |


**Example:**


```sql
SHOW TRANSACTION ISOLATION LEVEL;
```


## Update


TCL Update operations change the behavior or boundaries of an active transaction.


| Command | Description |
|---|---|
| `SET TRANSACTION ISOLATION LEVEL {isolation_level}` | Define isolation level (READ UNCOMMITTED / READ COMMITTED / REPEATABLE READ / SERIALIZABLE) |
| `RELEASE SAVEPOINT {savepoint_name}` | Remove a savepoint without rolling back |


**Example: SET TRANSACTION ISOLATION LEVEL**


```sql
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
BEGIN;
-- operations here
COMMIT;
```


## Delete


TCL Delete operations finalize or undo changes made within a transaction.


| Command | Description |
|---|---|
| `COMMIT` | Permanently save all changes made in the current transaction |
| `ROLLBACK` | Undo all changes made in the current transaction |
| `ROLLBACK TO SAVEPOINT {savepoint_name}` | Undo changes back to a specific savepoint, keeping the transaction open |


**Example: COMMIT**


```sql
BEGIN;
UPDATE users SET status = 'inactive' WHERE last_login < '2023-01-01';
COMMIT;
```


**Example: ROLLBACK TO SAVEPOINT**


```sql
BEGIN;
INSERT INTO orders (user_id, amount) VALUES (1, 5000);
SAVEPOINT before_update;
UPDATE users SET order_count = order_count + 1 WHERE id = 999; -- mistake
ROLLBACK TO SAVEPOINT before_update;
COMMIT; -- only the INSERT is committed
```

## Notation of SQL

## Overview
Insensitive in 
- Whitespace
  - Indentation
  - New lines
- Case

## Whitespace & Indentation

- Any amount of half-width (ASCII) spaces is treated identically — one space and ten spaces have the same effect.
- Line breaks and indentation are ignored by the engine; they exist solely for human readability.
- **Full-width (Unicode) spaces (　) are not recognized as whitespace** by most SQL engines and will cause a syntax error. They commonly appear when copying from documents or typing with a Japanese IME enabled.
- At least one half-width space is required to separate keywords from identifiers (e.g., `SELECT id` is valid; `SELECTid` is not).

## Commas

Commas are **required** to separate items in a column list, value list, or expression list. They are a syntactic element, not optional formatting.

Two conventions exist for comma placement:

```sql
-- Trailing comma (most common)
SELECT
    id,
    name,
    email
FROM users;

-- Leading comma (preferred by some for diff readability)
SELECT
    id
  , name
  , email
FROM users;
```


Both styles are syntactically valid. Choose one and apply it consistently within a project.


---


## Semicolons


| Context                                      | Semicolon required?                |
| -------------------------------------------- | ---------------------------------- |
| Single query (most environments)             | Optional                           |
| Multiple queries in one execution            | Required as a statement terminator |
| Procedural SQL (PL/pgSQL, stored procedures) | Required inside blocks             |

**Best practice:** Always append a semicolon. It prevents ambiguity, works across all environments, and is required whenever more than one statement is submitted at once.

## Quotes


| Quote type            | Use case                                                           |
| --------------------- | ------------------------------------------------------------------ |
| Single quotes `'...'` | String literals and date values (SQL standard)                     |
| Double quotes `"..."` | Identifier quoting (column/table names); **not** for string values |

```sql
-- Correct
WHERE purchased_at = '2017-07-01'

-- Avoid: double quotes for string values (fails in PostgreSQL)
WHERE purchased_at = "2017-07-01"
```


---


## WHERE Clause and AND / OR
A SQL query may contain only **one** `WHERE` clause. Multiple filter conditions must be combined with `AND` or `OR` within that single clause.

```sql
-- Incorrect: two WHERE clauses
SELECT *
FROM purchases
WHERE price = 1000
WHERE purchased_at = '2017-07-01';  -- syntax error

-- Correct: one WHERE clause with AND
SELECT *
FROM purchases
WHERE price = 1000
AND purchased_at = '2017-07-01';
```


---


## Summary Table


| Element             | Syntactically required?        | Notes                                  |
| ------------------- | ------------------------------ | -------------------------------------- |
| Indentation         | No                             | Use for readability                    |
| Number of spaces    | No (min 1 between tokens)      | Any count of half-width spaces is fine |
| Full-width spaces   | —                              | Never use; causes errors               |
| Commas              | Yes (between list items)       | Trailing or leading style both valid   |
| Semicolons          | Situational                    | Always recommended                     |
| Single quotes       | Yes (for string/date literals) | Prefer over double quotes              |
| Single WHERE clause | Yes                            | Use AND / OR for multiple conditions   |


# Alias
Available in table name, column name

## Basic Syntax
```sql
SELECT alias.column
FROM table_name alias;

-- The AS keyword is optional but improves readability
SELECT alias.column
FROM table_name AS alias;
```

## Why Use Aliases?

- **Shorter to type** — `o.order_date` instead of `orders.order_date`.
- **Disambiguate columns** — essential when two tables share a column name (e.g., both have `id` or `name`).
- **Readability** — makes long, multi-table queries easier to follow.

## When Table Names Start With the Same Letter
Using a single-character alias like `c` becomes ambiguous when multiple tables share the same initial. Here are three practical strategies.

### Strategy 1 — Use Meaningful Multi-Character Aliases (Recommended)
Choose short but descriptive abbreviations that are clearly distinct.
```sql
-- Schema
CREATE TABLE customers   (id INT, name VARCHAR(100));
CREATE TABLE categories  (id INT, name VARCHAR(100));
CREATE TABLE coupons     (id INT, code VARCHAR(50));

-- Query
SELECT cust.name, cat.name, coup.code
FROM customers  cust
JOIN categories cat  ON cust.id = cat.id
JOIN coupons    coup ON cust.id = coup.id;
```
This is the most common convention in production code.

### Strategy 2 — Use Two-Letter Abbreviations
When names are too similar for a three-letter alias to help, use the first two letters.
```sql
SELECT cu.name, ca.name, co.code
FROM customers  cu
JOIN categories ca ON cu.id = ca.id
JOIN coupons    co ON cu.id = co.id;
```


Simple and consistent, but less self-explanatory than Strategy 1.


### Strategy 3 — Use Full Table Names (No Alias)


When the query is short or is written for documentation purposes, full names remove all ambiguity.


```sql
SELECT customers.name, categories.name, coupons.code
FROM customers
JOIN categories ON customers.id = categories.id
JOIN coupons    ON customers.id = coupons.id;
```


More verbose, but leaves zero room for misreading.


---


## Comparison of Strategies


| Strategy         | Example               | Best for                            |
| ---------------- | --------------------- | ----------------------------------- |
| Meaningful alias | `cust`, `cat`, `coup` | Most situations — clear and concise |
| Two-letter alias | `cu`, `ca`, `co`      | Many similar table names            |
| Full table name  | `customers`           | Short queries or documentation      |


---


## Column Aliases


Aliases also apply to columns, especially useful when two tables have identically named columns.


```sql
SELECT
    cust.name AS customer_name,
    cat.name  AS category_name
FROM customers  cust
JOIN categories cat ON cust.id = cat.id;
```


Without `AS customer_name` and `AS category_name`, both columns would simply appear as `name` in the result, making them indistinguishable.


---


## Golden Rule

> An alias should make a query **easier to read**, not harder. If someone unfamiliar with the schema needs to look up what `c` means, the alias is doing more harm than good.

## SQL Data Types — Complete Reference

A comprehensive reference of SQL data types, organized by category. Covers both SQL standard types and major vendor-specific extensions.

---

##  Numeric Types

### Integer Types

| Type              | Size    | Range (Signed)          | Notes                               |
| ----------------- | ------- | ----------------------- | ----------------------------------- |
| `TINYINT`         | 1 byte  | -128 to 127 / 0 to 255  | MySQL-specific; not in SQL standard |
| `SMALLINT`        | 2 bytes | -32,768 to 32,767       | SQL-92 standard                     |
| `MEDIUMINT`       | 3 bytes | -8,388,608 to 8,388,607 | MySQL-specific                      |
| `INT` / `INTEGER` | 4 bytes | ~±2.1 billion           | SQL-86 standard                     |
| `BIGINT`          | 8 bytes | ~±9.2 quintillion       | For large-scale data                |

### Exact Numeric Types

| Type           | Description              | Notes                                  |
| -------------- | ------------------------ | -------------------------------------- |
| `DECIMAL(p,s)` | Fixed-point, exact       | SQL-92; essential for financial data   |
| `NUMERIC(p,s)` | Same as DECIMAL          | SQL-92; identical behavior in most DBs |
| `NUMBER(p,s)`  | Oracle's general numeric | Covers INT, FLOAT, and DECIMAL; Oracle-specific |
| `MONEY`        | Currency values          | SQL Server-specific                    |
| `SMALLMONEY`   | Smaller currency range   | SQL Server-specific                    |

### Floating-Point Types

| Type                          | Size         | Notes                                 |
| ----------------------------- | ------------ | ------------------------------------- |
| `FLOAT(n)`                    | 4 or 8 bytes | Approximate; may have rounding errors |
| `REAL`                        | 4 bytes      | Equivalent to FLOAT in most databases |
| `DOUBLE` / `DOUBLE PRECISION` | 8 bytes      | Higher precision float; approximate   |

> **Avoid floating-point types for monetary values.** Use `DECIMAL` instead.

---

##  Character & String Types

| Type          | Description             | Notes                                    |
| ------------- | ----------------------- | ---------------------------------------- |
| `CHAR(n)`     | Fixed-length string     | Padded with spaces; SQL-86               |
| `VARCHAR(n)`  | Variable-length string  | Most commonly used; SQL-92               |
| `VARCHAR2(n)` | Variable-length string  | Oracle-specific improvement over VARCHAR |
| `NCHAR(n)`    | Fixed-length Unicode    | SQL-99; for multilingual data            |
| `NVARCHAR(n)` | Variable-length Unicode | SQL-99; international applications       |
| `TEXT`        | Large text (no fixed limit) | MySQL / PostgreSQL                   |
| `TINYTEXT`    | Up to 255 bytes         | MySQL-specific                           |
| `MEDIUMTEXT`  | Up to 16 MB             | MySQL-specific                           |
| `LONGTEXT`    | Up to 4 GB              | MySQL-specific                           |
| `CLOB`        | Character Large Object  | Oracle / DB2; SQL-99 standard            |
| `STRING`      | Alias for string type   | BigQuery, Hive                           |

---

##  Date & Time Types

| Type                       | Stores                         | Notes                                  |
| -------------------------- | ------------------------------ | -------------------------------------- |
| `DATE`                     | Year, month, day               | SQL-92 standard                        |
| `TIME`                     | Hour, minute, second           | SQL-92 standard                        |
| `TIME WITH TIME ZONE`      | Time + timezone offset         | SQL-92                                 |
| `DATETIME`                 | Date + time (no timezone)      | MySQL; avoid for global apps           |
| `TIMESTAMP`                | Date + time (Unix-based)       | SQL-92; timezone-aware behavior varies |
| `TIMESTAMP WITH TIME ZONE` | Date + time + timezone         | SQL-99; recommended for global use     |
| `INTERVAL`                 | Duration / time span           | SQL-92; e.g., '3 months', '2 days'     |
| `YEAR`                     | Year only                      | MySQL-specific                         |
| `SMALLDATETIME`            | Date + time (minute precision) | SQL Server-specific                    |
| `DATETIME2`                | High-precision date + time     | SQL Server 2008+                       |
| `DATETIMEOFFSET`           | Date + time + timezone offset  | SQL Server-specific                    |

---

##  Binary Types

| Type           | Description            | Notes                                  |
| -------------- | ---------------------- | -------------------------------------- |
| `BINARY(n)`    | Fixed-length binary    | Binary equivalent of CHAR              |
| `VARBINARY(n)` | Variable-length binary | Binary equivalent of VARCHAR           |
| `BLOB`         | Binary Large Object    | Images, files, audio; SQL-99           |
| `TINYBLOB`     | Up to 255 bytes        | MySQL-specific                         |
| `MEDIUMBLOB`   | Up to 16 MB            | MySQL-specific                         |
| `LONGBLOB`     | Up to 4 GB             | MySQL-specific                         |
| `BYTEA`        | Byte array             | PostgreSQL-specific                    |
| `RAW(n)`       | Raw binary data        | Oracle-specific                        |
| `IMAGE`        | Binary data (legacy)   | SQL Server; replaced by VARBINARY(MAX) |

---

## Boolean Types

| Type               | Values              | Notes                                       |
| ------------------ | ------------------- | ------------------------------------------- |
| `BOOLEAN` / `BOOL` | TRUE / FALSE / NULL | SQL-99 standard; MySQL stores as TINYINT(1) |
| `BIT`              | 0 / 1               | SQL Server, MySQL; vendor-specific          |
| `BIT(n)`           | n-bit string        | SQL-92 standard                             |

---

##  Semi-Structured & Complex Types

_These types became prominent in the 2010s with the rise of NoSQL and big data._

| Type             | Description                                         | Supported By                                  |
| ---------------- | --------------------------------------------------- | --------------------------------------------- |
| `JSON`           | Native JSON storage                                 | MySQL 5.7+, PostgreSQL 9.2+, SQL Server 2016+ |
| `JSONB`          | Binary JSON (faster indexing)                       | PostgreSQL-specific                           |
| `XML`            | XML document storage                                | SQL:2003 standard                             |
| `ARRAY`          | Ordered list of values                              | PostgreSQL, BigQuery                          |
| `STRUCT` / `ROW` | Named, typed fields (like a record); ROW is SQL standard | BigQuery, PostgreSQL                     |
| `MAP`            | Key-value pairs                                     | BigQuery, Hive, Spark SQL                     |
| `VARIANT`        | Schema-flexible semi-structured data                | Snowflake-specific                            |
| `OBJECT`         | JSON object (schema-on-read)                        | Snowflake-specific                            |

---

##  Special & Modern Types

### Identity & Auto-increment

| Type                        | Description                | Notes                                            |
| --------------------------- | -------------------------- | ------------------------------------------------ |
| `UUID` / `UNIQUEIDENTIFIER` | 128-bit globally unique ID | PostgreSQL (UUID), SQL Server (UNIQUEIDENTIFIER) |
| `SERIAL`                    | Auto-incrementing integer  | PostgreSQL; shorthand for SEQUENCE               |
| `AUTOINCREMENT`             | Auto-incrementing integer  | SQLite                                           |
| `IDENTITY`                  | Auto-increment (standard)  | SQL:2003 via GENERATED ALWAYS AS IDENTITY        |

### Enumeration

| Type   | Description                            | Notes             |
| ------ | -------------------------------------- | ----------------- |
| `ENUM` | Predefined set of string values        | MySQL, PostgreSQL |
| `SET`  | Multiple values from a predefined list | MySQL-specific    |

### Network & Address

| Type      | Description          | Notes               |
| --------- | -------------------- | ------------------- |
| `INET`    | IPv4 or IPv6 address | PostgreSQL-specific |
| `CIDR`    | IP network address   | PostgreSQL-specific |
| `MACADDR` | MAC address          | PostgreSQL-specific |

### Spatial / Geographic

| Type         | Description                          | Notes                         |
| ------------ | ------------------------------------ | ----------------------------- |
| `GEOMETRY`   | Generic spatial data                 | PostGIS, MySQL, SQL Server    |
| `GEOGRAPHY`  | Geodetic spatial data (earth-curved) | PostGIS, SQL Server, BigQuery |
| `POINT`      | Single coordinate                    | Part of spatial type family   |
| `LINESTRING` | Sequence of points                   | Part of spatial type family   |
| `POLYGON`    | Closed shape                         | Part of spatial type family   |

### AI / Machine Learning

| Type     | Description                  | Notes                                            |
| -------- | ---------------------------- | ------------------------------------------------ |
| `VECTOR` | High-dimensional float array | pgvector (PostgreSQL), MySQL 9+, SQL Server 2025 |

_Used to store embedding vectors for similarity search in AI/ML pipelines._

### SQL Server-Specific Procedural

| Type          | Description                                    |
| ------------- | ---------------------------------------------- |
| `HIERARCHYID` | Represents a position in a tree hierarchy      |
| `TABLE`       | Table-valued variable for use in procedures    |
| `CURSOR`      | Reference to a database cursor                 |
| `SQL_VARIANT` | Stores values of various SQL Server data types |

---

##  Type Compatibility Matrix

| Category | MySQL    | PostgreSQL | SQL Server  | Oracle  | BigQuery | Snowflake |
| -------- | -------- | ---------- | ----------- | ------- | -------- | --------- |
| Integer  | OK        | OK          | OK           | OK       | OK        | OK         |
| DECIMAL  | OK        | OK          | OK           | OK       | OK        | OK         |
| VARCHAR  | OK        | OK          | OK           | OK       | OK        | OK         |
| BOOLEAN  | OK        | OK          | NG (use BIT) | NG       | OK        | OK         |
| JSON     | OK 5.7+   | OK          | OK 2016+     | OK 12c+ | OK        | OK         |
| ARRAY    | NG        | OK          | NG           | NG       | OK        | OK         |
| UUID     | NG native | OK          | OK           | NG       | NG        | OK         |
| VECTOR   | OK 9+     | OK pgvector | OK 2025      | OK 23ai | NG        | OK         |

---

##  Key Principles for Type Selection

1. **Precision over convenience** — Use `DECIMAL` for money, never `FLOAT`
2. **Unicode by default** — Prefer `NVARCHAR` / `VARCHAR` with UTF-8 collation for text
3. **Timezone awareness** — Use `TIMESTAMP WITH TIME ZONE` for global applications
4. **Smallest sufficient type** — Don't use `BIGINT` when `INT` is enough
5. **JSON vs. columns** — Prefer structured columns for queryable fields; use `JSON` only for truly flexible schemas
6. **VECTOR for AI workloads** — Use `VECTOR` types when storing ML embeddings for RAG or similarity search

---

##  Portability Notes

- Vendor-specific types are widely used in practice but are not uniformly portable across SQL implementations.
- Some types originated as vendor extensions and were later standardized in part (e.g., `JSON`, `UUID`), while others remain vendor-specific.
- When writing portable SQL, prefer standard types (SQL-92/99/2003) and avoid vendor-specific aliases.

# SQL Data Types — Historical Evolution


This page traces the history of SQL data types from the early days of relational databases to the modern era of cloud and AI.


---


## 1970s — The Birth of Relational Databases


Edgar F. Codd proposed the relational model at IBM in 1970. Early prototypes (System R, INGRES) introduced primitive support for numeric and character types — the conceptual ancestors of today's SQL types.

- Basic integer and floating-point types emerge
- Fixed-length character strings (forerunner of `CHAR`) introduced
- No formal standard yet — every vendor did things differently

---


## 1986 — SQL-86 (First ANSI Standard)


The American National Standards Institute (ANSI) published the first SQL standard.


**Core types standardized:**

- `CHAR(n)` — fixed-length character string
- `INTEGER` / `INT` — whole numbers
- `SMALLINT` — smaller integer
- `FLOAT` / `REAL` — floating-point numbers
- `DECIMAL(p,s)` / `NUMERIC(p,s)` — exact numeric
> This gave vendors a common baseline, though many extended it with proprietary types.

---


## 1989 — SQL-89 (Minor Revision)


A small update that clarified integrity constraints and fixed ambiguities. No major new data types, but it reinforced the standard.


---


## 1992 — SQL-92 (SQL2) Major Milestone


The most impactful revision. Modern SQL type systems are largely rooted here.


**New types added:**

- `VARCHAR(n)` — variable-length character string
- `DATE` — calendar date (year, month, day)
- `TIME` — time of day
- `TIMESTAMP` — date + time combined
- `INTERVAL` — duration between two points in time
- `BIT(n)` / `BIT VARYING(n)` — bit strings
- `NCHAR(n)` / `NVARCHAR(n)` — national character sets (Unicode support begins)
- `DOUBLE PRECISION` — higher-precision float
> SQL-92 became the de facto foundation. Most modern databases still align with it.

---


## 1999 — SQL-99 (SQL3)


SQL evolved from a purely relational language toward supporting object-oriented and complex data.


**New types added:**

- `BOOLEAN` — true/false values (finally standardized!)
- `BLOB` — Binary Large Object (images, files, etc.)
- `CLOB` — Character Large Object (large text)
- `ARRAY` — ordered collection of values
- `ROW` — composite/struct-like type
- `REF` — reference type (object-relational)
> PostgreSQL and Oracle began leading innovation beyond the standard.

---


## 2003 — SQL:2003


Focused on integrating SQL with XML and adding auto-generation features.


**Highlights:**

- `XML` type — native XML storage
- `GENERATED ALWAYS AS IDENTITY` — standardized auto-increment
- Multiset types introduced
- Window functions formalized (impacting how data is processed)

---


## 2006 — SQL:2006


Deepened XML integration with XQuery support. Mostly a niche update for XML-heavy use cases.


---


## 2008 — SQL:2008

- `TRUNCATE TABLE` standardized
- `FETCH FIRST n ROWS` / `OFFSET` clauses added
- Minor type refinements

---


## 2011 — SQL:2011


Introduced **temporal data** support — storing and querying historical states of data.


**New concepts:**

- `PERIOD FOR` syntax
- `AS OF SYSTEM TIME` queries
- Bi-temporal tables (application time + system time)

---


## 2010s — The NoSQL & Big Data Era


As internet-scale data exploded, relational databases faced new challenges. New platforms emerged with new type systems.


**Key shifts:**

- **JSON** support added natively (PostgreSQL 9.2 in 2012, MySQL 5.7 in 2015)
- **JSONB** (binary JSON) introduced in PostgreSQL 9.4 (2014) for faster indexing
- **ARRAY** types became practical in PostgreSQL
- Cloud warehouses (BigQuery, Redshift, Snowflake) introduced `STRUCT`, `ARRAY`, `MAP`, `VARIANT`
- `UUID` became common as a primary key type
- Spatial types (`GEOMETRY`, `GEOGRAPHY`) standardized via PostGIS

---


## 2016 — SQL:2016


Finally standardized **JSON** as part of the SQL spec.

- `JSON_VALUE()`, `JSON_QUERY()`, `JSON_TABLE()` functions
- Semi-structured data becomes a first-class citizen in the standard

---


## 2020s — Cloud, AI & Vector Era


The rise of AI and machine learning has driven a new wave of data type innovation.


**Key developments:**

- **`VECTOR`** type (pgvector extension for PostgreSQL, 2021) — stores high-dimensional embeddings for AI/ML similarity search
- Snowflake's **`VARIANT`** / **`OBJECT`** — schema-flexible semi-structured storage
- BigQuery's `JSON` native type (2022)
- Vector search capabilities added to MySQL, SQL Server, and cloud databases
- **`TIMESTAMP WITH TIME ZONE`** becomes critical for global SaaS applications

---


## Summary Timeline


| Year      | Standard / Event        | Key Types Introduced                     |
| --------- | ----------------------- | ---------------------------------------- |
| 1970s     | Codd's relational model | Conceptual integers, chars               |
| 1986      | SQL-86 (ANSI)           | CHAR, INTEGER, FLOAT, DECIMAL            |
| 1992      | SQL-92                | VARCHAR, DATE, TIME, TIMESTAMP, INTERVAL |
| 1999      | SQL-99                  | BOOLEAN, BLOB, CLOB, ARRAY, ROW          |
| 2003      | SQL:2003                | XML, IDENTITY                            |
| 2011      | SQL:2011                | Temporal / bi-temporal types             |
| 2012–2015 | Vendor innovation       | JSON, JSONB, UUID                        |
| 2016      | SQL:2016                | JSON standardized                        |
| 2021+     | AI/ML era               | VECTOR, VARIANT, OBJECT                  |

## CTE (Common Table Expression)

# Overview


A Common Table Expression (CTE) is a named, temporary result set defined at the start of a query using the `WITH` clause. It exists only for the duration of that query and can be referenced by name within the main query, just like a table.


CTEs are the primary alternative to deeply nested subqueries. They make complex queries readable by separating logic into discrete, named stages that are processed sequentially from top to bottom.


---


# Basic Syntax


```sql
WITH
  cte_name AS (
    SELECT ...
    FROM   ...
    WHERE  ...
  )
SELECT *
FROM cte_name;
```


Multiple CTEs can be chained with commas. Each subsequent CTE can reference any CTE defined above it.


```sql
WITH
  cte_a AS (
    SELECT ...
  ),
  cte_b AS (
    SELECT ...
    FROM cte_a   -- cte_a is already available
  )
SELECT *
FROM cte_b;
```


---


# Relationship to the 8-Step Execution Model


CTEs are defined before the main query and are not part of the 8 execution steps themselves. They function as a pre-processing layer: named intermediate tables that the main query can consume.


```javascript
WITH clause   →  Pre-processing layer (define named intermediate tables)
──────────────────────────────────────────────────────────────────────
① FROM        →  Specify the table (CTE names are valid here)
② JOIN / ON   →  Specify the tables to join
③ WHERE       →  Filter rows
④ GROUP BY    →  Define the aggregation unit and change record granularity
⑤ HAVING      →  Filter rows further
⑥ SELECT      →  Select columns
⑦ ORDER BY    →  Sort
⑧ LIMIT       →  Specify the number of rows
```


---


# CTE vs. Subquery — Pros and Cons


Both CTEs and subqueries allow a query to be embedded within another query. They differ across four dimensions.


## 1 Readability


Subqueries nest inside the main query and must be read from the inside out. CTEs are declared before the main query and read from top to bottom, matching the natural order of the processing steps.


```sql
-- Subquery: logic is buried inside
SELECT *
FROM (
  SELECT user_id, AVG(amount) AS avg_amount
  FROM (
    SELECT user_id, amount
    FROM orders
    WHERE status = 'completed'
  ) AS completed_orders
  GROUP BY user_id
) AS user_avg
WHERE avg_amount > 1000;

-- CTE: same logic, reads top to bottom
WITH
completed_orders AS (
  SELECT user_id, amount
  FROM orders
  WHERE status = 'completed'
),
user_avg AS (
  SELECT user_id, AVG(amount) AS avg_amount
  FROM completed_orders
  GROUP BY user_id
)
SELECT *
FROM user_avg
WHERE avg_amount > 1000;
```


**Winner: CTE**


## 2 Reusability


A subquery is anonymous and inline — if the same logic is needed twice within the same query, it must be written twice. A CTE is named and can be referenced any number of times within the same query.


**Winner: CTE**


## 3 Performance


Subqueries are fully visible to the query optimizer and can be inlined and optimized together with the main query. CTEs introduce an optimization boundary in some engines.


In PostgreSQL specifically:

- **Before version 12**: CTEs were always materialized (computed once and cached), acting as an optimization fence.
- **Version 12 and later**: The planner decides automatically. Behavior can also be controlled explicitly.

```sql
WITH cte AS MATERIALIZED (
  -- Force caching: computed once, reused on every reference
  SELECT ...
)

WITH cte AS NOT MATERIALIZED (
  -- Let the optimizer inline and optimize freely
  SELECT ...
)
```


When the same CTE is referenced multiple times, `MATERIALIZED` can reduce total computation. When referenced only once, `NOT MATERIALIZED` typically allows better optimization.


**Winner: case-by-case**


## 4 Placement and Capabilities


Subqueries can appear inside `WHERE`, `FROM`, or `SELECT`. CTEs must be declared before the main query and cannot be defined inline. However, CTEs uniquely support recursive queries via `WITH RECURSIVE`, which subqueries cannot express.


```sql
-- Recursive CTE: traverse a hierarchy
WITH RECURSIVE subordinates AS (
  SELECT id, manager_id, name
  FROM employees
  WHERE id = 1                          -- anchor: starting row

  UNION ALL

  SELECT e.id, e.manager_id, e.name
  FROM employees e
  JOIN subordinates s ON e.manager_id = s.id  -- recursive step
)
SELECT * FROM subordinates;
```


**Winner: subquery for placement flexibility; CTE for recursive queries**


## Summary Table


| Dimension | Subquery | CTE |
|---|---|---|
| Readability | Nested, inside-out | Flat, top-to-bottom |
| Reusability within query | Must repeat identical logic | Reference by name, any number of times |
| Optimizer integration | Full optimization | Boundary in older engines; controllable in PostgreSQL 12+ |
| Valid positions | `WHERE`, `FROM`, `SELECT` | Before the main query only |
| Recursive queries | Not supported | Supported via `WITH RECURSIVE` |


## When to Use Each

- Use a **subquery** when the logic is short, used only once, and lives naturally inside `WHERE` or `SELECT`.
- Use a **CTE** when the same logic is reused, nesting exceeds two levels, or recursive traversal is required.

## psql — Meta-Commands

psql meta-commands (backslash commands) are interpreted by the psql client, not sent to the PostgreSQL server. They manage the session, database catalog, query buffer, output settings, and large objects.

## Create

Commands that produce a new persistent artifact — a database object, a file on disk, or new rows in a table.

| Command | Target | Description |
|---|---|---|
| `\lo_import <file> [comment]` | Large Object | Import a local file into the database as a new large object; prints the assigned OID |
| `\w <file>` | File | Write the current query buffer to a new file |
| `\copy {table\|query} FROM <file> [opts]` | Table Rows | Bulk-insert rows from a local file into a table |

## Read

Commands that retrieve or display information without modifying any state.

### Database Catalog

`[+]` denotes an optional `+` suffix that expands the output with extra columns (e.g. size, owner, description). Example: `\dt` lists tables; `\dt+` also shows their on-disk size and comment.

| Command | Target | Description |
|---|---|---|
| `\l[+] [pattern]` | Databases | List databases (`+` shows size, tablespace, description) |
| `\d[+] [pattern]` | Any Object | Describe a table, view, index, sequence, or composite type |
| `\dt[+] [pattern]` | Tables | List tables |
| `\dv[+] [pattern]` | Views | List views |
| `\dm[+] [pattern]` | Materialized Views | List materialized views |
| `\di[+] [pattern]` | Indexes | List indexes |
| `\ds[+] [pattern]` | Sequences | List sequences |
| `\df[+] [pattern]` | Functions | List functions and procedures |
| `\sf[+] <func>` | Function | Show the full source definition of a function |
| `\sv[+] <view>` | View | Show the full definition of a view |
| `\dT[+] [pattern]` | Data Types | List data types and domains |
| `\dn[+] [pattern]` | Schemas | List schemas |
| `\db[+] [pattern]` | Tablespaces | List tablespaces |
| `\du[+] [pattern]` / `\dg[+]` | Roles | List roles (users and groups) |
| `\dp [pattern]` / `\z` | Privileges | List access privileges on tables, views, sequences |
| `\dx[+] [pattern]` | Extensions | List installed extensions |
| `\dE[+] [pattern]` | Foreign Tables | List foreign tables |
| `\des[+] [pattern]` | Foreign Servers | List foreign servers |
| `\dew[+] [pattern]` | Foreign-Data Wrappers | List foreign-data wrappers |
| `\dF[+] [pattern]` | Text Search | List text search configurations |

### Large Objects

| Command | Target | Description |
|---|---|---|
| `\lo_list` | Large Objects | List all large objects with their OIDs and comments |
| `\lo_export <loid> <file>` | Large Object | Export a large object to a local file |

### Session / Buffer / History

| Command | Target | Description |
|---|---|---|
| `\conninfo` | Connection | Show current connection (database, user, host, port) |
| `\p` | Query Buffer | Print the current query buffer |
| `\s [file]` | History | Display command history (or save to file) |
| `\set` | Variables | List all currently set psql variables |

### Execute

Commands that send a query or script to the server and display the result. The operation performed on the database depends on the SQL content, not the meta-command itself.

| Command | Target | Description |
|---|---|---|
| `\g [file\|pipe]` / `\go` | Query Buffer | Send the query buffer to the server and display results |
| `\i <file>` | Script File | Read and execute SQL commands from a file |
| `\ir <file>` | Script File | Same as `\i`; resolves the path relative to the current script |
| `\! [cmd]` | Shell | Execute a shell command and display its output |
| `\copy {table\|query} TO <file> [opts]` | Table Rows | Export query results to a local file |

## Update

Commands that modify existing session state, settings, or resources without creating or destroying them.

### Connection

| Command | Target | Description |
|---|---|---|
| `\c[onnect] [db [user [host [port]]]]` | Connection | Switch to a different database or role |
| `\password [user]` | Role Password | Change a role's password (prompts; never echoes) |

### Query Buffer

| Command | Target | Description |
|---|---|---|
| `\e [file [line]]` | Query Buffer | Open the buffer in `$EDITOR`; replace buffer with the saved result |

### Output Settings

| Command | Target | Description |
|---|---|---|
| `\a` | Alignment | Toggle between aligned and unaligned column output |
| `\H` | Format | Toggle HTML output mode |
| `\t [on\|off]` | Tuples-Only | Toggle header and footer display |
| `\x [on\|off\|auto]` | Expansion | Toggle expanded (vertical) output |
| `\pset <option> [value]` | Print Settings | Set any print option (border, format, null, etc.) |
| `\f [sep]` | Field Separator | Set the column separator for unaligned output |
| `\C [title]` | Table Caption | Set a caption string for the result table |
| `\T [attr]` | HTML Table Tag | Set attributes on the HTML `<table>` element |
| `\timing [on\|off]` | Timing | Toggle display of query execution time |
| `\o [file\|pipe]` | Output Destination | Redirect all query output to a file or pipe |

### Variables

| Command | Target | Description |
|---|---|---|
| `\set <name> <value>` | psql Variable | Create or overwrite a psql variable |
| `\setenv <name> <value>` | Env Variable | Set a shell environment variable for this session |

## Delete

Commands that remove or destroy a resource.

| Command | Target | Description |
|---|---|---|
| `\r` | Query Buffer | Reset (clear) the query buffer and cancel any pending input |
| `\unset <name>` | psql Variable | Remove a psql variable |
| `\lo_unlink <loid>` | Large Object | Delete a large object from the database by OID |
| `\q` | Session | Quit psql |
