---
title: データサイエンス
genre: data
---

## SQL - DDL

## 作成

DDLの作成操作は、新しいデータベースオブジェクトを定義する。

**コマンド**
| コマンド | 説明 |
| --- | --- |
| `CREATE TABLE IF NOT EXISTS {table_name} ({column_definitions})` | 新しいテーブルを定義する。既に存在する場合はエラーを出さずにスキップする |
| `CREATE INDEX IF NOT EXISTS {index_name} ON {table_name} ({columns})` | インデックスを作成する。既に存在する場合はエラーを出さずにスキップする |
| `CREATE TABLE {table_name} AS SELECT {columns} FROM {source_table}` | クエリの結果から新しいテーブルを作成する |
| `CREATE INDEX {index_name} ON {table_name} ({columns})` | テーブルの指定した列にインデックスを作成する |
| `CREATE VIEW {view_name} AS {select_query}` | SELECTクエリに基づく仮想テーブルを定義する |
| `CREATE SCHEMA {schema_name}` | データベースオブジェクトを整理するための名前空間を作成する |
| `CREATE SEQUENCE {sequence_name}` | 自動増分する番号生成器を定義する |


**句**


| 句 | 使用箇所 | 説明 |
| --- | --- | --- |
| `AS` | `CREATE VIEW`、`CREATE TABLE {table_name} AS SELECT {columns} FROM {source_table}` | ビュー又は新しいテーブルの基となるクエリを定義する |
| `ON` | `CREATE INDEX` | インデックスを構築する対象のテーブルと列を指定する |
| `IF NOT EXISTS` | `CREATE TABLE`、`CREATE INDEX` など | オブジェクトが既に存在する場合は、エラーを出さずに作成をスキップする |
| `CONSTRAINT` | `CREATE TABLE` | 列又はテーブルに名前付き制約（PRIMARY KEY、FOREIGN KEY、UNIQUE、CHECK）を宣言する |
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


## 読み取り


DDLの読み取り操作は、データベースオブジェクトの構造を調べる。


**コマンド**


| コマンド | 説明 |
| --- | --- |
| `SHOW TABLES` | 現在のスキーマ内の全てのテーブルを一覧表示する |
| `DESCRIBE {table_name}` / `DESC {table_name}` | テーブルの列定義を表示する |
| `SHOW CREATE TABLE {table_name}` | テーブルの作成に使用されたDDL文を表示する |
| `SELECT {columns} FROM INFORMATION_SCHEMA.{view_name} WHERE {condition}` | テーブル、列、制約に関するメタデータを照会する |


**句**


| 句 | 使用箇所 | 説明 |
| --- | --- | --- |
| `FROM` | `SELECT {columns} FROM INFORMATION_SCHEMA.{view_name} WHERE {condition}` | 照会するメタデータビューを指定する |
| `WHERE` | `SELECT {columns} FROM INFORMATION_SCHEMA.{view_name} WHERE {condition}` | テーブル名、スキーマなどによってメタデータの結果を絞り込む |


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
| --- | --- |
| `ALTER TABLE {table_name} ADD COLUMN {column_name} {data_type}` | 新しい列を追加する |
| `ALTER TABLE {table_name} DROP COLUMN {column_name}` | 列を削除する |
| `ALTER TABLE {table_name} MODIFY {column_name} {new_data_type}` | 列のデータ型又は制約を変更する |
| `ALTER TABLE {table_name} RENAME COLUMN {old_name} TO {new_name}` | 列の名前を変更する |
| `ALTER TABLE {table_name} ADD CONSTRAINT {constraint_name} {constraint_definition}` | 主キー、外部キー又は一意制約を追加する |
| `ALTER TABLE {table_name} DROP CONSTRAINT {constraint_name}` | 制約を削除する |
| `RENAME TABLE {old_table_name} TO {new_table_name}` | テーブルの名前を新しい名前に変更する |
| `COMMENT ON {object_type} {object_name} IS '{comment}'` | テーブル又は列の説明を追加又は更新する |


**句**


