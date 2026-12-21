---
title: SQL - DML
genre: data
---

## Notation

### DISTINCT vs ALL

| Keyword | Behavior |
|---|---|
| `DISTINCT` | Removes duplicate rows from the result |
| `ALL` (default) | Keeps all rows, including duplicates |

### Logical operators
- `... AND ...`
- `... OR ...`
- `NOT ...`

### Comparison operators

| Operator | Meaning |
|---|---|
| `A < B` | Less than |
| `A > B` | Greater than |
| `A <= B` | Less than or equal |
| `A >= B` | Greater than or equal |
| `A = B` | Equal |
| `A <> B` / `A != B` | Not equal |

### NULL predicates
- `IS NULL`
- `IS NOT NULL`

### Range / pattern predicates
- `BETWEEN _ AND _`
- `LIKE` / `NOT LIKE`

### ORDER BY
```sql
ORDER BY {column} {DESC|ASC}
```

### Aggregate functions + GROUP BY
```sql
SELECT {columns}, COUNT(*)
FROM {table}
GROUP BY {columns}
```

## CRUD

### Create

| Command | Description |
|---|---|
| `INSERT INTO {table_name} ({columns}) VALUES ({values})` | Insert one or more rows with literal values |
| `INSERT INTO {table_name} ({columns}) SELECT {columns} FROM {source_table}` | Insert rows derived from a query result |
| `INSERT INTO {table_name} DEFAULT VALUES` | Insert a single row using all column defaults |

### Read

| Phase | Written Order |
|---|---|
| 1 | `SELECT` |
| 2 | `FROM` |
| 3 | `JOIN` |
| 4 | `WHERE` |
| 5 | `GROUP BY` |
| 6 | `HAVING` |
| 7 | `ORDER BY` |
| 8 | `LIMIT` |

| Phase | Execution Order | Description |
|---|---|---|
| 1 | `FROM` | Specify the table |
| 2 | `JOIN` | Specify the tables to join |
| 3 | `ON`, `USING` | Specify the condition to join |
| 4 | `WHERE` | Filter rows |
| 5 | `GROUP BY` / Aggregate functions | Define the aggregation unit / change the record granularity |
| 6 | `HAVING` | Filter rows after change the record granularity |
| 7 | `SELECT` | Select columns |
| 8 | `ORDER BY` | Sort |
| 9 | `LIMIT` | Specify the number of rows |


#### JOINs

**How JOINs Work Under the Hood**

All JOIN types can be understood as a two-step process built on top of a CROSS JOIN.

Step 1 — Start with a CROSS JOIN.

**CROSS JOIN** returns the **Cartesian product** of both tables — every row from the left table is paired with every row from the right table. No ON condition is required or applicable.

```sql
SELECT *
FROM {table_a}
CROSS JOIN {table_b};
```

The engine begins by pairing every row in Table A with every row in Table B, producing a full Cartesian product. No condition is evaluated yet; columns from both tables are placed side by side (they are never merged — even shared column names remain as separate columns).

Step 2 — Filter rows using the `ON` clause.

Rows that satisfy the ON condition are considered matches. How non-matching rows are handled depends on the JOIN type:

| Behavior | JOIN type |
|---|---|
| Discard all non-matching rows (treat NULLs in the ON condition as non-matches) | `INNER JOIN` |
| Keep non-matching rows from the `FROM` table; fill the other side with NULL | `LEFT OUTER JOIN` |
| Keep non-matching rows from the `JOIN` table; fill the other side with NULL | `RIGHT OUTER JOIN` |
| Keep non-matching rows from **both** tables; fill the opposite side with NULL | `FULL OUTER JOIN` |
| Skip Step 2 entirely — return the raw Cartesian product | `CROSS JOIN` |

**Important: columns are never fused techniclaly**
The ON clause specifies which values to compare, but it does not merge the two columns into one. Both `A.id` and `B.id` remain in the result set. If you want only one of them, exclude the other explicitly in the `SELECT` clause.

