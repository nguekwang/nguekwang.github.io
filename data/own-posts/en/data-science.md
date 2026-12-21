---
title: Data Science
genre: data
---

## SQL - DDL

## Create

DDL Create operations define new database objects.

**Commands**
| Command | Description |
| --- | --- |
| `CREATE TABLE IF NOT EXISTS {table_name} ({column_definitions})`      | Define a new table, skipping without error if it already exists |
| `CREATE INDEX IF NOT EXISTS {index_name} ON {table_name} ({columns})` | Create an index, skipping without error if it already exists    |
| `CREATE TABLE {table_name} AS SELECT {columns} FROM {source_table}`   | Create a new table from the result of a query                   |
| `CREATE INDEX {index_name} ON {table_name} ({columns})`               | Create an index on specified columns of a table                 |
| `CREATE VIEW {view_name} AS {select_query}`                           | Define a virtual table based on a SELECT query                  |
| `CREATE SCHEMA {schema_name}`                                         | Create a namespace to organize database objects                 |
| `CREATE SEQUENCE {sequence_name}`                                     | Define an auto-incrementing number generator                    |


**Clauses**


| Clause          | Used in                                                                            | Description                                                                               |
| --------------- | ---------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `AS`            | `CREATE VIEW`, `CREATE TABLE {table_name} AS SELECT {columns} FROM {source_table}` | Define the query that backs the view or new table                                         |
| `ON`            | `CREATE INDEX`                                                                     | Specify the table and columns the index is built on                                       |
| `IF NOT EXISTS` | `CREATE TABLE`, `CREATE INDEX`, etc.                                               | Skip creation without error if the object already exists                                  |
| `CONSTRAINT`    | `CREATE TABLE`                                                                     | Declare a named constraint (PRIMARY KEY, FOREIGN KEY, UNIQUE, CHECK) on a column or table |
| `DEFAULT`       | `CREATE TABLE`                                                                     | Set the default value for a column when no value is provided on insert                    |
| `REFERENCES`    | `CREATE TABLE`                                                                     | Define the target table and column for a foreign key constraint                           |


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


| Command                                                                  | Description                                       |
| ------------------------------------------------------------------------ | ------------------------------------------------- |
| `SHOW TABLES`                                                            | List all tables in the current schema             |
| `DESCRIBE {table_name}` / `DESC {table_name}`                            | Show column definitions of a table                |
| `SHOW CREATE TABLE {table_name}`                                         | Display the DDL statement used to create a table  |
| `SELECT {columns} FROM INFORMATION_SCHEMA.{view_name} WHERE {condition}` | Query metadata about tables, columns, constraints |


**Clauses**


| Clause  | Used in                                                                  | Description                                         |
| ------- | ------------------------------------------------------------------------ | --------------------------------------------------- |
| `FROM`  | `SELECT {columns} FROM INFORMATION_SCHEMA.{view_name} WHERE {condition}` | Specify which metadata view to query                |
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


| Command                                                                             | Description                                          |
| ----------------------------------------------------------------------------------- | ---------------------------------------------------- |
| `ALTER TABLE {table_name} ADD COLUMN {column_name} {data_type}`                     | Add a new column                                     |
| `ALTER TABLE {table_name} DROP COLUMN {column_name}`                                | Remove a column                                      |
| `ALTER TABLE {table_name} MODIFY {column_name} {new_data_type}`                     | Change a column data type or constraint              |
| `ALTER TABLE {table_name} RENAME COLUMN {old_name} TO {new_name}`                   | Rename a column                                      |
| `ALTER TABLE {table_name} ADD CONSTRAINT {constraint_name} {constraint_definition}` | Add a primary key, foreign key, or unique constraint |
| `ALTER TABLE {table_name} DROP CONSTRAINT {constraint_name}`                        | Remove a constraint                                  |
| `RENAME TABLE {old_table_name} TO {new_table_name}`                                 | Rename a table to a new name                         |
| `COMMENT ON {object_type} {object_name} IS '{comment}'`                             | Add or update a description on a table or column     |


**Clauses**


