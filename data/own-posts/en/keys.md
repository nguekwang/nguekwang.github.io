---
title: Database Keys
genre: data
---

A **key** is a column or set of columns that uniquely identifies each row in a table. Keys are the foundation of relational integrity — they ensure that every record is addressable, and they define how tables relate to one another.


---


## Simple Key


A simple key (also called a single-column key) is a primary key composed of exactly one column. That single column alone is sufficient to uniquely identify every row in the table.


**Characteristics:**

- Only one column carries the uniqueness constraint
- Straightforward to reference in foreign keys and JOIN conditions
- Normalization analysis is simpler: partial dependencies (the concern of 2NF) cannot exist, because there is no subset of a single column
- Commonly implemented as an auto-incrementing integer (`id`) or a UUID

**Example:**


```sql
CREATE TABLE users (
  id    INT          PRIMARY KEY,  -- simple key
  name  VARCHAR(100) NOT NULL,
  email VARCHAR(255) UNIQUE
);
```


Here, `id` alone uniquely identifies each user. No other column or combination is needed.


**When to use:**

- When the entity has a natural or surrogate single-column identifier
- When you want to keep foreign key references lean (one column to reference)
- In most standard OLTP tables — users, products, orders, etc.

---


## Composite Key


A composite key (also called a compound key or multi-column key) is a primary key composed of two or more columns. No single column in the set is unique on its own; uniqueness is guaranteed only by the combination.


**Characteristics:**

- Two or more columns together form the uniqueness constraint
- Partial dependencies become possible — a non-key column may depend on only a subset of the composite key, which violates 2NF
- Foreign keys referencing this table must include all columns of the composite key
- Naturally expresses many-to-many relationships when used in junction tables

**Example:**


```sql
CREATE TABLE order_items (
  order_id    INT NOT NULL,
  product_id  INT NOT NULL,
  quantity    INT NOT NULL,
  unit_price  DECIMAL(10, 2) NOT NULL,
  PRIMARY KEY (order_id, product_id)  -- composite key
);
```


Neither `order_id` nor `product_id` is unique alone — one order contains many products, and one product appears in many orders. Only the combination `(order_id, product_id)` uniquely identifies each line item.


**When to use:**

- In junction tables (associative tables) that resolve many-to-many relationships
- When the natural identity of a row is inherently multi-dimensional
- When you want the key itself to enforce a business constraint (e.g., a student can enroll in each course only once)

---


## Comparison


|                         | Simple Key                      | Composite Key                               |
| ----------------------- | ------------------------------- | ------------------------------------------- |
| Number of columns       | 1                               | 2 or more                                   |
| Partial dependency risk | None (2NF always satisfied)     | Possible — must be checked                  |
| Foreign key complexity  | Single column reference         | Multi-column reference                      |
| Typical use case        | Entity tables (users, products) | Junction tables, multi-dimensional identity |
| Common implementation   | Auto-increment integer, UUID    | Natural column combinations                 |


---
