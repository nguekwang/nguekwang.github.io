---
title: SQL
genre: data
---

# Goal



### SQL（Structured Query Language）

SQLは四つの下位言語に分けられ、それぞれが固有の役割を担う。

**DDL**はデータベースの構造を定義する。すなわち、テーブル、インデックス、ビューの作成、変更、削除を行う。

**DML**はそれらの構造の内部にあるデータを操作する。すなわち、レコードの選択、挿入、更新、削除を行う。

**TCL**はトランザクションの境界を管理し、DMLによる変更を一つの単位として永続的にコミットするか、ロールバックすることを可能にする。

**DCL**は権限システムとして三つの層すべてにまたがり、そもそもどのユーザーやロールがDDL、DML、TCLの操作を実行できるかを制御する。

依存関係は一方向に流れる。DDLが存在しなければDMLには操作の対象がなく、DMLが変更を生じさせなければTCLにはコミットやロールバックの対象がない。DCLは他の下位言語に依存しない唯一の下位言語であり、それらすべてを統制する。

| 下位言語 | 正式名称 | 主な役割 | 依存先 |
| --- | --- | --- | --- |
| DDL | データ定義言語（Data Definition Language） | データベースオブジェクトの構造を定義・管理する | — |
| DML | データ操作言語（Data Manipulation Language） | それらの構造内のデータを読み書きする | DDL |
| TCL | トランザクション制御言語（Transaction Control Language） | DMLによる変更を不可分の単位としてコミットまたはロールバックする | DML |
| DCL | データ制御言語（Data Control Language） | すべての層にわたって実行権限を付与・取り消しする | —（すべてを統制） |

## SQL > DDL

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
| `CREATE SEQUENCE {sequence_name}` | 自動的に増加する番号の生成器を定義する |


**句**

| 句 | 使用箇所 | 説明 |
|---|---|---|
| `AS` | `CREATE VIEW`、`CREATE TABLE {table_name} AS SELECT {columns} FROM {source_table}` | ビューまたは新しいテーブルの基となるクエリを定義する |
| `ON` | `CREATE INDEX` | インデックスを構築する対象のテーブルと列を指定する |
| `IF NOT EXISTS` | `CREATE TABLE`、`CREATE INDEX` など | オブジェクトが既に存在する場合、エラーを出さずに作成をスキップする |
| `CONSTRAINT` | `CREATE TABLE` | 列またはテーブルに名前付きの制約（PRIMARY KEY、FOREIGN KEY、UNIQUE、CHECK）を宣言する |
| `DEFAULT` | `CREATE TABLE` | 挿入時に値が与えられなかった場合の列の既定値を設定する |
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
| `ALTER TABLE {table_name} ADD CONSTRAINT {constraint_name} {constraint_definition}` | 主キー、外部キー、または一意性制約を追加する |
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
| `ADD CONSTRAINT` | `ALTER TABLE` | テーブルに新しい制約を付与する |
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
| `DROP TABLE IF EXISTS {table_name}` | テーブルとそのすべてのデータを永続的に削除する。存在しない場合はスキップする |
| `DROP INDEX IF EXISTS {index_name}` | インデックスを削除する。存在しない場合はスキップする |
| `DROP VIEW IF EXISTS {view_name}` | ビューを削除する。存在しない場合はスキップする |
| `DROP SCHEMA IF EXISTS {schema_name}` | スキーマとその中のすべてのオブジェクトを削除する。存在しない場合はスキップする |
| `DROP SEQUENCE IF EXISTS {sequence_name}` | シーケンスを削除する。存在しない場合はスキップする |


**句**


| 句 | 使用箇所 | 説明 |
|---|---|---|
| `IF EXISTS` | `DROP TABLE`、`DROP VIEW` など | オブジェクトが存在しない場合にエラーを回避する |
| `CASCADE` | `DROP TABLE`、`DROP SCHEMA` | 依存するオブジェクト（ビュー、制約）を対象とともに自動的に削除する |
| `RESTRICT` | `DROP TABLE`、`DROP SCHEMA` | 依存するオブジェクトが存在する場合、削除を阻止する |


**例：DROP TABLE**


```sql
DROP TABLE IF EXISTS users;
```


**例：DROP VIEW**


```sql
DROP VIEW IF EXISTS active_users;
```

## SQL > DML

## 表記

### DISTINCTとALL

| キーワード | 動作 |
|---|---|
| `DISTINCT` | 結果から重複行を除去する |
| `ALL`（既定） | 重複行を含め、すべての行を保持する |

### 論理演算子
- `... AND ...`
- `... OR ...`
- `NOT ...`

### 比較演算子

| 演算子 | 意味 |
|---|---|
| `A < B` | より小さい |
| `A > B` | より大きい |
| `A <= B` | 以下 |
| `A >= B` | 以上 |
| `A = B` | 等しい |
| `A <> B` / `A != B` | 等しくない |

### NULL述語
- `IS NULL`
- `IS NOT NULL`

### 範囲/パターン述語
- `BETWEEN _ AND _`
- `LIKE` / `NOT LIKE`

### ORDER BY
```sql
ORDER BY {column} {DESC|ASC}
```

### 集約関数 + GROUP BY
```sql
SELECT {columns}, COUNT(*)
FROM {table}
GROUP BY {columns}
```

## CRUD

### 作成

| コマンド | 説明 |
|---|---|
| `INSERT INTO {table_name} ({columns}) VALUES ({values})` | リテラル値で一つ以上の行を挿入する |
| `INSERT INTO {table_name} ({columns}) SELECT {columns} FROM {source_table}` | クエリ結果から得られた行を挿入する |
| `INSERT INTO {table_name} DEFAULT VALUES` | すべての列の既定値を用いて1行を挿入する |

### 読み取り

| 段階 | 記述順 |
|---|---|
| 1 | `SELECT` |
| 2 | `FROM` |
| 3 | `JOIN` |
| 4 | `WHERE` |
| 5 | `GROUP BY` |
| 6 | `HAVING` |
| 7 | `ORDER BY` |
| 8 | `LIMIT` |

| 段階 | 実行順 | 説明 |
|---|---|---|
| 1 | `FROM` | テーブルを指定する |
| 2 | `JOIN` | 結合するテーブルを指定する |
| 3 | `ON`、`USING` | 結合の条件を指定する |
| 4 | `WHERE` | 行を絞り込む |
| 5 | `GROUP BY` / 集約関数 | 集約の単位を定義する / レコードの粒度を変更する |
| 6 | `HAVING` | レコードの粒度を変更した後に行を絞り込む |
| 7 | `SELECT` | 列を選択する |
| 8 | `ORDER BY` | 並べ替える |
| 9 | `LIMIT` | 行数を指定する |


#### JOIN

**JOINの内部的な仕組み**

すべての種類のJOINは、CROSS JOINの上に構築された2段階の処理として理解できる。

