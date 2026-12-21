---
title: Notation of SQL
genre: data
---

## Overview
Insensitive in 
- Whitespace
  - Indentation
  - New lines
- Case

## Whitespace & Indentation

- Any amount of half-width (ASCII) spaces is treated identically — one space and ten spaces have the same effect.
- Line breaks and indentation are ignored by the engine; they exist solely for human readability.
- **Full-width (Unicode) spaces (　) are not recognized as whitespace** by most SQL engines and will cause a syntax error. They commonly appear when copying from documents or typing with a Japanese IME enabled.
- At least one half-width space is required to separate keywords from identifiers (e.g., `SELECT id` is valid; `SELECTid` is not).

## Commas

Commas are **required** to separate items in a column list, value list, or expression list. They are a syntactic element, not optional formatting.

Two conventions exist for comma placement:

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


Both styles are syntactically valid. Choose one and apply it consistently within a project.


---


## Semicolons


| Context                                      | Semicolon required?                |
| -------------------------------------------- | ---------------------------------- |
| Single query (most environments)             | Optional                           |
| Multiple queries in one execution            | Required as a statement terminator |
| Procedural SQL (PL/pgSQL, stored procedures) | Required inside blocks             |

**Best practice:** Always append a semicolon. It prevents ambiguity, works across all environments, and is required whenever more than one statement is submitted at once.

## Quotes


| Quote type            | Use case                                                           |
| --------------------- | ------------------------------------------------------------------ |
| Single quotes `'...'` | String literals and date values (SQL standard)                     |
| Double quotes `"..."` | Identifier quoting (column/table names); **not** for string values |

```sql
-- Correct
WHERE purchased_at = '2017-07-01'

-- Avoid: double quotes for string values (fails in PostgreSQL)
WHERE purchased_at = "2017-07-01"
```


---


## WHERE Clause and AND / OR
A SQL query may contain only **one** `WHERE` clause. Multiple filter conditions must be combined with `AND` or `OR` within that single clause.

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


## Summary Table


| Element             | Syntactically required?        | Notes                                  |
| ------------------- | ------------------------------ | -------------------------------------- |
| Indentation         | No                             | Use for readability                    |
| Number of spaces    | No (min 1 between tokens)      | Any count of half-width spaces is fine |
| Full-width spaces   | —                              | Never use; causes errors               |
| Commas              | Yes (between list items)       | Trailing or leading style both valid   |
| Semicolons          | Situational                    | Always recommended                     |
| Single quotes       | Yes (for string/date literals) | Prefer over double quotes              |
| Single WHERE clause | Yes                            | Use AND / OR for multiple conditions   |


# Alias
Available in table name, column name

## Basic Syntax
```sql
SELECT alias.column
FROM table_name alias;

-- The AS keyword is optional but improves readability
SELECT alias.column
FROM table_name AS alias;
```

## Why Use Aliases?

- **Shorter to type** — `o.order_date` instead of `orders.order_date`.
- **Disambiguate columns** — essential when two tables share a column name (e.g., both have `id` or `name`).
- **Readability** — makes long, multi-table queries easier to follow.

## When Table Names Start With the Same Letter
Using a single-character alias like `c` becomes ambiguous when multiple tables share the same initial. Here are three practical strategies.

### Strategy 1 — Use Meaningful Multi-Character Aliases (Recommended)
Choose short but descriptive abbreviations that are clearly distinct.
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
This is the most common convention in production code.

### Strategy 2 — Use Two-Letter Abbreviations
When names are too similar for a three-letter alias to help, use the first two letters.
```sql
SELECT cu.name, ca.name, co.code
FROM customers  cu
JOIN categories ca ON cu.id = ca.id
JOIN coupons    co ON cu.id = co.id;
```


Simple and consistent, but less self-explanatory than Strategy 1.


### Strategy 3 — Use Full Table Names (No Alias)


When the query is short or is written for documentation purposes, full names remove all ambiguity.


```sql
SELECT customers.name, categories.name, coupons.code
FROM customers
JOIN categories ON customers.id = categories.id
JOIN coupons    ON customers.id = coupons.id;
```


More verbose, but leaves zero room for misreading.


---


## Comparison of Strategies


| Strategy         | Example               | Best for                            |
| ---------------- | --------------------- | ----------------------------------- |
| Meaningful alias | `cust`, `cat`, `coup` | Most situations — clear and concise |
| Two-letter alias | `cu`, `ca`, `co`      | Many similar table names            |
| Full table name  | `customers`           | Short queries or documentation      |


---


## Column Aliases


Aliases also apply to columns, especially useful when two tables have identically named columns.


```sql
SELECT
    cust.name AS customer_name,
    cat.name  AS category_name
FROM customers  cust
JOIN categories cat ON cust.id = cat.id;
```


Without `AS customer_name` and `AS category_name`, both columns would simply appear as `name` in the result, making them indistinguishable.


---


## Golden Rule

> An alias should make a query **easier to read**, not harder. If someone unfamiliar with the schema needs to look up what `c` means, the alias is doing more harm than good.