| 句 | 使用箇所 | 説明 |
| --- | --- | --- |
| `ADD COLUMN` | `ALTER TABLE` | 新しい列定義を追加する |
| `DROP COLUMN` | `ALTER TABLE` | 既存の列を削除する |
| `MODIFY / ALTER COLUMN` | `ALTER TABLE` | 列のデータ型又は制約を変更する |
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
| --- | --- |
| `DROP TABLE IF EXISTS {table_name}` | テーブルとその全てのデータを完全に削除する。存在しない場合はスキップする |
| `DROP INDEX IF EXISTS {index_name}` | インデックスを削除する。存在しない場合はスキップする |
| `DROP VIEW IF EXISTS {view_name}` | ビューを削除する。存在しない場合はスキップする |
| `DROP SCHEMA IF EXISTS {schema_name}` | スキーマとその中の全てのオブジェクトを削除する。存在しない場合はスキップする |
| `DROP SEQUENCE IF EXISTS {sequence_name}` | シーケンスを削除する。存在しない場合はスキップする |


**句**


| 句 | 使用箇所 | 説明 |
| --- | --- | --- |
| `IF EXISTS` | `DROP TABLE`、`DROP VIEW` など | オブジェクトが存在しない場合はエラーを回避する |
| `CASCADE` | `DROP TABLE`、`DROP SCHEMA` | 対象と併せて依存オブジェクト（ビュー、制約）を自動的に削除する |
| `RESTRICT` | `DROP TABLE`、`DROP SCHEMA` | 依存オブジェクトが存在する場合は削除を防止する |


**例：DROP TABLE**


```sql
DROP TABLE IF EXISTS users;
```


**例：DROP VIEW**


```sql
DROP VIEW IF EXISTS active_users;
```


## SQL - TCL

トランザクション制御言語


## 作成


TCLの作成操作は、新しいトランザクションの開始又はセーブポイントの設定を行う。


| コマンド | 説明 |
| --- | --- |
| `BEGIN` / `START TRANSACTION {isolation_level}` | 新しいトランザクションブロックを開始する |
| `SAVEPOINT {savepoint_name}` | トランザクション内に名前付きのチェックポイントを作成する |


**例：BEGIN**


詳細は [tcl.md](../sql/) を参照。


**例：SAVEPOINT**


## 読み取り


TCLの読み取り操作は、現在のトランザクションの状態を調べる。


| コマンド | 説明 |
| --- | --- |
| `SHOW TRANSACTION ISOLATION LEVEL` | 現在の分離レベルの設定を表示する |


**例：**


```sql
SHOW TRANSACTION ISOLATION LEVEL;
```


## 更新


TCLの更新操作は、実行中のトランザクションの動作又は境界を変更する。


| コマンド | 説明 |
| --- | --- |
| `SET TRANSACTION ISOLATION LEVEL {isolation_level}` | 分離レベル（READ UNCOMMITTED / READ COMMITTED / REPEATABLE READ / SERIALIZABLE）を定義する |
| `RELEASE SAVEPOINT {savepoint_name}` | ロールバックせずにセーブポイントを削除する |


**例：SET TRANSACTION ISOLATION LEVEL**


```sql
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
BEGIN;
-- operations here
COMMIT;
```


## 削除


TCLの削除操作は、トランザクション内で行われた変更を確定する、又は取り消す。


| コマンド | 説明 |
| --- | --- |
| `COMMIT` | 現在のトランザクションで行われた全ての変更を永続的に保存する |
| `ROLLBACK` | 現在のトランザクションで行われた全ての変更を取り消す |
| `ROLLBACK TO SAVEPOINT {savepoint_name}` | 特定のセーブポイントまで変更を取り消し、トランザクションは開いたままにする |


**例：COMMIT**


```sql
BEGIN;
UPDATE users SET status = 'inactive' WHERE last_login < '2023-01-01';
COMMIT;
```


**例：ROLLBACK TO SAVEPOINT**


## SQL - DCL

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

詳細は [dcl.md](../dev/db/database/r/SQL/dcl.md) を参照。


## 作成


DCLの作成操作は、ユーザー又はロールにアクセス権限を付与する。