- If columns' name are the same, `USING({column_name})` is available.
- When `LEFT JOIN`, `RIGHT JOIN`, `FULL JOIN` are done, empty colmn gets `NULL`.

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

**Miscellaneous takeaways**
- Without `ON` clause, you get a cartesian product.
- Join on **indexed columns** whenever possible — it dramatically improves performance.

| JOIN Type | Returns | ON Condition Required? |
|---|---|---|
| INNER JOIN | Rows with matches in **both** tables | Yes |
| LEFT JOIN | All left rows + matched right rows (NULLs for unmatched) | Yes |
| RIGHT JOIN | All right rows + matched left rows (NULLs for unmatched) | Yes |
| FULL OUTER JOIN | All rows from both tables (NULLs for unmatched on either side) | Yes |
| CROSS JOIN | Cartesian product — every row x every row | No |
| SELF JOIN | Table joined to itself (requires aliases). Implemented via any JOIN type — commonly `LEFT JOIN` (includes unmatched rows) or `INNER JOIN` (matched rows only). | Yes |

A `JOIN` combines rows from two or more tables based on a related column between them. It is the primary way to query data spread across multiple tables in a relational database.

| | | Description |
|---|---|---|
| 1 | `INNER JOIN` | Returns only rows that have matching values in **both** tables. |
| 2 | `LEFT OUTER JOIN` | Returns **all rows from the left table**, plus matched rows from the right. Unmatched right-side rows appear as NULL. |
| 3 | `RIGHT OUTER JOIN` | Returns **all rows from the right table**, plus matched rows from the left. Unmatched left-side rows appear as NULL. |
| 4 | `FULL OUTER JOIN` | Returns **all rows from both tables**. Unmatched rows on either side appear as NULL. |
| * | `SELF JOIN` | Joins a table **to itself**. Use aliases to distinguish the two "copies". Useful for hierarchical or relational data within a single table (e.g., employees and their managers). SELF JOIN is not a separate keyword — it is implemented using any JOIN type (commonly `LEFT JOIN` or `INNER JOIN`) with the same table aliased twice. |

## Joining More Than Two Tables
Chain JOIN clauses one after another. Each JOIN links a new table to the existing result set.

## UNION
In the set theory, every element is unique in every set. Therefore, `UNION` indicates `UNION DISTINCT` by default.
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


## Window function

Window function = computes a value across a set of rows related to the current row, but returns one value **per row** (does not collapse rows).

Usable in: `SELECT`, `ORDER BY` only. Not allowed in `WHERE`, `HAVING`, `GROUP BY` — wrap in a subquery or CTE to filter on window results.

### OVER() clause

```sql
function() OVER (
    PARTITION BY col_any              -- optional
    ORDER BY col_any [ASC|DESC]       -- optional for some, required for others
    ROWS|RANGE BETWEEN ... AND ...    -- optional frame clause
)
```

All three sub-clauses are optional. `OVER()` with nothing inside is valid — it means "apply over the entire result set as one window."

#### PARTITION BY

| | |
|---|---|
| Present | Divides rows into independent groups; the function resets for each group |
| Absent | Entire result set is treated as one group |

Accepts: column references, expressions (same as `GROUP BY`)

```sql
-- with PARTITION BY: rank resets per department
RANK() OVER (PARTITION BY dept_varchar ORDER BY salary_int DESC)

-- without PARTITION BY: rank across all rows
RANK() OVER (ORDER BY salary_int DESC)
```

#### ORDER BY

| Function | ORDER BY required? |
|---|:---:|
| `RANK`, `DENSE_RANK`, `ROW_NUMBER` | OK |
| `LAG`, `LEAD` | OK |
| `FIRST_VALUE`, `LAST_VALUE` | optional (meaningless without it) |
| `SUM`, `COUNT`, `AVG` as window functions | optional |

#### Frame clause (ROWS / RANGE)

Defines which rows relative to the current row are included in the window. Only meaningful when `ORDER BY` is present.

```sql
ROWS|RANGE BETWEEN <start> AND <end>
```

