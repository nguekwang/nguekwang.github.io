---
title: SQL > DML
---

## 記法

### DISTINCTとALL

| キーワード | 動作 |
|---|---|
| `DISTINCT` | 結果から重複行を除去する |
| `ALL`（既定） | 重複を含むすべての行を保持する |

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

### 範囲・パターン述語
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

### 作成（Create）

| コマンド | 説明 |
|---|---|
| `INSERT INTO {table_name} ({columns}) VALUES ({values})` | リテラル値で1行以上を挿入する |
| `INSERT INTO {table_name} ({columns}) SELECT {columns} FROM {source_table}` | クエリ結果から導出した行を挿入する |
| `INSERT INTO {table_name} DEFAULT VALUES` | すべての列の既定値を用いて1行を挿入する |

### 読み取り（Read）

| 段階 | 記述順序 |
|---|---|
| 1 | `SELECT` |
| 2 | `FROM` |
| 3 | `JOIN` |
| 4 | `WHERE` |
| 5 | `GROUP BY` |
| 6 | `HAVING` |
| 7 | `ORDER BY` |
| 8 | `LIMIT` |

| 段階 | 実行順序 | 説明 |
|---|---|---|
| 1 | `FROM` | テーブルを指定する |
| 2 | `JOIN` | 結合するテーブルを指定する |
| 3 | `ON`, `USING` | 結合条件を指定する |
| 4 | `WHERE` | 行を絞り込む |
| 5 | `GROUP BY` / 集約関数 | 集約単位を定義する / レコードの粒度を変更する |
| 6 | `HAVING` | レコードの粒度を変更した後に行を絞り込む |
| 7 | `SELECT` | 列を選択する |
| 8 | `ORDER BY` | 並べ替える |
| 9 | `LIMIT` | 行数を指定する |


#### JOIN

**JOINの内部動作**

JOINはいずれの種類も、CROSS JOINを土台とする2段階の処理として理解できる。

手順1：CROSS JOINから始める。

**CROSS JOIN**は、両テーブルの**直積**を返す。すなわち、左テーブルのすべての行が右テーブルのすべての行と組み合わされる。ON条件は不要であり、指定することもできない。

```sql
SELECT *
FROM {table_a}
CROSS JOIN {table_b};
```

エンジンはまず、テーブルAのすべての行をテーブルBのすべての行と組み合わせ、完全な直積を生成する。この時点ではまだ条件は評価されない。両テーブルの列は横に並べて配置される（統合されることはなく、共通の列名であっても別々の列として残る）。

手順2：`ON`句を用いて行を絞り込む。

ON条件を満たす行が一致とみなされる。一致しない行の扱いはJOINの種類によって異なる。

| 動作 | JOINの種類 |
|---|---|
| 一致しない行をすべて破棄する（ON条件におけるNULLは不一致として扱う） | `INNER JOIN` |
| `FROM`テーブルの不一致行を保持し、もう一方の側をNULLで埋める | `LEFT OUTER JOIN` |
| `JOIN`テーブルの不一致行を保持し、もう一方の側をNULLで埋める | `RIGHT OUTER JOIN` |
| **両方**のテーブルの不一致行を保持し、反対側をNULLで埋める | `FULL OUTER JOIN` |
| 手順2を完全に省略し、そのままの直積を返す | `CROSS JOIN` |

**重要：技術的には列が統合されることはない**
ON句は比較する値を指定するが、2つの列を1つに統合するわけではない。`A.id`と`B.id`はいずれも結果セットに残る。一方のみが必要な場合は、`SELECT`句でもう一方を明示的に除外する。

- 列名が同じ場合は、`USING({column_name})`を使用できる。
- `LEFT JOIN`、`RIGHT JOIN`、`FULL JOIN`を行った場合、空の列には`NULL`が入る。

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
- `ON`句がない場合、直積が得られる。
- 可能な限り**インデックスが付いた列**で結合する。これによりパフォーマンスが大幅に向上する。

| JOINの種類 | 返す行 | ON条件の要否 |
|---|---|---|
| INNER JOIN | **両方**のテーブルで一致する行 | 必要 |
| LEFT JOIN | 左側のすべての行 + 一致した右側の行（不一致はNULL） | 必要 |
| RIGHT JOIN | 右側のすべての行 + 一致した左側の行（不一致はNULL） | 必要 |
| FULL OUTER JOIN | 両テーブルのすべての行（いずれの側でも不一致はNULL） | 必要 |
| CROSS JOIN | 直積（すべての行 x すべての行） | 不要 |
| SELF JOIN | テーブルをそれ自身と結合する（別名が必要）。任意のJOINの種類で実装され、一般には`LEFT JOIN`（不一致行を含む）または`INNER JOIN`（一致行のみ）を用いる。 | 必要 |

`JOIN`は、2つ以上のテーブルの行を、それらの間の関連する列に基づいて結合する。これは、リレーショナルデータベースにおいて複数のテーブルにまたがるデータを照会する主要な方法である。

| | | 説明 |
|---|---|---|
| 1 | `INNER JOIN` | **両方**のテーブルで一致する値を持つ行のみを返す。 |
| 2 | `LEFT OUTER JOIN` | **左テーブルのすべての行**と、右テーブルの一致した行を返す。右側の不一致行はNULLとして現れる。 |
| 3 | `RIGHT OUTER JOIN` | **右テーブルのすべての行**と、左テーブルの一致した行を返す。左側の不一致行はNULLとして現れる。 |
| 4 | `FULL OUTER JOIN` | **両テーブルのすべての行**を返す。いずれの側の不一致行もNULLとして現れる。 |
| * | `SELF JOIN` | テーブルを**それ自身と**結合する。2つの「コピー」を区別するために別名を用いる。単一テーブル内の階層的・関係的データ（例：従業員とその上司）に有用である。SELF JOINは独立したキーワードではなく、同じテーブルに2つの別名を付けたうえで、任意のJOINの種類（一般には`LEFT JOIN`または`INNER JOIN`）を用いて実装される。 |