| コマンド | 説明 |
| --- | --- |
| `GRANT {privilege} ON {object} TO {user_or_role}` | データベースオブジェクトに対する特定の権限をユーザー又はロールに付与する |
| `CREATE USER {username} WITH PASSWORD '{password}'` | 新しいデータベースユーザーアカウントを作成する |
| `CREATE ROLE {role_name}` | ユーザーに割り当てることのできる、名前付きの権限のセットを定義する |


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


DCLの読み取り操作は、現在の権限及びロールの割当てを調べる。


| コマンド | 説明 |
| --- | --- |
| `SHOW GRANTS FOR {user_or_role}` | ユーザー又はロールに付与された権限を表示する |
| `SELECT {columns} FROM information_schema.role_table_grants WHERE {condition}` | システムカタログから権限のメタデータを照会する |


**例：SHOW GRANTS**


```sql
SHOW GRANTS FOR analyst;
```


**例：information_schema**


## 更新


DCLの更新操作は、既存のユーザーアカウント又はロールを変更する。


| コマンド | 説明 |
| --- | --- |
| `ALTER USER {username} WITH {option}` | ユーザーのパスワード又はアカウント設定を変更する |
| `ALTER ROLE {role_name} {option}` | ロールの属性を変更する |


**例：ALTER USER**


```sql
ALTER USER analyst WITH PASSWORD 'new_password';
```


## 削除


DCLの削除操作は、権限を取り消す、又はユーザー及びロールを削除する。


| コマンド | 説明 |
| --- | --- |
| `REVOKE {privilege} ON {object} FROM {user_or_role}` | ユーザー又はロールから特定の権限を取り消す |
| `DROP USER IF EXISTS {username}` | データベースユーザーアカウントを削除する |
| `DROP ROLE {role_name}` | ロール定義を削除する |


**例：REVOKE**


```sql
REVOKE INSERT ON users FROM analyst;
```


**例：DROP USER**


```sql
DROP USER IF EXISTS analyst;
```


## SQL：宣言型スタイルと手続き型スタイル

SQLは、しばしば宣言型言語であると説明される。これは設計上は正しいが、全体像ではない。SQLは、カーソル、ループ及びストアドプロシージャを通じて、手続き型スタイルもサポートしている。それぞれのスタイルがいつ、なぜ適用されるのかを理解することは、正確かつ効率的なSQLを書く上で不可欠である。


## 1. 中核となる区別


宣言型と手続き型の違いは、SQLと他の言語との違いではない。SQLそれ自体の中で*意図をどのように表現するか*の違いである。


| 観点 | 宣言型 | 手続き型 |
| --- | --- | --- |
| 答える問い | *どのような*結果が欲しいか | エンジンが*どのように*計算すべきか |
| 実行制御 | クエリオプティマイザに委ねる | プログラマが制御する |
| パラダイムの起源 | 集合論／関係代数 | 命令型プログラミング |
| 主要なSQL構文 | SELECT / JOIN / WHERE / GROUP BY | カーソル / LOOP / IF / ストアドプロシージャ |
| 典型的な用途 | データの取得と変換 | 行単位のロジック、状態を持つ処理 |


これら二つのスタイルは、SQLの中で共存している。これらはSQLの代替ではなく、SQLを書くための二つのモードである。


## 2. 宣言型スタイル：結果セットを定義する


宣言型SQLでは、欲しいデータの形を記述する。それをどのように取得するかは、エンジンが決定する。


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


次の事項は指定しない。

- テーブルをスキャンするか、インデックスを使用するか
- WHERE句をどの順序で評価するか
- 内部でどのようにグループ化するか

それらは全てオプティマイザの役割である。定義するのは、*結果が満たすべき条件*のみである。


### これが機能する理由


宣言型クエリの各句は、関係代数の演算に対応している。


| SQLの句 | 関係代数 | 演算 |
| --- | --- | --- |
| FROM | 関係 | 基となる集合を定義する |
| WHERE | 選択（σ） | 述語によって行を絞り込む |
| SELECT（列） | 射影（π） | 関連する属性に絞る |
| JOIN | 結合（⋈） | 共通のキーによって関係を結合する |
| GROUP BY + 集約関数 | 集約 | グループを要約値にまとめる |
| HAVING | 集約後の選択 | 集約値に基づいて絞り込む |


