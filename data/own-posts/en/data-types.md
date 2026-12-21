---
title: SQL Data Types — Complete Reference
genre: data
---

A comprehensive reference of SQL data types, organized by category. Covers both SQL standard types and major vendor-specific extensions.

---

##  Numeric Types

### Integer Types

| Type              | Size    | Range (Signed)          | Notes                               |
| ----------------- | ------- | ----------------------- | ----------------------------------- |
| `TINYINT`         | 1 byte  | -128 to 127 / 0 to 255  | MySQL-specific; not in SQL standard |
| `SMALLINT`        | 2 bytes | -32,768 to 32,767       | SQL-92 standard                     |
| `MEDIUMINT`       | 3 bytes | -8,388,608 to 8,388,607 | MySQL-specific                      |
| `INT` / `INTEGER` | 4 bytes | ~±2.1 billion           | SQL-86 standard                     |
| `BIGINT`          | 8 bytes | ~±9.2 quintillion       | For large-scale data                |

### Exact Numeric Types

| Type           | Description              | Notes                                  |
| -------------- | ------------------------ | -------------------------------------- |
| `DECIMAL(p,s)` | Fixed-point, exact       | SQL-92; essential for financial data   |
| `NUMERIC(p,s)` | Same as DECIMAL          | SQL-92; identical behavior in most DBs |
| `NUMBER(p,s)`  | Oracle's general numeric | Covers INT, FLOAT, and DECIMAL; Oracle-specific |
| `MONEY`        | Currency values          | SQL Server-specific                    |
| `SMALLMONEY`   | Smaller currency range   | SQL Server-specific                    |

### Floating-Point Types

| Type                          | Size         | Notes                                 |
| ----------------------------- | ------------ | ------------------------------------- |
| `FLOAT(n)`                    | 4 or 8 bytes | Approximate; may have rounding errors |
| `REAL`                        | 4 bytes      | Equivalent to FLOAT in most databases |
| `DOUBLE` / `DOUBLE PRECISION` | 8 bytes      | Higher precision float; approximate   |

> **Avoid floating-point types for monetary values.** Use `DECIMAL` instead.

---

##  Character & String Types

| Type          | Description             | Notes                                    |
| ------------- | ----------------------- | ---------------------------------------- |
| `CHAR(n)`     | Fixed-length string     | Padded with spaces; SQL-86               |
| `VARCHAR(n)`  | Variable-length string  | Most commonly used; SQL-92               |
| `VARCHAR2(n)` | Variable-length string  | Oracle-specific improvement over VARCHAR |
| `NCHAR(n)`    | Fixed-length Unicode    | SQL-99; for multilingual data            |
| `NVARCHAR(n)` | Variable-length Unicode | SQL-99; international applications       |
| `TEXT`        | Large text (no fixed limit) | MySQL / PostgreSQL                   |
| `TINYTEXT`    | Up to 255 bytes         | MySQL-specific                           |
| `MEDIUMTEXT`  | Up to 16 MB             | MySQL-specific                           |
| `LONGTEXT`    | Up to 4 GB              | MySQL-specific                           |
| `CLOB`        | Character Large Object  | Oracle / DB2; SQL-99 standard            |
| `STRING`      | Alias for string type   | BigQuery, Hive                           |

---

##  Date & Time Types

| Type                       | Stores                         | Notes                                  |
| -------------------------- | ------------------------------ | -------------------------------------- |
| `DATE`                     | Year, month, day               | SQL-92 standard                        |
| `TIME`                     | Hour, minute, second           | SQL-92 standard                        |
| `TIME WITH TIME ZONE`      | Time + timezone offset         | SQL-92                                 |
| `DATETIME`                 | Date + time (no timezone)      | MySQL; avoid for global apps           |
| `TIMESTAMP`                | Date + time (Unix-based)       | SQL-92; timezone-aware behavior varies |
| `TIMESTAMP WITH TIME ZONE` | Date + time + timezone         | SQL-99; recommended for global use     |
| `INTERVAL`                 | Duration / time span           | SQL-92; e.g., '3 months', '2 days'     |
| `YEAR`                     | Year only                      | MySQL-specific                         |
| `SMALLDATETIME`            | Date + time (minute precision) | SQL Server-specific                    |
| `DATETIME2`                | High-precision date + time     | SQL Server 2008+                       |
| `DATETIMEOFFSET`           | Date + time + timezone offset  | SQL Server-specific                    |

