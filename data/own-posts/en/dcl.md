---
title: SQL - DCL
genre: data
---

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