| Boundary keyword | Meaning |
|---|---|
| `UNBOUNDED PRECEDING` | First row of the partition |
| `n PRECEDING` | `n` rows before the current row |
| `CURRENT ROW` | The current row |
| `n FOLLOWING` | `n` rows after the current row |
| `UNBOUNDED FOLLOWING` | Last row of the partition |

```sql
-- running total (default frame when ORDER BY is present)
SUM(amount_int) OVER (ORDER BY date_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)

-- 3-row moving average
AVG(price_int) OVER (ORDER BY date_date ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING)
```

`ROWS` counts physical rows; `RANGE` includes all rows with the same ORDER BY value as the current row (handles ties).

### Comparison with other function types

| | Scalar | Aggregate | Window |
|---|---|---|---|
| Looks at | 1 row | N rows -> 1 group | N rows (a window) |
| Collapses rows? | No | Yes | No |
| Returns | 1 value per input row | 1 value per group | 1 value per input row |
| Requires | — | `GROUP BY` or `SELECT` alone | `OVER (...)` |
| `WHERE` | OK | NG | NG |
| `HAVING` | OK | OK | NG |
| `SELECT` | OK | OK | OK |
| `ORDER BY` | OK | OK | OK |

### Common window functions

| Function | Signature | Synopsis | Example |
|---|---|---|---|
| `ROW_NUMBER` | `ROW_NUMBER()` | Sequential integer per row, no ties | `ROW_NUMBER() OVER (ORDER BY score_int DESC)` |
| `RANK` | `RANK()` | Rank with gaps on ties (1, 1, 3…) | `RANK() OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `DENSE_RANK` | `DENSE_RANK()` | Rank without gaps on ties (1, 1, 2…) | `DENSE_RANK() OVER (ORDER BY score_int DESC)` |
| `FIRST_VALUE` | `FIRST_VALUE(col_any)` | Value of `col` from the first row in the window | `FIRST_VALUE(score_int) OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `LAST_VALUE` | `LAST_VALUE(col_any)` | Value of `col` from the last row in the window | `LAST_VALUE(score_int) OVER (PARTITION BY dept_varchar ORDER BY score_int DESC)` |
| `LAG` | `LAG(col_any, n_int)` | Value of `col` from `n` rows before the current row | `LAG(price_int, 1) OVER (ORDER BY date_date)` |
| `LEAD` | `LEAD(col_any, n_int)` | Value of `col` from `n` rows after the current row | `LEAD(price_int, 1) OVER (ORDER BY date_date)` |


# Update
| Command | Description |
|---|---|
| `MERGE INTO {target_table} USING {source_table} ON {condition} WHEN MATCHED THEN {update_action} WHEN NOT MATCHED THEN {insert_action}` | Insert when no match exists; update when a match is found |

# Delete
| Command | Description |
|---|---|
| `DELETE FROM {table_name} WHERE {condition}` | Remove all rows one by one (transactional, slow) |


## Scalar expression

Scalar function is a subset of scalar expression. Anything that evaluates to a single value per row is a scalar expression — and all of them are usable in the same clause positions.
### Column reference

### Literal
- `'hello'`
- `42`

### Arithmetic expression
- `price * 1.1`

### Scalar function
- `UPPER(col)`
- `CONCAT(a, b)`
- `REPLACE(s, x, y)`

### Conditional expression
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

Example — flag non-NULL values as 1:
```sql
CASE WHEN {column} IS NOT NULL THEN 1 ELSE NULL END AS {alias}
```

### COALESCE
`COALESCE(value1, value2, ...)` — returns the first non-NULL argument. Common use: substituting a default value for NULL.

```sql
COALESCE(discount, 0)
-- returns `discount` if not NULL, otherwise 0
```

### Scalar function 
Scalar function = takes one (or more) value(s) in, returns one value out — one row at a time.

Usable wherever a column name (expression) is valid: `SELECT`, `WHERE`, `ON`, `GROUP BY`, `HAVING`, `ORDER BY`, `VALUES`, `SET`.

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

## Logic
- `IN({predicate})`
- `