---

##  Binary Types

| Type           | Description            | Notes                                  |
| -------------- | ---------------------- | -------------------------------------- |
| `BINARY(n)`    | Fixed-length binary    | Binary equivalent of CHAR              |
| `VARBINARY(n)` | Variable-length binary | Binary equivalent of VARCHAR           |
| `BLOB`         | Binary Large Object    | Images, files, audio; SQL-99           |
| `TINYBLOB`     | Up to 255 bytes        | MySQL-specific                         |
| `MEDIUMBLOB`   | Up to 16 MB            | MySQL-specific                         |
| `LONGBLOB`     | Up to 4 GB             | MySQL-specific                         |
| `BYTEA`        | Byte array             | PostgreSQL-specific                    |
| `RAW(n)`       | Raw binary data        | Oracle-specific                        |
| `IMAGE`        | Binary data (legacy)   | SQL Server; replaced by VARBINARY(MAX) |

---

## Boolean Types

| Type               | Values              | Notes                                       |
| ------------------ | ------------------- | ------------------------------------------- |
| `BOOLEAN` / `BOOL` | TRUE / FALSE / NULL | SQL-99 standard; MySQL stores as TINYINT(1) |
| `BIT`              | 0 / 1               | SQL Server, MySQL; vendor-specific          |
| `BIT(n)`           | n-bit string        | SQL-92 standard                             |

---

##  Semi-Structured & Complex Types

_These types became prominent in the 2010s with the rise of NoSQL and big data._

| Type             | Description                                         | Supported By                                  |
| ---------------- | --------------------------------------------------- | --------------------------------------------- |
| `JSON`           | Native JSON storage                                 | MySQL 5.7+, PostgreSQL 9.2+, SQL Server 2016+ |
| `JSONB`          | Binary JSON (faster indexing)                       | PostgreSQL-specific                           |
| `XML`            | XML document storage                                | SQL:2003 standard                             |
| `ARRAY`          | Ordered list of values                              | PostgreSQL, BigQuery                          |
| `STRUCT` / `ROW` | Named, typed fields (like a record); ROW is SQL standard | BigQuery, PostgreSQL                     |
| `MAP`            | Key-value pairs                                     | BigQuery, Hive, Spark SQL                     |
| `VARIANT`        | Schema-flexible semi-structured data                | Snowflake-specific                            |
| `OBJECT`         | JSON object (schema-on-read)                        | Snowflake-specific                            |

---

##  Special & Modern Types

### Identity & Auto-increment

| Type                        | Description                | Notes                                            |
| --------------------------- | -------------------------- | ------------------------------------------------ |
| `UUID` / `UNIQUEIDENTIFIER` | 128-bit globally unique ID | PostgreSQL (UUID), SQL Server (UNIQUEIDENTIFIER) |
| `SERIAL`                    | Auto-incrementing integer  | PostgreSQL; shorthand for SEQUENCE               |
| `AUTOINCREMENT`             | Auto-incrementing integer  | SQLite                                           |
| `IDENTITY`                  | Auto-increment (standard)  | SQL:2003 via GENERATED ALWAYS AS IDENTITY        |

### Enumeration

| Type   | Description                            | Notes             |
| ------ | -------------------------------------- | ----------------- |
| `ENUM` | Predefined set of string values        | MySQL, PostgreSQL |
| `SET`  | Multiple values from a predefined list | MySQL-specific    |

### Network & Address

| Type      | Description          | Notes               |
| --------- | -------------------- | ------------------- |
| `INET`    | IPv4 or IPv6 address | PostgreSQL-specific |
| `CIDR`    | IP network address   | PostgreSQL-specific |
| `MACADDR` | MAC address          | PostgreSQL-specific |

### Spatial / Geographic

| Type         | Description                          | Notes                         |
| ------------ | ------------------------------------ | ----------------------------- |
| `GEOMETRY`   | Generic spatial data                 | PostGIS, MySQL, SQL Server    |
| `GEOGRAPHY`  | Geodetic spatial data (earth-curved) | PostGIS, SQL Server, BigQuery |
| `POINT`      | Single coordinate                    | Part of spatial type family   |
| `LINESTRING` | Sequence of points                   | Part of spatial type family   |
| `POLYGON`    | Closed shape                         | Part of spatial type family   |