| Clause                  | Used in        | Description                                |
| ----------------------- | -------------- | ------------------------------------------ |
| `ADD COLUMN`            | `ALTER TABLE`  | Append a new column definition             |
| `DROP COLUMN`           | `ALTER TABLE`  | Remove an existing column                  |
| `MODIFY / ALTER COLUMN` | `ALTER TABLE`  | Change a column's data type or constraints |
| `RENAME COLUMN`         | `ALTER TABLE`  | Rename a column                            |
| `ADD CONSTRAINT`        | `ALTER TABLE`  | Attach a new constraint to the table       |
| `DROP CONSTRAINT`       | `ALTER TABLE`  | Remove an existing constraint              |
| `TO`                    | `RENAME TABLE` | Specify the new name for the table         |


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


| Command                                   | Description                                                                |
| ----------------------------------------- | -------------------------------------------------------------------------- |
| `DROP TABLE IF EXISTS {table_name}`       | Permanently delete a table and all its data, skipping if it does not exist |
| `DROP INDEX IF EXISTS {index_name}`       | Remove an index, skipping if it does not exist                             |
| `DROP VIEW IF EXISTS {view_name}`         | Remove a view, skipping if it does not exist                               |
| `DROP SCHEMA IF EXISTS {schema_name}`     | Remove a schema and all objects within it, skipping if it does not exist   |
| `DROP SEQUENCE IF EXISTS {sequence_name}` | Remove a sequence, skipping if it does not exist                           |


**Clauses**


| Clause      | Used in                         | Description                                                                     |
| ----------- | ------------------------------- | ------------------------------------------------------------------------------- |
| `IF EXISTS` | `DROP TABLE`, `DROP VIEW`, etc. | Skip the error if the object does not exist                                     |
| `CASCADE`   | `DROP TABLE`, `DROP SCHEMA`     | Automatically drop dependent objects (views, constraints) along with the target |
| `RESTRICT`  | `DROP TABLE`, `DROP SCHEMA`     | Prevent deletion if dependent objects exist                                     |


**Example: DROP TABLE**


```sql
DROP TABLE IF EXISTS users;
```


**Example: DROP VIEW**


```sql
DROP VIEW IF EXISTS active_users;
```


## SQL - TCL

Transaction Control Language


## Create


TCL Create operations initiate a new transaction or establish a savepoint.


| Command                                         | Description                                    |
| ----------------------------------------------- | ---------------------------------------------- |
| `BEGIN` / `START TRANSACTION {isolation_level}` | Start a new transaction block                  |
| `SAVEPOINT {savepoint_name}`                    | Create a named checkpoint within a transaction |


**Example: BEGIN**


詳細は [tcl.md](../tcl/) を参照。


**Example: SAVEPOINT**


## Read


TCL Read operations inspect the current transaction state.


| Command                            | Description                                 |
| ---------------------------------- | ------------------------------------------- |
| `SHOW TRANSACTION ISOLATION LEVEL` | Display the current isolation level setting |


**Example:**


```sql
SHOW TRANSACTION ISOLATION LEVEL;
```


## Update


TCL Update operations change the behavior or boundaries of an active transaction.


| Command                                             | Description                                                                                 |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| `SET TRANSACTION ISOLATION LEVEL {isolation_level}` | Define isolation level (READ UNCOMMITTED / READ COMMITTED / REPEATABLE READ / SERIALIZABLE) |
| `RELEASE SAVEPOINT {savepoint_name}`                | Remove a savepoint without rolling back                                                     |


**Example: SET TRANSACTION ISOLATION LEVEL**


```sql
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
BEGIN;
-- operations here
COMMIT;
```


## Delete


TCL Delete operations finalize or undo changes made within a transaction.


| Command                                  | Description                                                             |
| ---------------------------------------- | ----------------------------------------------------------------------- |
| `COMMIT`                                 | Permanently save all changes made in the current transaction            |
| `ROLLBACK`                               | Undo all changes made in the current transaction                        |
| `ROLLBACK TO SAVEPOINT {savepoint_name}` | Undo changes back to a specific savepoint, keeping the transaction open |


**Example: COMMIT**


```sql
BEGIN;
UPDATE users SET status = 'inactive' WHERE last_login < '2023-01-01';
COMMIT;
```


**Example: ROLLBACK TO SAVEPOINT**


