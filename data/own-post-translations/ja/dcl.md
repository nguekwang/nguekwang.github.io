---
title: SQL > DCL
---

## 概要：DCLの対象オブジェクト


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


## 作成


DCLの作成操作は、ユーザーまたはロールにアクセス権限を付与する。


| コマンド | 説明 |
|---|---|
| `GRANT {privilege} ON {object} TO {user_or_role}` | ユーザーまたはロールに、データベースオブジェクトに対する特定の権限を付与する |
| `CREATE USER {username} WITH PASSWORD '{password}'` | 新しいデータベースユーザーアカウントを作成する |
| `CREATE ROLE {role_name}` | ユーザーに割り当てることができる、名前付きの権限のセットを定義する |


**例：GRANT**


```sql
GRANT SELECT, INSERT ON users TO analyst;
```


**例：ROLEを介したGRANT**


```sql
CREATE ROLE read_only;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO read_only;
GRANT read_only TO alice;
```


## 読み取り


DCLの読み取り操作は、現在の権限およびロールの割当てを確認する。


| コマンド | 説明 |
|---|---|
| `SHOW GRANTS FOR {user_or_role}` | ユーザーまたはロールに付与された権限を表示する |
| `SELECT {columns} FROM information_schema.role_table_grants WHERE {condition}` | システムカタログから権限のメタデータを照会する |


**例：SHOW GRANTS**


```sql
SHOW GRANTS FOR analyst;
```


**例：information_schema**


```sql
SELECT grantee, privilege_type, table_name
FROM information_schema.role_table_grants
WHERE table_name = 'users';
```


## 更新


DCLの更新操作は、既存のユーザーアカウントまたはロールを変更する。


| コマンド | 説明 |
|---|---|
| `ALTER USER {username} WITH {option}` | ユーザーのパスワードまたはアカウント設定を変更する |
| `ALTER ROLE {role_name} {option}` | ロールの属性を変更する |


**例：ALTER USER**


```sql
ALTER USER analyst WITH PASSWORD 'new_password';
```


## 削除


DCLの削除操作は、権限を取り消すか、ユーザーおよびロールを削除する。


| コマンド | 説明 |
|---|---|
| `REVOKE {privilege} ON {object} FROM {user_or_role}` | ユーザーまたはロールから特定の権限を取り消す |
| `DROP USER IF EXISTS {username}` | データベースユーザーアカウントを削除する |
| `DROP ROLE {role_name}` | ロールの定義を削除する |


**例：REVOKE**


```sql
REVOKE INSERT ON users FROM analyst;
```


**例：DROP USER**


```sql
DROP USER IF EXISTS analyst;
```
