---
title: CTE (Common Table Expression)
genre: data
---

# Overview


A Common Table Expression (CTE) is a named, temporary result set defined at the start of a query using the `WITH` clause. It exists only for the duration of that query and can be referenced by name within the main query, just like a table.


CTEs are the primary alternative to deeply nested subqueries. They make complex queries readable by separating logic into discrete, named stages that are processed sequentially from top to bottom.


---


# Basic Syntax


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


Multiple CTEs can be chained with commas. Each subsequent CTE can reference any CTE defined above it.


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


# Relationship to the 8-Step Execution Model


CTEs are defined before the main query and are not part of the 8 execution steps themselves. They function as a pre-processing layer: named intermediate tables that the main query can consume.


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


# CTE vs. Subquery — Pros and Cons


Both CTEs and subqueries allow a query to be embedded within another query. They differ across four dimensions.


## 1 Readability


Subqueries nest inside the main query and must be read from the inside out. CTEs are declared before the main query and read from top to bottom, matching the natural order of the processing steps.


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


**Winner: CTE**


## 2 Reusability


A subquery is anonymous and inline — if the same logic is needed twice within the same query, it must be written twice. A CTE is named and can be referenced any number of times within the same query.


**Winner: CTE**


## 3 Performance


Subqueries are fully visible to the query optimizer and can be inlined and optimized together with the main query. CTEs introduce an optimization boundary in some engines.


In PostgreSQL specifically:

- **Before version 12**: CTEs were always materialized (computed once and cached), acting as an optimization fence.
- **Version 12 and later**: The planner decides automatically. Behavior can also be controlled explicitly.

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


When the same CTE is referenced multiple times, `MATERIALIZED` can reduce total computation. When referenced only once, `NOT MATERIALIZED` typically allows better optimization.


**Winner: case-by-case**


## 4 Placement and Capabilities


Subqueries can appear inside `WHERE`, `FROM`, or `SELECT`. CTEs must be declared before the main query and cannot be defined inline. However, CTEs uniquely support recursive queries via `WITH RECURSIVE`, which subqueries cannot express.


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


**Winner: subquery for placement flexibility; CTE for recursive queries**


## Summary Table


| Dimension | Subquery | CTE |
|---|---|---|
| Readability | Nested, inside-out | Flat, top-to-bottom |
| Reusability within query | Must repeat identical logic | Reference by name, any number of times |
| Optimizer integration | Full optimization | Boundary in older engines; controllable in PostgreSQL 12+ |
| Valid positions | `WHERE`, `FROM`, `SELECT` | Before the main query only |
| Recursive queries | Not supported | Supported via `WITH RECURSIVE` |


## When to Use Each

- Use a **subquery** when the logic is short, used only once, and lives naturally inside `WHERE` or `SELECT`.
- Use a **CTE** when the same logic is reused, nesting exceeds two levels, or recursive traversal is required.