## SQL - DCL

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

詳細は [dcl.md](../dev/db/database/r/SQL/dcl.md) を参照。


## Create


DCL Create operations grant access privileges to users or roles.


| Command                                             | Description                                                    |
| --------------------------------------------------- | -------------------------------------------------------------- |
| `GRANT {privilege} ON {object} TO {user_or_role}`   | Give a user or role specific privileges on a database object   |
| `CREATE USER {username} WITH PASSWORD '{password}'` | Create a new database user account                             |
| `CREATE ROLE {role_name}`                           | Define a named set of privileges that can be assigned to users |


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


| Command                                                                        | Description                                  |
| ------------------------------------------------------------------------------ | -------------------------------------------- |
| `SHOW GRANTS FOR {user_or_role}`                                               | Display privileges granted to a user or role |
| `SELECT {columns} FROM information_schema.role_table_grants WHERE {condition}` | Query privilege metadata from system catalog |


**Example: SHOW GRANTS**


```sql
SHOW GRANTS FOR analyst;
```


**Example: information_schema**


## Update


DCL Update operations modify existing user accounts or roles.


| Command                               | Description                                  |
| ------------------------------------- | -------------------------------------------- |
| `ALTER USER {username} WITH {option}` | Change a user's password or account settings |
| `ALTER ROLE {role_name} {option}`     | Modify role attributes                       |


**Example: ALTER USER**


```sql
ALTER USER analyst WITH PASSWORD 'new_password';
```


## Delete


DCL Delete operations revoke privileges or remove users and roles.


| Command                                              | Description                                    |
| ---------------------------------------------------- | ---------------------------------------------- |
| `REVOKE {privilege} ON {object} FROM {user_or_role}` | Remove specific privileges from a user or role |
| `DROP USER IF EXISTS {username}`                     | Delete a database user account                 |
| `DROP ROLE {role_name}`                              | Remove a role definition                       |


**Example: REVOKE**


```sql
REVOKE INSERT ON users FROM analyst;
```


**Example: DROP USER**


```sql
DROP USER IF EXISTS analyst;
```


## SQL — Declarative vs. Procedural Style

SQL is often described as a declarative language. This is true by design — but it is not the whole picture. SQL also supports a procedural style through cursors, loops, and stored procedures. Understanding when each style applies, and why, is essential to writing correct and efficient SQL.


## 1. The Core Distinction


The difference between declarative and procedural is not about SQL vs. another language. It is about _how you express intent_ within SQL itself.


| Dimension             | Declarative                       | Procedural                            |
| --------------------- | --------------------------------- | ------------------------------------- |
| Question answered     | _What_ result do I want?          | _How_ should the engine compute it?   |
| Execution control     | Delegated to the query optimizer  | Controlled by the programmer          |
| Paradigm origin       | Set theory / relational algebra   | Imperative programming                |
| Primary SQL construct | SELECT / JOIN / WHERE / GROUP BY  | Cursor / LOOP / IF / stored procedure |
| Typical use case      | Data retrieval and transformation | Row-by-row logic, stateful processing |


These two styles coexist within SQL. They are not alternatives to SQL — they are two modes of writing SQL.


## 2. Declarative Style — Defining the Result Set


In declarative SQL, you describe the shape of the data you want. The engine decides how to retrieve it.


```sql
-- Total revenue per customer, for customers who spent over 100,000
SELECT
    customer_id,
    SUM(amount) AS total_revenue
FROM orders
WHERE status = 'completed'
GROUP BY customer_id
HAVING SUM(amount) > 100000;
```


You do not specify:

- Whether to scan the table or use an index
- In what order to evaluate the WHERE clause
- How to group internally

All of that is the optimizer's job. You only define _what the result must satisfy_.


### Why this works


Every clause in a declarative query corresponds to a relational algebra operation:


| SQL Clause           | Relational Algebra         | Operation                           |
| -------------------- | -------------------------- | ----------------------------------- |
| FROM                 | Relation                   | Define the base set                 |
| WHERE                | Selection ( σ )            | Filter rows by predicate            |
| SELECT (columns)     | Projection ( π )           | Reduce to relevant attributes       |
| JOIN                 | Join ( ⋈ )                 | Combine relations by shared key     |
| GROUP BY + aggregate | Aggregation                | Collapse groups into summary values |
| HAVING               | Post-aggregation selection | Filter on aggregated values         |


