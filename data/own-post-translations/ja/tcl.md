---
title: SQL > TCL
---

トランザクション制御言語


## 作成


TCL における作成操作は、新しいトランザクションを開始するか、セーブポイントを設定する。


| コマンド | 説明 |
|---|---|
| `BEGIN` / `START TRANSACTION {isolation_level}` | 新しいトランザクションブロックを開始する |
| `SAVEPOINT {savepoint_name}` | トランザクション内に名前付きのチェックポイントを作成する |


**例：BEGIN**


```sql
BEGIN;
INSERT INTO orders (user_id, amount) VALUES (1, 5000);
UPDATE users SET order_count = order_count + 1 WHERE id = 1;
```


**例：SAVEPOINT**


```sql
BEGIN;
INSERT INTO orders (user_id, amount) VALUES (1, 5000);
SAVEPOINT before_update;
UPDATE users SET order_count = order_count + 1 WHERE id = 1;
```


## 読み取り


TCL における読み取り操作は、現在のトランザクションの状態を確認する。


| コマンド | 説明 |
|---|---|
| `SHOW TRANSACTION ISOLATION LEVEL` | 現在の分離レベルの設定を表示する |


**例：**


```sql
SHOW TRANSACTION ISOLATION LEVEL;
```


## 更新


TCL における更新操作は、実行中のトランザクションの動作または境界を変更する。


| コマンド | 説明 |
|---|---|
| `SET TRANSACTION ISOLATION LEVEL {isolation_level}` | 分離レベルを定義する（READ UNCOMMITTED / READ COMMITTED / REPEATABLE READ / SERIALIZABLE） |
| `RELEASE SAVEPOINT {savepoint_name}` | ロールバックせずにセーブポイントを削除する |


**例：SET TRANSACTION ISOLATION LEVEL**


```sql
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
BEGIN;
-- operations here
COMMIT;
```


## 削除


TCL における削除操作は、トランザクション内で行われた変更を確定するか、取り消す。


| コマンド | 説明 |
|---|---|
| `COMMIT` | 現在のトランザクションで行われたすべての変更を永続的に保存する |
| `ROLLBACK` | 現在のトランザクションで行われたすべての変更を取り消す |
| `ROLLBACK TO SAVEPOINT {savepoint_name}` | トランザクションを開いたまま、特定のセーブポイントまで変更を取り消す |


**例：COMMIT**


```sql
BEGIN;
UPDATE users SET status = 'inactive' WHERE last_login < '2023-01-01';
COMMIT;
```


**例：ROLLBACK TO SAVEPOINT**


```sql
BEGIN;
INSERT INTO orders (user_id, amount) VALUES (1, 5000);
SAVEPOINT before_update;
UPDATE users SET order_count = order_count + 1 WHERE id = 999; -- mistake
ROLLBACK TO SAVEPOINT before_update;
COMMIT; -- only the INSERT is committed
```