ステップ1：CROSS JOINから始める。

**CROSS JOIN**は両テーブルの**デカルト積**を返す。すなわち、左テーブルのすべての行が右テーブルのすべての行と組み合わされる。ON条件は必要なく、適用することもできない。

```sql
SELECT *
FROM {table_a}
CROSS JOIN {table_b};
```

エンジンはまず、テーブルAのすべての行をテーブルBのすべての行と組み合わせ、完全なデカルト積を生成する。この時点ではまだ条件は評価されない。両テーブルの列は横に並べて配置される（列が統合されることはなく、同じ列名であっても別々の列として残る）。

ステップ2：`ON`句を用いて行を絞り込む。

ON条件を満たす行が一致とみなされる。一致しない行の扱いはJOINの種類によって異なる。

| 動作 | JOINの種類 |
|---|---|
| 一致しない行をすべて破棄する（ON条件におけるNULLは不一致として扱う） | `INNER JOIN` |
| `FROM`のテーブルの一致しない行を保持し、反対側をNULLで埋める | `LEFT OUTER JOIN` |
| `JOIN`のテーブルの一致しない行を保持し、反対側をNULLで埋める | `RIGHT OUTER JOIN` |
| **両方の**テーブルの一致しない行を保持し、反対側をNULLで埋める | `FULL OUTER JOIN` |
| ステップ2を完全に省略し、未加工のデカルト積をそのまま返す | `CROSS JOIN` |

**重要：技術的には列が統合されることはない**
ON句は比較する値を指定するが、二つの列を一つに統合するわけではない。`A.id`と`B.id`はどちらも結果セットに残る。一方のみが必要な場合は、`SELECT`句でもう一方を明示的に除外する。

- 列名が同じ場合は、`USING({column_name})`を使用できる。
- `LEFT JOIN`、`RIGHT JOIN`、`FULL JOIN`を実行すると、空の列には`NULL`が入る。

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

**その他の要点**
- `ON`句がなければ、デカルト積が得られる。
- 可能な限り**インデックスが作成された列**で結合する。これにより性能が劇的に向上する。

| JOINの種類 | 返す行 | ON条件の要否 |
|---|---|---|
| INNER JOIN | **両方の**テーブルで一致する行 | 必要 |
| LEFT JOIN | 左側のすべての行 + 一致した右側の行（一致しないものはNULL） | 必要 |
| RIGHT JOIN | 右側のすべての行 + 一致した左側の行（一致しないものはNULL） | 必要 |
| FULL OUTER JOIN | 両テーブルのすべての行（いずれの側でも一致しないものはNULL） | 必要 |
| CROSS JOIN | デカルト積（すべての行 x すべての行） | 不要 |
| SELF JOIN | テーブルをそれ自身と結合する（エイリアスが必要）。任意の種類のJOINで実装され、一般には`LEFT JOIN`（一致しない行を含む）または`INNER JOIN`（一致した行のみ）が用いられる。 | 必要 |

`JOIN`は、二つ以上のテーブルの行を、それらの間の関連する列に基づいて結合する。これは、リレーショナルデータベースにおいて複数のテーブルに分散したデータを照会する主要な方法である。

| | | 説明 |
|---|---|---|
| 1 | `INNER JOIN` | **両方の**テーブルで一致する値を持つ行のみを返す。 |
| 2 | `LEFT OUTER JOIN` | **左テーブルのすべての行**と、右テーブルの一致した行を返す。一致しない右側の行はNULLとして表される。 |
| 3 | `RIGHT OUTER JOIN` | **右テーブルのすべての行**と、左テーブルの一致した行を返す。一致しない左側の行はNULLとして表される。 |
| 4 | `FULL OUTER JOIN` | **両テーブルのすべての行**を返す。いずれの側でも一致しない行はNULLとして表される。 |
| * | `SELF JOIN` | テーブルを**それ自身と**結合する。二つの「コピー」を区別するためにエイリアスを用いる。単一のテーブル内の階層的または関係的なデータ（例：従業員とその上司）に有用である。SELF JOINは独立したキーワードではなく、同一のテーブルに二つのエイリアスを付け、任意の種類のJOIN（一般には`LEFT JOIN`または`INNER JOIN`）を用いて実装される。 |

## 三つ以上のテーブルの結合
JOIN句を次々に連ねる。各JOINは、新しいテーブルを既存の結果セットに結び付ける。

## UNION
集合論では、いずれの集合においてもすべての要素は一意である。したがって、`UNION`は既定で`UNION DISTINCT`を意味する。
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


## ウィンドウ関数

ウィンドウ関数 = 現在の行に関連する行の集合にわたって値を計算するが、**行ごとに**一つの値を返す（行を一つにまとめない）。

使用できるのは`SELECT`、`ORDER BY`のみである。`WHERE`、`HAVING`、`GROUP BY`では使用できない。ウィンドウ関数の結果で絞り込むには、サブクエリまたはCTEで囲む。

### OVER()句

```sql
function() OVER (
    PARTITION BY col_any              -- optional
    ORDER BY col_any [ASC|DESC]       -- optional for some, required for others
    ROWS|RANGE BETWEEN ... AND ...    -- optional frame clause
)
```

三つの下位句はすべて省略可能である。中に何も含まない`OVER()`も有効であり、「結果セット全体を一つのウィンドウとして適用する」ことを意味する。

#### PARTITION BY

| | |
|---|---|
| あり | 行を独立したグループに分割し、関数はグループごとにリセットされる |
| なし | 結果セット全体が一つのグループとして扱われる |

受け付けるもの：列参照、式（`GROUP BY`と同じ）

```sql
-- with PARTITION BY: rank resets per department
RANK() OVER (PARTITION BY dept_varchar ORDER BY salary_int DESC)

-- without PARTITION BY: rank across all rows
RANK() OVER (ORDER BY salary_int DESC)
```

#### ORDER BY

| 関数 | ORDER BYの要否 |
|---|:---:|
| `RANK`、`DENSE_RANK`、`ROW_NUMBER` | OK |
| `LAG`、`LEAD` | OK |
| `FIRST_VALUE`、`LAST_VALUE` | 省略可能（ただし、ない場合は無意味） |
| ウィンドウ関数としての`SUM`、`COUNT`、`AVG` | 省略可能 |

#### フレーム句（ROWS / RANGE）

現在の行を基準として、どの行をウィンドウに含めるかを定義する。`ORDER BY`がある場合にのみ意味を持つ。

```sql
ROWS|RANGE BETWEEN <start> AND <end>
```

| 境界キーワード | 意味 |
|---|---|
| `UNBOUNDED PRECEDING` | パーティションの最初の行 |
| `n PRECEDING` | 現在の行の`n`行前 |
| `CURRENT ROW` | 現在の行 |
| `n FOLLOWING` | 現在の行の`n`行後 |
| `UNBOUNDED FOLLOWING` | パーティションの最後の行 |