### AI / Machine Learning

| Type     | Description                  | Notes                                            |
| -------- | ---------------------------- | ------------------------------------------------ |
| `VECTOR` | High-dimensional float array | pgvector (PostgreSQL), MySQL 9+, SQL Server 2025 |

_Used to store embedding vectors for similarity search in AI/ML pipelines._

### SQL Server-Specific Procedural

| Type          | Description                                    |
| ------------- | ---------------------------------------------- |
| `HIERARCHYID` | Represents a position in a tree hierarchy      |
| `TABLE`       | Table-valued variable for use in procedures    |
| `CURSOR`      | Reference to a database cursor                 |
| `SQL_VARIANT` | Stores values of various SQL Server data types |

---

##  Type Compatibility Matrix

| Category | MySQL    | PostgreSQL | SQL Server  | Oracle  | BigQuery | Snowflake |
| -------- | -------- | ---------- | ----------- | ------- | -------- | --------- |
| Integer  | OK        | OK          | OK           | OK       | OK        | OK         |
| DECIMAL  | OK        | OK          | OK           | OK       | OK        | OK         |
| VARCHAR  | OK        | OK          | OK           | OK       | OK        | OK         |
| BOOLEAN  | OK        | OK          | NG (use BIT) | NG       | OK        | OK         |
| JSON     | OK 5.7+   | OK          | OK 2016+     | OK 12c+ | OK        | OK         |
| ARRAY    | NG        | OK          | NG           | NG       | OK        | OK         |
| UUID     | NG native | OK          | OK           | NG       | NG        | OK         |
| VECTOR   | OK 9+     | OK pgvector | OK 2025      | OK 23ai | NG        | OK         |

---

##  Key Principles for Type Selection

1. **Precision over convenience** — Use `DECIMAL` for money, never `FLOAT`
2. **Unicode by default** — Prefer `NVARCHAR` / `VARCHAR` with UTF-8 collation for text
3. **Timezone awareness** — Use `TIMESTAMP WITH TIME ZONE` for global applications
4. **Smallest sufficient type** — Don't use `BIGINT` when `INT` is enough
5. **JSON vs. columns** — Prefer structured columns for queryable fields; use `JSON` only for truly flexible schemas
6. **VECTOR for AI workloads** — Use `VECTOR` types when storing ML embeddings for RAG or similarity search

---

##  Portability Notes

- Vendor-specific types are widely used in practice but are not uniformly portable across SQL implementations.
- Some types originated as vendor extensions and were later standardized in part (e.g., `JSON`, `UUID`), while others remain vendor-specific.
- When writing portable SQL, prefer standard types (SQL-92/99/2003) and avoid vendor-specific aliases.

# SQL Data Types — Historical Evolution


This page traces the history of SQL data types from the early days of relational databases to the modern era of cloud and AI.


---


## 1970s — The Birth of Relational Databases


Edgar F. Codd proposed the relational model at IBM in 1970. Early prototypes (System R, INGRES) introduced primitive support for numeric and character types — the conceptual ancestors of today's SQL types.

- Basic integer and floating-point types emerge
- Fixed-length character strings (forerunner of `CHAR`) introduced
- No formal standard yet — every vendor did things differently

---


## 1986 — SQL-86 (First ANSI Standard)


The American National Standards Institute (ANSI) published the first SQL standard.


**Core types standardized:**

- `CHAR(n)` — fixed-length character string
- `INTEGER` / `INT` — whole numbers
- `SMALLINT` — smaller integer
- `FLOAT` / `REAL` — floating-point numbers
- `DECIMAL(p,s)` / `NUMERIC(p,s)` — exact numeric
> This gave vendors a common baseline, though many extended it with proprietary types.

---


## 1989 — SQL-89 (Minor Revision)


A small update that clarified integrity constraints and fixed ambiguities. No major new data types, but it reinforced the standard.


---


## 1992 — SQL-92 (SQL2) Major Milestone


The most impactful revision. Modern SQL type systems are largely rooted here.


**New types added:**