## 3つ以上のテーブルの結合
JOIN句を順に連ねる。各JOINは、既存の結果セットに新しいテーブルを結び付ける。

## UNION
集合論では、どの集合においてもすべての要素は一意である。したがって、`UNION`は既定で`UNION DISTINCT`を意味する。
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

ウィンドウ関数 = 現在の行に関連する行の集合にわたって値を計算するが、**行ごとに**1つの値を返す（行を集約しない）。

使用可能な場所：`SELECT`、`ORDER BY`のみ。`WHERE`、`HAVING`、`GROUP BY`では使用できない。ウィンドウの結果で絞り込むには、サブクエリまたはCTEで囲む。

### OVER()句

```sql
function() OVER (
    PARTITION BY col_any              -- optional
    ORDER BY col_any [ASC|DESC]       -- optional for some, required for others
    ROWS|RANGE BETWEEN ... AND ...    -- optional frame clause
)
```

3つの下位句はいずれも省略可能である。中身が空の`OVER()`も有効であり、「結果セット全体を1つのウィンドウとして適用する」ことを意味する。

#### PARTITION BY

| | |
|---|---|
| あり | 行を独立したグループに分割し、関数はグループごとにリセットされる |
| なし | 結果セット全体が1つのグループとして扱われる |

指定可能なもの：列参照、式（`GROUP BY`と同じ）

```sql
-- with PARTITION BY: rank resets per department
RANK() OVER (PARTITION BY dept_varchar ORDER BY salary_int DESC)

-- without PARTITION BY: rank across all rows
RANK() OVER (ORDER BY salary_int DESC)
```

#### ORDER BY

| 関数 | ORDER BYの要否 |
|---|:---:|
| `RANK`, `DENSE_RANK`, `ROW_NUMBER` | OK |
| `LAG`, `LEAD` | OK |
| `FIRST_VALUE`, `LAST_VALUE` | 任意（ないと無意味） |
| ウィンドウ関数としての`SUM`, `COUNT`, `AVG` | 任意 |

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

`ROWS`は物理的な行を数える。`RANGE`は、現在の行と同じORDER BYの値を持つすべての行を含む（同順位を扱う）。

### 他の種類の関数との比較

| | スカラー | 集約 | ウィンドウ |
|---|---|---|---|
| 参照範囲 | 1行 | N行 -> 1グループ | N行（ウィンドウ） |
| 行を集約するか | いいえ | はい | いいえ |
| 戻り値 | 入力行ごとに1つの値 | グループごとに1つの値 | 入力行ごとに1つの値 |
| 必要なもの | — | `GROUP BY`または`SELECT`単独 | `OVER (...)` |
| `WHERE` | OK | NG | NG |
| `HAVING` | OK | OK | NG |
| `SELECT` | OK | OK | OK |
| `ORDER BY` | OK | OK | OK |

### 主なウィンドウ関数

| 関数 | シグネチャ | 概要 | 例 |
|---|---|---|---|
| `ROW_NUMBER` | `ROW_NUMBER()` | 行ごとの連番の整数（同順位なし） | `ROW_NUMBER() OVER (ORDER BY score_int DESC)` |
| `RANK` | `RANK()` | 同順位の後に欠番がある順位（1, 1, 3…） | `RANK() OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `DENSE_RANK` | `DENSE_RANK()` | 同順位の後に欠番がない順位（1, 1, 2…） | `DENSE_RANK() OVER (ORDER BY score_int DESC)` |
| `FIRST_VALUE` | `FIRST_VALUE(col_any)` | ウィンドウ内の最初の行の`col`の値 | `FIRST_VALUE(score_int) OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `LAST_VALUE` | `LAST_VALUE(col_any)` | ウィンドウ内の最後の行の`col`の値 | `LAST_VALUE(score_int) OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `LAG` | `LAG(col_any, n_int)` | 現在の行の`n`行前の`col`の値 | `LAG(price_int, 1) OVER (ORDER BY date_date)` |
| `LEAD` | `LEAD(col_any, n_int)` | 現在の行の`n`行後の`col`の値 | `LEAD(price_int, 1) OVER (ORDER BY date_date)` |


# 更新（Update）
| コマンド | 説明 |
|---|---|
| `MERGE INTO {target_table} USING {source_table} ON {condition} WHEN MATCHED THEN {update_action} WHEN NOT MATCHED THEN {insert_action}` | 一致がない場合は挿入し、一致がある場合は更新する |

# 削除（Delete）
| コマンド | 説明 |
|---|---|
| `DELETE FROM {table_name} WHERE {condition}` | すべての行を1行ずつ削除する（トランザクション処理であり、低速） |


## スカラー式

スカラー関数はスカラー式の部分集合である。行ごとに単一の値に評価されるものはすべてスカラー式であり、いずれも同じ句の位置で使用できる。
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

例（NULLでない値を1としてフラグ付けする）：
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
スカラー関数 = 1つ（または複数）の値を受け取り、1つの値を返す（1行ずつ処理する）。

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