```sql
-- running total (default frame when ORDER BY is present)
SUM(amount_int) OVER (ORDER BY date_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)

-- 3-row moving average
AVG(price_int) OVER (ORDER BY date_date ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING)
```

`ROWS`は物理的な行を数える。`RANGE`は現在の行と同じORDER BYの値を持つすべての行を含める（同順位を扱う）。

### 他の種類の関数との比較

| | スカラー | 集約 | ウィンドウ |
|---|---|---|---|
| 参照範囲 | 1行 | N行 -> 1グループ | N行（一つのウィンドウ） |
| 行をまとめるか | まとめない | まとめる | まとめない |
| 戻り値 | 入力行ごとに1値 | グループごとに1値 | 入力行ごとに1値 |
| 必要なもの | — | `GROUP BY`、または`SELECT`単独 | `OVER (...)` |
| `WHERE` | OK | NG | NG |
| `HAVING` | OK | OK | NG |
| `SELECT` | OK | OK | OK |
| `ORDER BY` | OK | OK | OK |

### 主なウィンドウ関数

| 関数 | シグネチャ | 概要 | 例 |
|---|---|---|---|
| `ROW_NUMBER` | `ROW_NUMBER()` | 行ごとの連番の整数（同順位なし） | `ROW_NUMBER() OVER (ORDER BY score_int DESC)` |
| `RANK` | `RANK()` | 同順位の後に欠番が生じる順位（1, 1, 3…） | `RANK() OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `DENSE_RANK` | `DENSE_RANK()` | 同順位の後に欠番が生じない順位（1, 1, 2…） | `DENSE_RANK() OVER (ORDER BY score_int DESC)` |
| `FIRST_VALUE` | `FIRST_VALUE(col_any)` | ウィンドウ内の最初の行の`col`の値 | `FIRST_VALUE(score_int) OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `LAST_VALUE` | `LAST_VALUE(col_any)` | ウィンドウ内の最後の行の`col`の値 | `LAST_VALUE(score_int) OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `LAG` | `LAG(col_any, n_int)` | 現在の行の`n`行前の行の`col`の値 | `LAG(price_int, 1) OVER (ORDER BY date_date)` |
| `LEAD` | `LEAD(col_any, n_int)` | 現在の行の`n`行後の行の`col`の値 | `LEAD(price_int, 1) OVER (ORDER BY date_date)` |


# 更新
| コマンド | 説明 |
|---|---|
| `MERGE INTO {target_table} USING {source_table} ON {condition} WHEN MATCHED THEN {update_action} WHEN NOT MATCHED THEN {insert_action}` | 一致するものがなければ挿入し、一致するものがあれば更新する |

# 削除
| コマンド | 説明 |
|---|---|
| `DELETE FROM {table_name} WHERE {condition}` | すべての行を1行ずつ削除する（トランザクション対応、低速） |


## スカラー式

スカラー関数はスカラー式の部分集合である。行ごとに単一の値に評価されるものはすべてスカラー式であり、それらはすべて同じ句の位置で使用できる。
### 列参照

### リテラル
- `'hello'`
- `42`

### 算術式
- `price * 1.1`

### スカラー関数
- `UPPER(col)`
- `CONCAT(a, b)`
- `REPLACE(s, x, y)`

### 条件式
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

例：NULLでない値を1としてフラグ付けする。
```sql
CASE WHEN {column} IS NOT NULL THEN 1 ELSE NULL END AS {alias}
```

### COALESCE
`COALESCE(value1, value2, ...)`：NULLでない最初の引数を返す。一般的な用途は、NULLを既定値で置き換えることである。

```sql
COALESCE(discount, 0)
-- returns `discount` if not NULL, otherwise 0
```

### スカラー関数 
スカラー関数 = 一つ（または複数）の値を受け取り、一つの値を返す。処理は1行ずつ行われる。

列名（式）が有効な場所であればどこでも使用できる：`SELECT`、`WHERE`、`ON`、`GROUP BY`、`HAVING`、`ORDER BY`、`VALUES`、`SET`。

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

## 論理
- `IN({predicate})`
- `

## SQL > DCL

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
| `GRANT {privilege} ON {object} TO {user_or_role}` | データベースオブジェクトに対する特定の権限をユーザーまたはロールに与える |
| `CREATE USER {username} WITH PASSWORD '{password}'` | 新しいデータベースユーザーアカウントを作成する |
| `CREATE ROLE {role_name}` | ユーザーに割り当て可能な、名前付きの権限の集合を定義する |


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


DCLの読み取り操作は、現在の権限とロールの割り当てを調べる。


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


DCLの削除操作は、権限を取り消すか、ユーザーやロールを削除する。


| コマンド | 説明 |
|---|---|
| `REVOKE {privilege} ON {object} FROM {user_or_role}` | ユーザーまたはロールから特定の権限を取り除く |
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

## SQL > TCL

トランザクション制御言語（Transaction Control Language）


## 作成


TCLの作成操作は、新しいトランザクションを開始するか、セーブポイントを設定する。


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


TCLの読み取り操作は、現在のトランザクションの状態を調べる。


| コマンド | 説明 |
|---|---|
| `SHOW TRANSACTION ISOLATION LEVEL` | 現在の分離レベルの設定を表示する |


**例：**


```sql
SHOW TRANSACTION ISOLATION LEVEL;
```


## 更新


TCLの更新操作は、実行中のトランザクションの動作または境界を変更する。


| コマンド | 説明 |
|---|---|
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


TCLの削除操作は、トランザクション内で行われた変更を確定または取り消す。


| コマンド | 説明 |
|---|---|
| `COMMIT` | 現在のトランザクションで行われたすべての変更を永続的に保存する |
| `ROLLBACK` | 現在のトランザクションで行われたすべての変更を取り消す |
| `ROLLBACK TO SAVEPOINT {savepoint_name}` | トランザクションを継続したまま、特定のセーブポイントまで変更を取り消す |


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

## SQLの表記

## 概要
以下を区別しない。
- 空白
  - インデント
  - 改行
- 大文字と小文字

## 空白とインデント

- 半角（ASCII）スペースはいくつあっても同じように扱われる。1個のスペースも10個のスペースも同じ効果を持つ。
- 改行とインデントはエンジンによって無視される。これらは専ら人間にとっての読みやすさのために存在する。
- ほとんどのSQLエンジンでは、**全角（Unicode）スペース（　）は空白として認識されず**、構文エラーの原因となる。全角スペースは、文書からコピーした場合や日本語IMEを有効にしたまま入力した場合によく現れる。
- キーワードと識別子を区切るには、少なくとも1個の半角スペースが必要である（例：`SELECT id`は有効であるが、`SELECTid`は無効である）。

## カンマ

列リスト、値リスト、式リストの項目を区切るには、カンマが**必須**である。カンマは構文要素であり、任意の書式ではない。

