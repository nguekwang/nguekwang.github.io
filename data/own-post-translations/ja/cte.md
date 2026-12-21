---
title: CTE（共通テーブル式）
---

# 概要


共通テーブル式（Common Table Expression、CTE）とは、クエリの冒頭で`WITH`句を用いて定義される、名前付きの一時的な結果セットである。CTEは当該クエリの実行中にのみ存在し、メインクエリ内ではテーブルと同様に名前で参照できる。


CTEは、深く入れ子になったサブクエリに代わる主要な手段である。ロジックを個別の名前付き段階に分割し、上から下へ順に処理させることで、複雑なクエリを読みやすくする。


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


複数のCTEはカンマで区切って連結できる。後続の各CTEは、それより上で定義された任意のCTEを参照できる。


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


CTEはメインクエリより前に定義され、8つの実行段階そのものには含まれない。CTEは前処理層として機能する。すなわち、メインクエリが利用できる名前付きの中間テーブルである。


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


# CTEとサブクエリの比較：長所と短所


CTEとサブクエリはいずれも、クエリの中に別のクエリを埋め込むことができる。両者は次の4つの観点で異なる。


## 1 可読性


サブクエリはメインクエリの内部に入れ子になるため、内側から外側へ読まなければならない。CTEはメインクエリの前に宣言され、上から下へ読むことができるため、処理段階の自然な順序と一致する。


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


サブクエリは無名かつインラインであるため、同一クエリ内で同じロジックが2回必要な場合は、2回記述しなければならない。CTEは名前を持ち、同一クエリ内で何度でも参照できる。


**優位：CTE**


## 3 パフォーマンス


サブクエリはクエリオプティマイザから完全に可視であり、メインクエリとともにインライン展開して最適化できる。一方、一部のエンジンでは、CTEが最適化の境界を生じさせる。


特にPostgreSQLでは、次のとおりである。

- **バージョン12より前**：CTEは常にマテリアライズ（1回だけ計算してキャッシュ）され、最適化の障壁として機能していた。
- **バージョン12以降**：プランナーが自動的に判断する。また、動作を明示的に制御することもできる。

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


同じCTEを複数回参照する場合は、`MATERIALIZED`によって総計算量を削減できる。1回しか参照しない場合は、通常`NOT MATERIALIZED`のほうがより良い最適化が可能となる。


**優位：場合による**


## 4 記述位置と機能


サブクエリは`WHERE`、`FROM`、`SELECT`の内部に記述できる。CTEはメインクエリの前に宣言しなければならず、インラインで定義することはできない。ただし、CTEは`WITH RECURSIVE`による再帰クエリをサポートしており、これはサブクエリにはない機能である。サブクエリでは再帰クエリを表現できない。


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


**優位：記述位置の柔軟性ではサブクエリ、再帰クエリではCTE**


## 比較表


| 観点 | サブクエリ | CTE |
|---|---|---|
| 可読性 | 入れ子構造で、内側から外側へ読む | 平坦な構造で、上から下へ読む |
| クエリ内での再利用性 | 同一のロジックを繰り返し記述する必要がある | 名前で何度でも参照できる |
| オプティマイザとの統合 | 完全に最適化される | 古いエンジンでは境界となる。PostgreSQL 12以降では制御可能 |
| 記述可能な位置 | `WHERE`、`FROM`、`SELECT` | メインクエリの前のみ |
| 再帰クエリ | 非対応 | `WITH RECURSIVE`により対応 |


## 使い分け

- ロジックが短く、1回しか使用せず、`WHERE`や`SELECT`の内部に自然に収まる場合は、**サブクエリ**を使用する。
- 同じロジックを再利用する場合、入れ子が2階層を超える場合、または再帰的な走査が必要な場合は、**CTE**を使用する。
