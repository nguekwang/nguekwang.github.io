---
title: SQL - DDL
---

## 作成

DDLの作成操作は、新しいデータベースオブジェクトを定義する。

**コマンド**

| コマンド | 説明 |
|---|---|
| `CREATE TABLE IF NOT EXISTS {table_name} ({column_definitions})` | 新しいテーブルを定義する。既に存在する場合はエラーを出さずにスキップする |
| `CREATE INDEX IF NOT EXISTS {index_name} ON {table_name} ({columns})` | インデックスを作成する。既に存在する場合はエラーを出さずにスキップする |
| `CREATE TABLE {table_name} AS SELECT {columns} FROM {source_table}` | クエリの結果から新しいテーブルを作成する |
| `CREATE INDEX {index_name} ON {table_name} ({columns})` | テーブルの指定した列にインデックスを作成する |
| `CREATE VIEW {view_name} AS {select_query}` | SELECTクエリに基づく仮想テーブルを定義する |
| `CREATE SCHEMA {schema_name}` | データベースオブジェクトを整理するための名前空間を作成する |
| `CREATE SEQUENCE {sequence_name}` | 自動増分する数値生成器を定義する |


**句**

| 句 | 使用箇所 | 説明 |
|---|---|---|
| `AS` | `CREATE VIEW`、`CREATE TABLE {table_name} AS SELECT {columns} FROM {source_table}` | ビューまたは新しいテーブルの基となるクエリを定義する |
| `ON` | `CREATE INDEX` | インデックスを構築する対象のテーブルと列を指定する |
| `IF NOT EXISTS` | `CREATE TABLE`、`CREATE INDEX` など | オブジェクトが既に存在する場合、エラーを出さずに作成をスキップする |
| `CONSTRAINT` | `CREATE TABLE` | 列またはテーブルに名前付き制約（PRIMARY KEY、FOREIGN KEY、UNIQUE、CHECK）を宣言する |
| `DEFAULT` | `CREATE TABLE` | 挿入時に値が指定されなかった場合の列の既定値を設定する |
| `REFERENCES` | `CREATE TABLE` | 外部キー制約の参照先となるテーブルと列を定義する |

**例：CREATE TABLE**

```sql
CREATE TABLE users (
  id       INT          PRIMARY KEY,
  name     VARCHAR(100) NOT NULL,
  email    VARCHAR(255) UNIQUE,
  status   VARCHAR(20)  DEFAULT 'active',
  created_at DATE
);
```
**例：CREATE INDEX**

```sql
CREATE INDEX idx_users_email ON users (email);
```


**例：CREATE VIEW**


```sql
CREATE VIEW active_users AS
SELECT id, name, email
FROM users
WHERE status = 'active';
```


## 参照


DDLの参照操作は、データベースオブジェクトの構造を調べる。


**コマンド**


| コマンド | 説明 |
|---|---|
| `SHOW TABLES` | 現在のスキーマ内のすべてのテーブルを一覧表示する |
| `DESCRIBE {table_name}` / `DESC {table_name}` | テーブルの列定義を表示する |
| `SHOW CREATE TABLE {table_name}` | テーブルの作成に使用されたDDL文を表示する |
| `SELECT {columns} FROM INFORMATION_SCHEMA.{view_name} WHERE {condition}` | テーブル、列、制約に関するメタデータを照会する |


**句**


| 句 | 使用箇所 | 説明 |
|---|---|---|
| `FROM` | `SELECT {columns} FROM INFORMATION_SCHEMA.{view_name} WHERE {condition}` | 照会するメタデータビューを指定する |
| `WHERE` | `SELECT {columns} FROM INFORMATION_SCHEMA.{view_name} WHERE {condition}` | メタデータの結果をテーブル名、スキーマなどで絞り込む |


**例：DESCRIBE**


```sql
DESCRIBE users;
```


**例：INFORMATION_SCHEMA**