カンマの配置には二つの慣習がある。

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


どちらのスタイルも構文上有効である。一方を選び、プロジェクト内で一貫して適用する。


---


## セミコロン


| 状況 | セミコロンの要否 |
| -------------------------------------------- | ---------------------------------- |
| 単一のクエリ（ほとんどの環境） | 任意 |
| 1回の実行における複数のクエリ | 文の終端子として必須 |
| 手続き型SQL（PL/pgSQL、ストアドプロシージャ） | ブロック内で必須 |

**ベストプラクティス：** 常にセミコロンを付ける。曖昧さを防ぎ、あらゆる環境で機能し、複数の文を一度に送信する場合には必須である。

## 引用符


| 引用符の種類 | 用途 |
| --------------------- | ------------------------------------------------------------------ |
| 一重引用符`'...'` | 文字列リテラルと日付値（SQL標準） |
| 二重引用符`"..."` | 識別子（列名・テーブル名）の引用。文字列値には用い**ない** |

```sql
-- Correct
WHERE purchased_at = '2017-07-01'

-- Avoid: double quotes for string values (fails in PostgreSQL)
WHERE purchased_at = "2017-07-01"
```


---


## WHERE句とAND / OR
一つのSQLクエリに含めることのできる`WHERE`句は**一つ**だけである。複数の絞り込み条件は、その単一の句の中で`AND`または`OR`によって組み合わせなければならない。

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


## まとめの表


| 要素 | 構文上の要否 | 備考 |
| ------------------- | ------------------------------ | -------------------------------------- |
| インデント | 不要 | 読みやすさのために用いる |
| スペースの数 | 不要（トークン間に最低1個） | 半角スペースはいくつでもよい |
| 全角スペース | — | 決して用いない。エラーの原因となる |
| カンマ | 必要（リストの項目間） | 後置・前置のどちらのスタイルも有効 |
| セミコロン | 状況による | 常に推奨 |
| 一重引用符 | 必要（文字列・日付リテラル） | 二重引用符より優先する |
| 単一のWHERE句 | 必要 | 複数の条件にはAND / ORを用いる |


# エイリアス
テーブル名、列名で使用できる

## 基本構文
```sql
SELECT alias.column
FROM table_name alias;

-- The AS keyword is optional but improves readability
SELECT alias.column
FROM table_name AS alias;
```

## なぜエイリアスを用いるのか

- **入力が短くなる**：`orders.order_date`の代わりに`o.order_date`と書ける。
- **列の曖昧さを解消する**：二つのテーブルが同じ列名を共有する場合（例：両方に`id`や`name`がある場合）に不可欠である。
- **読みやすさ**：複数のテーブルにまたがる長いクエリを追いやすくする。

## テーブル名が同じ文字で始まる場合
複数のテーブルが同じ頭文字を共有する場合、`c`のような1文字のエイリアスを用いると曖昧になる。以下に三つの実用的な方策を示す。

### 方策1：意味のある複数文字のエイリアスを用いる（推奨）
短いが内容を表し、互いに明確に区別できる略語を選ぶ。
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
これは本番環境のコードにおいて最も一般的な慣習である。

### 方策2：2文字の略語を用いる
名前が似すぎていて3文字のエイリアスが役に立たない場合は、最初の2文字を用いる。
```sql
SELECT cu.name, ca.name, co.code
FROM customers  cu
JOIN categories ca ON cu.id = ca.id
JOIN coupons    co ON cu.id = co.id;
```


簡潔で一貫性があるが、方策1に比べて意味が自明ではない。


### 方策3：完全なテーブル名を用いる（エイリアスなし）


クエリが短い場合や文書化を目的として書かれる場合には、完全な名前を用いることですべての曖昧さが取り除かれる。


```sql
SELECT customers.name, categories.name, coupons.code
FROM customers
JOIN categories ON customers.id = categories.id
JOIN coupons    ON customers.id = coupons.id;
```


冗長になるが、誤読の余地がまったくない。


---


## 方策の比較


| 方策 | 例 | 最適な場面 |
| ---------------- | --------------------- | ----------------------------------- |
| 意味のあるエイリアス | `cust`、`cat`、`coup` | ほとんどの状況（明確かつ簡潔） |
| 2文字のエイリアス | `cu`、`ca`、`co` | 類似したテーブル名が多い場合 |
| 完全なテーブル名 | `customers` | 短いクエリまたは文書化 |


---


## 列のエイリアス


エイリアスは列にも適用でき、二つのテーブルに同名の列がある場合に特に有用である。


```sql
SELECT
    cust.name AS customer_name,
    cat.name  AS category_name
FROM customers  cust
JOIN categories cat ON cust.id = cat.id;
```


`AS customer_name`と`AS category_name`がなければ、両方の列は結果に単に`name`として現れ、区別できなくなる。


---


## 鉄則

> エイリアスはクエリを**読みやすく**するものであるべきで、読みにくくするものであってはならない。スキーマに不慣れな人が`c`の意味を調べなければならないのであれば、そのエイリアスは益よりも害の方が大きい。

## SQLのデータ型：完全リファレンス

SQLのデータ型を分類別に整理した包括的なリファレンスである。SQL標準の型と、主要なベンダー固有の拡張の両方を扱う。

---

##  数値型

### 整数型

| 型 | サイズ | 範囲（符号付き） | 備考 |
| ----------------- | ------- | ----------------------- | ----------------------------------- |
| `TINYINT` | 1バイト | -128から127 / 0から255 | MySQL固有。SQL標準にはない |
| `SMALLINT` | 2バイト | -32,768から32,767 | SQL-92標準 |
| `MEDIUMINT` | 3バイト | -8,388,608から8,388,607 | MySQL固有 |
| `INT` / `INTEGER` | 4バイト | 約±21億 | SQL-86標準 |
| `BIGINT` | 8バイト | 約±920京 | 大規模データ向け |

### 真数型

| 型 | 説明 | 備考 |
| -------------- | ------------------------ | -------------------------------------- |
| `DECIMAL(p,s)` | 固定小数点、厳密 | SQL-92。金融データに不可欠 |
| `NUMERIC(p,s)` | DECIMALと同じ | SQL-92。ほとんどのDBで同一の動作 |
| `NUMBER(p,s)` | Oracleの汎用数値型 | INT、FLOAT、DECIMALを包含する。Oracle固有 |
| `MONEY` | 通貨値 | SQL Server固有 |
| `SMALLMONEY` | より狭い範囲の通貨値 | SQL Server固有 |

### 浮動小数点型

| 型 | サイズ | 備考 |
| ----------------------------- | ------------ | ------------------------------------- |
| `FLOAT(n)` | 4または8バイト | 近似値。丸め誤差が生じる可能性がある |
| `REAL` | 4バイト | ほとんどのデータベースでFLOATと同等 |
| `DOUBLE` / `DOUBLE PRECISION` | 8バイト | より高精度の浮動小数点数。近似値 |

