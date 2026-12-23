---
title: SQL > DDL
genre: data
---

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