適切に書かれた宣言型クエリは、事実上、集合に対する数学的な式である。


## 3. 手続き型スタイル：実行を段階的に制御する


手続き型SQLでは、反復の制御をプログラマが担う。各段階で明示的なロジックを用いて、行を一つずつ処理する。


主要な仕組みは**カーソル**である。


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


ここでは、プログラマが次の事項を制御する。

- 次にどの行を処理するか（FETCH NEXT）
- その行にどのロジックを適用するか（IF / ELSE）
- いつ停止するか（WHILE @@FETCH_STATUS）

オプティマイザに裁量はない。実行は、コードのとおりに行われる。


### 手続き型スタイルが適切な場合


手続き型SQLが正当化されるのは、操作が**本質的に逐次的又は状態依存的**であり、集合の変換として表現できない場合である。

- **前の行に依存する累計**：例えば、各行の値がそれまでの累積結果に依存する累積残高
- **複雑な分岐を伴う行単位の業務ルール**：例えば、CASE式にまとめることのできない条件に基づいて、異なるロジックを適用する場合
- **行ごとの外部呼出し又は副作用**：例えば、行ごとに個別にストアドプロシージャを呼び出す、又はシグナルを送信する場合
- **反復的アルゴリズム**：例えば、集合ベースの表現になじまないグラフ探索や階層的な集計ロジック

## 4. パフォーマンスへの影響


これは単なるスタイルの選択ではない。二つのスタイルは、根本的に異なるパフォーマンス特性を持つ。


| 要因 | 宣言型 | 手続き型 |
| --- | --- | --- |
| クエリ最適化 | オプティマイザを全面的に利用可能 | なし（実行は固定） |
| 行の処理単位 | 集合（全ての行を一度に） | 一度に1行 |
| I/Oパターン | 一括読取り | 個別読取りの繰り返し |
| 典型的なパフォーマンス | 大規模でも高速 | 行数に比例して低下する |
| ロックの挙動 | 短時間、集合レベル | 長時間、行レベル |


1,000,000行に対するカーソルは、1,000,000回の個別のフェッチサイクルを実行する。同等の宣言型クエリは、1回の実行で済む。このため、データベースシステムを問わず、指針は一貫している。すなわち、**既定では宣言型スタイルを用い、ロジックを他の方法で表現できない場合に限り手続き型を用いる**。


### ウィンドウ関数に関する注記


かつてカーソルを必要としていた多くのパターン（累計、順位付け、lead/lagによる比較）は、現在ではウィンドウ関数を用いて宣言的に表現できる。


```sql
-- Running total without a cursor
SELECT
    order_date,
    amount,
    SUM(amount) OVER (ORDER BY order_date) AS running_total
FROM orders;
```


ウィンドウ関数は、行をまとめることなく、定義されたパーティションにわたって計算を行う。これらは、位置的な文脈をたまたま伴う集合ベースの演算である。これにより、現代のSQLにおけるカーソルの正当な用途は大幅に減少した。


## 5. まとめ


データの問題は一様ではないため、SQLは両方のスタイルをサポートしている。本来的に集合ベースの問題もあれば、本質的に逐次的な問題もある。


|  | 宣言型 | 手続き型 |
| --- | --- | --- |
| **中核となる問い** | 結果は何か | どのようにしてそこに到達するか |
| **実行単位** | 集合 | 行 |
| **オプティマイザの役割** | 全面的に制御 | なし |
| **パフォーマンス** | 規模の拡大に良好に対応する | 線形に低下する |
| **典型的な構文** | SELECT、JOIN、WHERE、GROUP BY | CURSOR、LOOP、IF、ストアドプロシージャ |
| **使用する場面** | 既定（ほぼ常に） | 集合ベースの表現が不可能な場合のみ |


手続き型SQLを書けるからといって、それを自由に使ってよいわけではない。宣言型スタイルは、SQL本来のモードである。手続き型スタイルは非常口であり、必要なときには強力だが、誤用すれば高くつく。