> **金額には浮動小数点型を用いない。** 代わりに`DECIMAL`を用いる。

---

##  文字型・文字列型

| 型 | 説明 | 備考 |
| ------------- | ----------------------- | ---------------------------------------- |
| `CHAR(n)` | 固定長文字列 | スペースで埋められる。SQL-86 |
| `VARCHAR(n)` | 可変長文字列 | 最も一般的に使用される。SQL-92 |
| `VARCHAR2(n)` | 可変長文字列 | VARCHARを改良したOracle固有の型 |
| `NCHAR(n)` | 固定長Unicode | SQL-99。多言語データ向け |
| `NVARCHAR(n)` | 可変長Unicode | SQL-99。国際的なアプリケーション向け |
| `TEXT` | 大きなテキスト（固定の上限なし） | MySQL / PostgreSQL |
| `TINYTEXT` | 最大255バイト | MySQL固有 |
| `MEDIUMTEXT` | 最大16 MB | MySQL固有 |
| `LONGTEXT` | 最大4 GB | MySQL固有 |
| `CLOB` | 文字型ラージオブジェクト | Oracle / DB2。SQL-99標準 |
| `STRING` | 文字列型の別名 | BigQuery、Hive |

---

##  日付・時刻型

| 型 | 格納内容 | 備考 |
| -------------------------- | ------------------------------ | -------------------------------------- |
| `DATE` | 年、月、日 | SQL-92標準 |
| `TIME` | 時、分、秒 | SQL-92標準 |
| `TIME WITH TIME ZONE` | 時刻 + タイムゾーンオフセット | SQL-92 |
| `DATETIME` | 日付 + 時刻（タイムゾーンなし） | MySQL。グローバルなアプリケーションでは避ける |
| `TIMESTAMP` | 日付 + 時刻（Unixベース） | SQL-92。タイムゾーンの扱いは実装により異なる |
| `TIMESTAMP WITH TIME ZONE` | 日付 + 時刻 + タイムゾーン | SQL-99。グローバルな用途に推奨 |
| `INTERVAL` | 期間 / 時間幅 | SQL-92。例：'3 months'、'2 days' |
| `YEAR` | 年のみ | MySQL固有 |
| `SMALLDATETIME` | 日付 + 時刻（分単位の精度） | SQL Server固有 |
| `DATETIME2` | 高精度の日付 + 時刻 | SQL Server 2008+ |
| `DATETIMEOFFSET` | 日付 + 時刻 + タイムゾーンオフセット | SQL Server固有 |

---

##  バイナリ型

| 型 | 説明 | 備考 |
| -------------- | ---------------------- | -------------------------------------- |
| `BINARY(n)` | 固定長バイナリ | CHARに相当するバイナリ型 |
| `VARBINARY(n)` | 可変長バイナリ | VARCHARに相当するバイナリ型 |
| `BLOB` | バイナリラージオブジェクト | 画像、ファイル、音声。SQL-99 |
| `TINYBLOB` | 最大255バイト | MySQL固有 |
| `MEDIUMBLOB` | 最大16 MB | MySQL固有 |
| `LONGBLOB` | 最大4 GB | MySQL固有 |
| `BYTEA` | バイト配列 | PostgreSQL固有 |
| `RAW(n)` | 生のバイナリデータ | Oracle固有 |
| `IMAGE` | バイナリデータ（旧式） | SQL Server。VARBINARY(MAX)に置き換えられた |

---

## 真偽値型

| 型 | 値 | 備考 |
| ------------------ | ------------------- | ------------------------------------------- |
| `BOOLEAN` / `BOOL` | TRUE / FALSE / NULL | SQL-99標準。MySQLではTINYINT(1)として格納される |
| `BIT` | 0 / 1 | SQL Server、MySQL。ベンダー固有 |
| `BIT(n)` | nビットのビット列 | SQL-92標準 |

---

##  半構造化型・複合型

_これらの型は、2010年代にNoSQLとビッグデータの台頭に伴って注目されるようになった。_

| 型 | 説明 | 対応製品 |
| ---------------- | --------------------------------------------------- | --------------------------------------------- |
| `JSON` | ネイティブなJSONの格納 | MySQL 5.7+、PostgreSQL 9.2+、SQL Server 2016+ |
| `JSONB` | バイナリJSON（より高速なインデックス作成） | PostgreSQL固有 |
| `XML` | XML文書の格納 | SQL:2003標準 |
| `ARRAY` | 値の順序付きリスト | PostgreSQL、BigQuery |
| `STRUCT` / `ROW` | 名前と型を持つフィールド（レコードのようなもの）。ROWはSQL標準 | BigQuery、PostgreSQL |
| `MAP` | キーと値の組 | BigQuery、Hive、Spark SQL |
| `VARIANT` | スキーマが柔軟な半構造化データ | Snowflake固有 |
| `OBJECT` | JSONオブジェクト（スキーマオンリード） | Snowflake固有 |

---

##  特殊型・現代的な型

### 識別子・自動採番

| 型 | 説明 | 備考 |
| --------------------------- | -------------------------- | ------------------------------------------------ |
| `UUID` / `UNIQUEIDENTIFIER` | 128ビットのグローバル一意識別子 | PostgreSQL（UUID）、SQL Server（UNIQUEIDENTIFIER） |
| `SERIAL` | 自動採番される整数 | PostgreSQL。SEQUENCEの略記 |
| `AUTOINCREMENT` | 自動採番される整数 | SQLite |
| `IDENTITY` | 自動採番（標準） | SQL:2003。GENERATED ALWAYS AS IDENTITYによる |

### 列挙型

| 型 | 説明 | 備考 |
| ------ | -------------------------------------- | ----------------- |
| `ENUM` | あらかじめ定義された文字列値の集合 | MySQL、PostgreSQL |
| `SET` | あらかじめ定義されたリストから選ぶ複数の値 | MySQL固有 |

### ネットワーク・アドレス

| 型 | 説明 | 備考 |
| --------- | -------------------- | ------------------- |
| `INET` | IPv4またはIPv6アドレス | PostgreSQL固有 |
| `CIDR` | IPネットワークアドレス | PostgreSQL固有 |
| `MACADDR` | MACアドレス | PostgreSQL固有 |

### 空間・地理

| 型 | 説明 | 備考 |
| ------------ | ------------------------------------ | ----------------------------- |
| `GEOMETRY` | 汎用的な空間データ | PostGIS、MySQL、SQL Server |
| `GEOGRAPHY` | 測地系の空間データ（地球の曲率を考慮） | PostGIS、SQL Server、BigQuery |
| `POINT` | 単一の座標 | 空間型ファミリーの一部 |
| `LINESTRING` | 点の列 | 空間型ファミリーの一部 |
| `POLYGON` | 閉じた図形 | 空間型ファミリーの一部 |