- `VARCHAR(n)` — variable-length character string
- `DATE` — calendar date (year, month, day)
- `TIME` — time of day
- `TIMESTAMP` — date + time combined
- `INTERVAL` — duration between two points in time
- `BIT(n)` / `BIT VARYING(n)` — bit strings
- `NCHAR(n)` / `NVARCHAR(n)` — national character sets (Unicode support begins)
- `DOUBLE PRECISION` — higher-precision float
> SQL-92 became the de facto foundation. Most modern databases still align with it.

---


## 1999 — SQL-99 (SQL3)


SQL evolved from a purely relational language toward supporting object-oriented and complex data.


**New types added:**

- `BOOLEAN` — true/false values (finally standardized!)
- `BLOB` — Binary Large Object (images, files, etc.)
- `CLOB` — Character Large Object (large text)
- `ARRAY` — ordered collection of values
- `ROW` — composite/struct-like type
- `REF` — reference type (object-relational)
> PostgreSQL and Oracle began leading innovation beyond the standard.

---


## 2003 — SQL:2003


Focused on integrating SQL with XML and adding auto-generation features.


**Highlights:**

- `XML` type — native XML storage
- `GENERATED ALWAYS AS IDENTITY` — standardized auto-increment
- Multiset types introduced
- Window functions formalized (impacting how data is processed)

---


## 2006 — SQL:2006


Deepened XML integration with XQuery support. Mostly a niche update for XML-heavy use cases.


---


## 2008 — SQL:2008

- `TRUNCATE TABLE` standardized
- `FETCH FIRST n ROWS` / `OFFSET` clauses added
- Minor type refinements

---


## 2011 — SQL:2011


Introduced **temporal data** support — storing and querying historical states of data.


**New concepts:**

- `PERIOD FOR` syntax
- `AS OF SYSTEM TIME` queries
- Bi-temporal tables (application time + system time)

---


## 2010s — The NoSQL & Big Data Era


As internet-scale data exploded, relational databases faced new challenges. New platforms emerged with new type systems.


**Key shifts:**

- **JSON** support added natively (PostgreSQL 9.2 in 2012, MySQL 5.7 in 2015)
- **JSONB** (binary JSON) introduced in PostgreSQL 9.4 (2014) for faster indexing
- **ARRAY** types became practical in PostgreSQL
- Cloud warehouses (BigQuery, Redshift, Snowflake) introduced `STRUCT`, `ARRAY`, `MAP`, `VARIANT`
- `UUID` became common as a primary key type
- Spatial types (`GEOMETRY`, `GEOGRAPHY`) standardized via PostGIS

---


## 2016 — SQL:2016


Finally standardized **JSON** as part of the SQL spec.

- `JSON_VALUE()`, `JSON_QUERY()`, `JSON_TABLE()` functions
- Semi-structured data becomes a first-class citizen in the standard

---


## 2020s — Cloud, AI & Vector Era


The rise of AI and machine learning has driven a new wave of data type innovation.


**Key developments:**

- **`VECTOR`** type (pgvector extension for PostgreSQL, 2021) — stores high-dimensional embeddings for AI/ML similarity search
- Snowflake's **`VARIANT`** / **`OBJECT`** — schema-flexible semi-structured storage
- BigQuery's `JSON` native type (2022)
- Vector search capabilities added to MySQL, SQL Server, and cloud databases
- **`TIMESTAMP WITH TIME ZONE`** becomes critical for global SaaS applications

---


## Summary Timeline


| Year      | Standard / Event        | Key Types Introduced                     |
| --------- | ----------------------- | ---------------------------------------- |
| 1970s     | Codd's relational model | Conceptual integers, chars               |
| 1986      | SQL-86 (ANSI)           | CHAR, INTEGER, FLOAT, DECIMAL            |
| 1992      | SQL-92                | VARCHAR, DATE, TIME, TIMESTAMP, INTERVAL |
| 1999      | SQL-99                  | BOOLEAN, BLOB, CLOB, ARRAY, ROW          |
| 2003      | SQL:2003                | XML, IDENTITY                            |
| 2011      | SQL:2011                | Temporal / bi-temporal types             |
| 2012–2015 | Vendor innovation       | JSON, JSONB, UUID                        |
| 2016      | SQL:2016                | JSON standardized                        |
| 2021+     | AI/ML era               | VECTOR, VARIANT, OBJECT                  |
