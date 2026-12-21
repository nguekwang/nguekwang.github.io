---
title: SQL - TCL
genre: data
---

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