### AI・機械学習

| 型 | 説明 | 備考 |
| -------- | ---------------------------- | ------------------------------------------------ |
| `VECTOR` | 高次元の浮動小数点数配列 | pgvector（PostgreSQL）、MySQL 9+、SQL Server 2025 |

_AI/MLパイプラインにおける類似度検索のための埋め込みベクトルを格納するために用いられる。_

### SQL Server固有の手続き用の型

| 型 | 説明 |
| ------------- | ---------------------------------------------- |
| `HIERARCHYID` | 木構造の階層内の位置を表す |
| `TABLE` | プロシージャ内で用いるテーブル値変数 |
| `CURSOR` | データベースカーソルへの参照 |
| `SQL_VARIANT` | さまざまなSQL Serverのデータ型の値を格納する |

---

##  型の互換性マトリクス

| 分類 | MySQL | PostgreSQL | SQL Server | Oracle | BigQuery | Snowflake |
| -------- | -------- | ---------- | ----------- | ------- | -------- | --------- |
| 整数 | OK | OK | OK | OK | OK | OK |
| DECIMAL | OK | OK | OK | OK | OK | OK |
| VARCHAR | OK | OK | OK | OK | OK | OK |
| BOOLEAN | OK | OK | NG（BITを使用） | NG | OK | OK |
| JSON | OK 5.7+ | OK | OK 2016+ | OK 12c+ | OK | OK |
| ARRAY | NG | OK | NG | NG | OK | OK |
| UUID | NG（ネイティブ） | OK | OK | NG | NG | OK |
| VECTOR | OK 9+ | OK pgvector | OK 2025 | OK 23ai | NG | OK |

---

##  型選択の主要原則

1. **利便性より精度**：金額には`DECIMAL`を用い、決して`FLOAT`を用いない
2. **既定でUnicode**：テキストには`NVARCHAR` / UTF-8照合順序を用いた`VARCHAR`を優先する
3. **タイムゾーンの考慮**：グローバルなアプリケーションには`TIMESTAMP WITH TIME ZONE`を用いる
4. **十分な最小の型**：`INT`で足りる場合に`BIGINT`を用いない
5. **JSONと列**：照会対象となるフィールドには構造化された列を優先し、`JSON`は真に柔軟なスキーマが必要な場合にのみ用いる
6. **AIワークロードにはVECTOR**：RAGや類似度検索のためにMLの埋め込みを格納する場合は`VECTOR`型を用いる

---

##  移植性に関する注意

- ベンダー固有の型は実務で広く用いられているが、SQLの実装間で一様に移植できるわけではない。
- ベンダー拡張として生まれ、後に部分的に標準化された型もある（例：`JSON`、`UUID`）一方で、ベンダー固有のままの型もある。
- 移植性のあるSQLを書く場合は、標準の型（SQL-92/99/2003）を優先し、ベンダー固有の別名を避ける。

# SQLのデータ型：歴史的変遷


本ページでは、リレーショナルデータベースの黎明期からクラウドとAIの現代に至るまでのSQLのデータ型の歴史をたどる。


---


## 1970年代：リレーショナルデータベースの誕生


Edgar F. Coddは1970年にIBMでリレーショナルモデルを提唱した。初期のプロトタイプ（System R、INGRES）は数値型と文字型の原始的なサポートを導入した。これらは今日のSQLの型の概念上の祖先である。

- 基本的な整数型と浮動小数点型が登場する
- 固定長文字列（`CHAR`の前身）が導入される
- 正式な標準はまだなく、ベンダーごとに異なる方法がとられていた

---


## 1986年：SQL-86（最初のANSI標準）


米国国家規格協会（ANSI）が最初のSQL標準を公表した。


**標準化された中核的な型：**

- `CHAR(n)`：固定長文字列
- `INTEGER` / `INT`：整数
- `SMALLINT`：より小さな整数
- `FLOAT` / `REAL`：浮動小数点数
- `DECIMAL(p,s)` / `NUMERIC(p,s)`：真数
> これによりベンダーは共通の基盤を得たが、多くのベンダーは独自の型でこれを拡張した。

---


## 1989年：SQL-89（小改訂）


整合性制約を明確化し、曖昧な点を修正した小規模な更新である。主要な新しいデータ型はないが、標準を強化した。


---


## 1992年：SQL-92（SQL2）、重要な節目


最も影響の大きい改訂である。現代のSQLの型システムの多くはここに根ざしている。


**追加された新しい型：**

- `VARCHAR(n)`：可変長文字列
- `DATE`：暦日（年、月、日）
- `TIME`：時刻
- `TIMESTAMP`：日付 + 時刻の組合せ
- `INTERVAL`：二つの時点間の期間
- `BIT(n)` / `BIT VARYING(n)`：ビット列
- `NCHAR(n)` / `NVARCHAR(n)`：各国語文字集合（Unicodeサポートの始まり）
- `DOUBLE PRECISION`：より高精度の浮動小数点数
> SQL-92は事実上の基盤となった。現代のほとんどのデータベースは今なおこれに準拠している。

---


## 1999年：SQL-99（SQL3）


SQLは純粋なリレーショナル言語から、オブジェクト指向のデータや複合的なデータをサポートする方向へと進化した。


**追加された新しい型：**

- `BOOLEAN`：真偽値（ついに標準化された）
- `BLOB`：バイナリラージオブジェクト（画像、ファイルなど）
- `CLOB`：文字型ラージオブジェクト（大きなテキスト）
- `ARRAY`：値の順序付きコレクション
- `ROW`：複合型・構造体に似た型
- `REF`：参照型（オブジェクトリレーショナル）
> PostgreSQLとOracleが、標準を超えた革新を先導し始めた。

---


## 2003年：SQL:2003


SQLとXMLの統合、および自動生成機能の追加に重点が置かれた。


**主な内容：**

- `XML`型：ネイティブなXMLの格納
- `GENERATED ALWAYS AS IDENTITY`：標準化された自動採番
- 多重集合型が導入された
- ウィンドウ関数が正式化された（データの処理方法に影響を与えた）

---


## 2006年：SQL:2006


XQueryのサポートによりXMLとの統合を深めた。主にXMLを多用する用途向けの限定的な更新である。


---


## 2008年：SQL:2008

- `TRUNCATE TABLE`が標準化された
- `FETCH FIRST n ROWS` / `OFFSET`句が追加された
- 型の細かな改良

---


## 2011年：SQL:2011


**テンポラルデータ**のサポート、すなわちデータの過去の状態の格納と照会を導入した。


**新しい概念：**

- `PERIOD FOR`構文
- `AS OF SYSTEM TIME`クエリ
- バイテンポラルテーブル（アプリケーション時間 + システム時間）

---


## 2010年代：NoSQLとビッグデータの時代