A well-written declarative query is, in effect, a mathematical expression over sets.


## 3. Procedural Style — Controlling Execution Step by Step


In procedural SQL, you take control of iteration. You process rows one at a time, with explicit logic at each step.


The primary mechanism is the **cursor**.


```sql
-- Apply a tiered discount to each order, row by row
DECLARE @order_id INT, @amount DECIMAL(10,2);

DECLARE order_cursor CURSOR FOR
    SELECT order_id, amount FROM orders WHERE status = 'pending';

OPEN order_cursor;
FETCH NEXT FROM order_cursor INTO @order_id, @amount;

WHILE @@FETCH_STATUS = 0
BEGIN
    IF @amount > 50000
        UPDATE orders SET discount = 0.15 WHERE order_id = @order_id;
    ELSE
        UPDATE orders SET discount = 0.05 WHERE order_id = @order_id;

    FETCH NEXT FROM order_cursor INTO @order_id, @amount;
END

CLOSE order_cursor;
DEALLOCATE order_cursor;
```


Here, the programmer controls:

- Which row is processed next (FETCH NEXT)
- What logic applies to that row (IF / ELSE)
- When to stop (WHILE @@FETCH_STATUS)

The optimizer has no discretion. Execution follows the code exactly.


### When procedural style is appropriate


Procedural SQL is justified when the operation is **inherently sequential or stateful** and cannot be expressed as a set transformation:

- **Running totals that depend on the previous row** — e.g., cumulative balance where each row's value depends on the accumulated result so far
- **Row-by-row business rules with complex branching** — e.g., applying different logic based on conditions that cannot be collapsed into a CASE expression
- **External calls or side effects per row** — e.g., calling a stored procedure or sending a signal for each row individually
- **Iterative algorithms** — e.g., graph traversal or hierarchical rollup logic that resists set-based expression

## 4. The Performance Implication


This is not merely a stylistic choice. The two styles have fundamentally different performance characteristics.


| Factor              | Declarative            | Procedural                       |
| ------------------- | ---------------------- | -------------------------------- |
| Query optimization  | Full optimizer access  | None — execution is fixed        |
| Row processing unit | Set (all rows at once) | One row at a time                |
| I/O pattern         | Batch reads            | Repeated individual reads        |
| Typical performance | Fast at scale          | Degrades linearly with row count |
| Locking behavior    | Brief, set-level       | Prolonged, row-level             |


A cursor over 1,000,000 rows executes 1,000,000 individual fetch cycles. The equivalent declarative query executes once. This is why the guidance is consistent across database systems: **use declarative style by default; use procedural only when the logic cannot be expressed otherwise**.


### Note on window functions


Many patterns that once required cursors — running totals, ranking, lead/lag comparisons — can now be expressed declaratively using window functions.


```sql
-- Running total without a cursor
SELECT
    order_date,
    amount,
    SUM(amount) OVER (ORDER BY order_date) AS running_total
FROM orders;
```


Window functions compute across a defined partition without collapsing rows. They are set-based operations that happen to carry positional context. This has substantially reduced the legitimate use cases for cursors in modern SQL.


## 5. Summary


SQL supports both styles because data problems are not uniform. Some problems are naturally set-based; others are inherently sequential.


|                       | Declarative                   | Procedural                                   |
| --------------------- | ----------------------------- | -------------------------------------------- |
| **Core question**     | What is the result?           | How do I get there?                          |
| **Execution unit**    | Set                           | Row                                          |
| **Optimizer role**    | Full control                  | None                                         |
| **Performance**       | Scales well                   | Degrades linearly                            |
| **Typical construct** | SELECT, JOIN, WHERE, GROUP BY | CURSOR, LOOP, IF, stored procedure           |
| **When to use**       | Default — almost always       | Only when set-based expression is impossible |


The ability to write procedural SQL does not mean it should be used freely. Declarative style is the native mode of SQL. Procedural style is an escape hatch — powerful when necessary, costly when misused.