```sql
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'users';
```


## 更新


DDLの更新操作は、既存のデータベースオブジェクトの構造を変更する。


**コマンド**


| コマンド | 説明 |
|---|---|
| `ALTER TABLE {table_name} ADD COLUMN {column_name} {data_type}` | 新しい列を追加する |
| `ALTER TABLE {table_name} DROP COLUMN {column_name}` | 列を削除する |
| `ALTER TABLE {table_name} MODIFY {column_name} {new_data_type}` | 列のデータ型または制約を変更する |
| `ALTER TABLE {table_name} RENAME COLUMN {old_name} TO {new_name}` | 列の名前を変更する |
| `ALTER TABLE {table_name} ADD CONSTRAINT {constraint_name} {constraint_definition}` | 主キー制約、外部キー制約、または一意制約を追加する |
| `ALTER TABLE {table_name} DROP CONSTRAINT {constraint_name}` | 制約を削除する |
| `RENAME TABLE {old_table_name} TO {new_table_name}` | テーブルの名前を新しい名前に変更する |
| `COMMENT ON {object_type} {object_name} IS '{comment}'` | テーブルまたは列の説明を追加または更新する |


**句**


| 句 | 使用箇所 | 説明 |
|---|---|---|
| `ADD COLUMN` | `ALTER TABLE` | 新しい列定義を追加する |
| `DROP COLUMN` | `ALTER TABLE` | 既存の列を削除する |
| `MODIFY / ALTER COLUMN` | `ALTER TABLE` | 列のデータ型または制約を変更する |
| `RENAME COLUMN` | `ALTER TABLE` | 列の名前を変更する |
| `ADD CONSTRAINT` | `ALTER TABLE` | テーブルに新しい制約を付加する |
| `DROP CONSTRAINT` | `ALTER TABLE` | 既存の制約を削除する |
| `TO` | `RENAME TABLE` | テーブルの新しい名前を指定する |


**例：ALTER TABLE ADD COLUMN**


```sql
ALTER TABLE users ADD COLUMN age INT;
```


**例：ALTER TABLE RENAME COLUMN**


```sql
ALTER TABLE users RENAME COLUMN name TO full_name;
```


**例：ADD CONSTRAINT**


```sql
ALTER TABLE orders
ADD CONSTRAINT fk_user FOREIGN KEY (user_id) REFERENCES users (id);
```


## 削除


DDLの削除操作は、データベースオブジェクトを完全に削除する。


**コマンド**


| コマンド | 説明 |
|---|---|
| `DROP TABLE IF EXISTS {table_name}` | テーブルとそのすべてのデータを完全に削除する。存在しない場合はスキップする |
| `DROP INDEX IF EXISTS {index_name}` | インデックスを削除する。存在しない場合はスキップする |
| `DROP VIEW IF EXISTS {view_name}` | ビューを削除する。存在しない場合はスキップする |
| `DROP SCHEMA IF EXISTS {schema_name}` | スキーマとその中のすべてのオブジェクトを削除する。存在しない場合はスキップする |
| `DROP SEQUENCE IF EXISTS {sequence_name}` | シーケンスを削除する。存在しない場合はスキップする |


**句**


| 句 | 使用箇所 | 説明 |
|---|---|---|
| `IF EXISTS` | `DROP TABLE`、`DROP VIEW` など | オブジェクトが存在しない場合にエラーを回避する |
| `CASCADE` | `DROP TABLE`、`DROP SCHEMA` | 依存するオブジェクト（ビュー、制約）を対象と併せて自動的に削除する |
| `RESTRICT` | `DROP TABLE`、`DROP SCHEMA` | 依存するオブジェクトが存在する場合は削除を阻止する |


**例：DROP TABLE**


```sql
DROP TABLE IF EXISTS users;
```


**例：DROP VIEW**


```sql
DROP VIEW IF EXISTS active_users;
```