インターネット規模のデータが爆発的に増加するにつれ、リレーショナルデータベースは新たな課題に直面した。新しい型システムを備えた新しいプラットフォームが登場した。


**主な変化：**

- **JSON**のネイティブサポートが追加された（2012年にPostgreSQL 9.2、2015年にMySQL 5.7）
- より高速なインデックス作成のため、**JSONB**（バイナリJSON）がPostgreSQL 9.4（2014年）で導入された
- PostgreSQLで**ARRAY**型が実用的になった
- クラウドデータウェアハウス（BigQuery、Redshift、Snowflake）が`STRUCT`、`ARRAY`、`MAP`、`VARIANT`を導入した
- `UUID`が主キーの型として一般的になった
- 空間型（`GEOMETRY`、`GEOGRAPHY`）がPostGISを通じて標準化された

---


## 2016年：SQL:2016


ついに**JSON**をSQL仕様の一部として標準化した。

- `JSON_VALUE()`、`JSON_QUERY()`、`JSON_TABLE()`関数
- 半構造化データが標準において第一級の存在となる

---


## 2020年代：クラウド、AI、ベクトルの時代


AIと機械学習の台頭が、データ型の革新の新たな波をもたらした。


**主な進展：**

- **`VECTOR`**型（PostgreSQL向けのpgvector拡張、2021年）：AI/MLの類似度検索のための高次元の埋め込みを格納する
- Snowflakeの**`VARIANT`** / **`OBJECT`**：スキーマが柔軟な半構造化データの格納
- BigQueryの`JSON`ネイティブ型（2022年）
- MySQL、SQL Server、クラウドデータベースにベクトル検索機能が追加された
- グローバルなSaaSアプリケーションにとって**`TIMESTAMP WITH TIME ZONE`**が不可欠となる

---


## 年表のまとめ


| 年 | 標準 / 出来事 | 導入された主な型 |
| --------- | ----------------------- | ---------------------------------------- |
| 1970年代 | Coddのリレーショナルモデル | 概念上の整数、文字 |
| 1986 | SQL-86（ANSI） | CHAR、INTEGER、FLOAT、DECIMAL |
| 1992 | SQL-92 | VARCHAR、DATE、TIME、TIMESTAMP、INTERVAL |
| 1999 | SQL-99 | BOOLEAN、BLOB、CLOB、ARRAY、ROW |
| 2003 | SQL:2003 | XML、IDENTITY |
| 2011 | SQL:2011 | テンポラル型 / バイテンポラル型 |
| 2012–2015 | ベンダーによる革新 | JSON、JSONB、UUID |
| 2016 | SQL:2016 | JSONの標準化 |
| 2021+ | AI/MLの時代 | VECTOR、VARIANT、OBJECT |

## CTE（共通テーブル式）

# 概要


共通テーブル式（CTE）とは、`WITH`句を用いてクエリの冒頭で定義される、名前付きの一時的な結果セットである。CTEはそのクエリの実行中にのみ存在し、メインクエリ内でテーブルと同様に名前で参照できる。


CTEは、深く入れ子になったサブクエリに代わる主要な手段である。CTEは、ロジックを上から下へ順に処理される個別の名前付きの段階に分けることで、複雑なクエリを読みやすくする。


---


# 基本構文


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


複数のCTEはカンマで連結できる。後続の各CTEは、それより上で定義された任意のCTEを参照できる。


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


# 8段階の実行モデルとの関係


CTEはメインクエリの前に定義され、8段階の実行ステップそのものには含まれない。CTEは前処理の層、すなわちメインクエリが利用できる名前付きの中間テーブルとして機能する。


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


# CTEとサブクエリ：長所と短所


CTEとサブクエリはいずれも、あるクエリを別のクエリの中に埋め込むことを可能にする。両者は四つの観点で異なる。


## 1 可読性


サブクエリはメインクエリの内部に入れ子になり、内側から外側へと読まなければならない。CTEはメインクエリの前に宣言され、上から下へと読まれるため、処理ステップの自然な順序と一致する。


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


**優位：CTE**


## 2 再利用性


サブクエリは無名でインラインであるため、同じクエリ内で同じロジックが2回必要な場合は、2回記述しなければならない。CTEは名前を持ち、同じクエリ内で何度でも参照できる。


**優位：CTE**


## 3 性能


サブクエリはクエリオプティマイザから完全に見えるため、インライン化されてメインクエリとともに最適化されうる。一部のエンジンでは、CTEは最適化の境界をもたらす。


特にPostgreSQLでは次のとおりである。

- **バージョン12より前**：CTEは常にマテリアライズされ（1回計算されてキャッシュされ）、最適化の障壁として機能していた。
- **バージョン12以降**：プランナーが自動的に判断する。動作を明示的に制御することもできる。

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


同じCTEが複数回参照される場合、`MATERIALIZED`は全体の計算量を削減しうる。1回しか参照されない場合は、通常`NOT MATERIALIZED`の方がよりよい最適化を可能にする。


**優位：場合による**


## 4 配置と機能


サブクエリは`WHERE`、`FROM`、`SELECT`の内部に記述できる。CTEはメインクエリの前に宣言しなければならず、インラインでは定義できない。ただし、CTEに限り`WITH RECURSIVE`による再帰クエリをサポートしており、これはサブクエリでは表現できない。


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


**優位：配置の柔軟性ではサブクエリ、再帰クエリではCTE**


## まとめの表


| 観点 | サブクエリ | CTE |
|---|---|---|
| 可読性 | 入れ子、内側から外側へ | 平坦、上から下へ |
| クエリ内での再利用性 | 同一のロジックを繰り返す必要がある | 名前で何度でも参照できる |
| オプティマイザとの統合 | 完全な最適化 | 古いエンジンでは境界となる。PostgreSQL 12+では制御可能 |
| 記述可能な位置 | `WHERE`、`FROM`、`SELECT` | メインクエリの前のみ |
| 再帰クエリ | サポートされない | `WITH RECURSIVE`によりサポートされる |


## それぞれの使い分け

- ロジックが短く、1回しか用いられず、`WHERE`や`SELECT`の内部に自然に収まる場合は、**サブクエリ**を用いる。
- 同じロジックを再利用する場合、入れ子が2階層を超える場合、または再帰的な走査が必要な場合は、**CTE**を用いる。

## psql：メタコマンド

psqlのメタコマンド（バックスラッシュコマンド）は、PostgreSQLサーバーに送信されるのではなく、psqlクライアントによって解釈される。これらは、セッション、データベースカタログ、クエリバッファ、出力設定、ラージオブジェクトを管理する。

## 作成

新しい永続的な成果物、すなわちデータベースオブジェクト、ディスク上のファイル、またはテーブルの新しい行を生成するコマンド。

| コマンド | 対象 | 説明 |
|---|---|---|
| `\lo_import <file> [comment]` | ラージオブジェクト | ローカルファイルを新しいラージオブジェクトとしてデータベースにインポートし、割り当てられたOIDを出力する |
| `\w <file>` | ファイル | 現在のクエリバッファを新しいファイルに書き込む |
| `\copy {table\|query} FROM <file> [opts]` | テーブルの行 | ローカルファイルからテーブルに行を一括挿入する |

## 読み取り

いかなる状態も変更せずに情報を取得または表示するコマンド。

### データベースカタログ

`[+]`は省略可能な`+`接尾辞を表し、付けると追加の列（例：サイズ、所有者、説明）で出力が拡張される。例えば、`\dt`はテーブルを一覧表示し、`\dt+`はそれに加えてディスク上のサイズとコメントも表示する。

| コマンド | 対象 | 説明 |
|---|---|---|
| `\l[+] [pattern]` | データベース | データベースを一覧表示する（`+`でサイズ、テーブルスペース、説明を表示） |
| `\d[+] [pattern]` | 任意のオブジェクト | テーブル、ビュー、インデックス、シーケンス、または複合型の詳細を表示する |
| `\dt[+] [pattern]` | テーブル | テーブルを一覧表示する |
| `\dv[+] [pattern]` | ビュー | ビューを一覧表示する |
| `\dm[+] [pattern]` | マテリアライズドビュー | マテリアライズドビューを一覧表示する |
| `\di[+] [pattern]` | インデックス | インデックスを一覧表示する |
| `\ds[+] [pattern]` | シーケンス | シーケンスを一覧表示する |
| `\df[+] [pattern]` | 関数 | 関数とプロシージャを一覧表示する |
| `\sf[+] <func>` | 関数 | 関数の完全なソース定義を表示する |
| `\sv[+] <view>` | ビュー | ビューの完全な定義を表示する |
| `\dT[+] [pattern]` | データ型 | データ型とドメインを一覧表示する |
| `\dn[+] [pattern]` | スキーマ | スキーマを一覧表示する |
| `\db[+] [pattern]` | テーブルスペース | テーブルスペースを一覧表示する |
| `\du[+] [pattern]` / `\dg[+]` | ロール | ロール（ユーザーとグループ）を一覧表示する |
| `\dp [pattern]` / `\z` | 権限 | テーブル、ビュー、シーケンスに対するアクセス権限を一覧表示する |
| `\dx[+] [pattern]` | 拡張機能 | インストールされた拡張機能を一覧表示する |
| `\dE[+] [pattern]` | 外部テーブル | 外部テーブルを一覧表示する |
| `\des[+] [pattern]` | 外部サーバー | 外部サーバーを一覧表示する |
| `\dew[+] [pattern]` | 外部データラッパー | 外部データラッパーを一覧表示する |
| `\dF[+] [pattern]` | テキスト検索 | テキスト検索の設定を一覧表示する |

### ラージオブジェクト

| コマンド | 対象 | 説明 |
|---|---|---|
| `\lo_list` | ラージオブジェクト | すべてのラージオブジェクトをOIDとコメントとともに一覧表示する |
| `\lo_export <loid> <file>` | ラージオブジェクト | ラージオブジェクトをローカルファイルにエクスポートする |

### セッション / バッファ / 履歴

| コマンド | 対象 | 説明 |
|---|---|---|
| `\conninfo` | 接続 | 現在の接続（データベース、ユーザー、ホスト、ポート）を表示する |
| `\p` | クエリバッファ | 現在のクエリバッファを表示する |
| `\s [file]` | 履歴 | コマンド履歴を表示する（またはファイルに保存する） |
| `\set` | 変数 | 現在設定されているすべてのpsql変数を一覧表示する |

### 実行

クエリまたはスクリプトをサーバーに送信し、結果を表示するコマンド。データベースに対して行われる操作は、メタコマンドそのものではなく、SQLの内容によって決まる。

| コマンド | 対象 | 説明 |
|---|---|---|
| `\g [file\|pipe]` / `\go` | クエリバッファ | クエリバッファをサーバーに送信し、結果を表示する |
| `\i <file>` | スクリプトファイル | ファイルからSQLコマンドを読み込んで実行する |
| `\ir <file>` | スクリプトファイル | `\i`と同じであるが、パスを現在のスクリプトからの相対パスとして解決する |
| `\! [cmd]` | シェル | シェルコマンドを実行し、その出力を表示する |
| `\copy {table\|query} TO <file> [opts]` | テーブルの行 | クエリ結果をローカルファイルにエクスポートする |

## 更新

既存のセッション状態、設定、またはリソースを、作成も破棄もせずに変更するコマンド。

### 接続

| コマンド | 対象 | 説明 |
|---|---|---|
| `\c[onnect] [db [user [host [port]]]]` | 接続 | 別のデータベースまたはロールに切り替える |
| `\password [user]` | ロールのパスワード | ロールのパスワードを変更する（入力を求め、入力内容は表示されない） |

### クエリバッファ

| コマンド | 対象 | 説明 |
|---|---|---|
| `\e [file [line]]` | クエリバッファ | `$EDITOR`でバッファを開き、保存された結果でバッファを置き換える |

### 出力設定

| コマンド | 対象 | 説明 |
|---|---|---|
| `\a` | 整列 | 列の出力を整列と非整列の間で切り替える |
| `\H` | 形式 | HTML出力モードを切り替える |
| `\t [on\|off]` | タプルのみ | ヘッダーとフッターの表示を切り替える |
| `\x [on\|off\|auto]` | 拡張表示 | 拡張（縦方向）出力を切り替える |
| `\pset <option> [value]` | 表示設定 | 任意の表示オプション（border、format、nullなど）を設定する |
| `\f [sep]` | フィールド区切り文字 | 非整列出力における列の区切り文字を設定する |
| `\C [title]` | 表のキャプション | 結果の表のキャプション文字列を設定する |
| `\T [attr]` | HTMLのtableタグ | HTMLの`<table>`要素の属性を設定する |
| `\timing [on\|off]` | 時間計測 | クエリの実行時間の表示を切り替える |
| `\o [file\|pipe]` | 出力先 | すべてのクエリ出力をファイルまたはパイプにリダイレクトする |

### 変数

| コマンド | 対象 | 説明 |
|---|---|---|
| `\set <name> <value>` | psql変数 | psql変数を作成または上書きする |
| `\setenv <name> <value>` | 環境変数 | このセッションのシェル環境変数を設定する |

## 削除

リソースを削除または破棄するコマンド。

| コマンド | 対象 | 説明 |
|---|---|---|
| `\r` | クエリバッファ | クエリバッファをリセット（消去）し、保留中の入力をすべて取り消す |
| `\unset <name>` | psql変数 | psql変数を削除する |
| `\lo_unlink <loid>` | ラージオブジェクト | OIDを指定してデータベースからラージオブジェクトを削除する |
| `\q` | セッション | psqlを終了する |
