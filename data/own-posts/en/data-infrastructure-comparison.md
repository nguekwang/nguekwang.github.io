---
title: Data Infrastructure Components Comparison
genre: data
---

A comprehensive guide to understanding the different components of modern data infrastructure.

## Quick Comparison Table

| Aspect | Data Source | Data Lake | Data Warehouse | Data Mart |
|--------|-------------|-----------|----------------|-----------|
| **Purpose** | Operational systems | Raw data storage | Enterprise analytics & BI | Department-specific analytics |
| **Data structure** | Application-specific | Raw, any format | Structured, curated | Structured, highly focused |
| **Schema** | Predefined | Schema-on-read | Schema-on-write | Schema-on-write |
| **Processing** | None (original) | Minimal/raw | Heavily processed (ETL) | Heavily processed (ETL) |
| **Scope** | Single application | All enterprise data | Enterprise-wide | Single business unit/subject |
| **Users** | Applications | Data scientists, engineers | Business analysts, executives | Department analysts |
| **Cost** | N/A | Low (cheap storage) | Higher (compute + storage) | Lower than warehouse |
| **Query speed** | Varies | Slower | Fast | Very fast |
| **Data volume** | Varies | Largest | Large | Smaller, subset |
| **Examples** | CRM, ERP, APIs | S3, HDFS, Azure Data Lake | Snowflake, Redshift | Sales mart, Marketing mart |

## Detailed Explanations

### Data Source
- **Origin point** where data is generated or collected
- Examples: databases, APIs, log files, IoT sensors, web applications, CRM systems
- Typically stores data in a specific format for its operational purpose
- Often has limitations on query capabilities, storage capacity, or access patterns
- May be transactional (OLTP) systems not optimized for analytics

### Data Lake
- **Centralized repository** that aggregates data from multiple data sources
- Stores raw, unprocessed data in its native format (structured, semi-structured, unstructured)
- Designed for scalable storage and analysis
- Data is typically ingested from various data sources
- Enables exploratory analysis, machine learning, and big data processing
- Schema-on-read approach (structure applied when data is accessed, not when stored)

**Common Technologies**: AWS S3, Azure Data Lake Storage, Google Cloud Storage, Hadoop HDFS

### Data Warehouse
- **Centralized repository** optimized for analytical queries and reporting
- Contains structured, processed, and organized data
- Schema-on-write: Data is cleaned, transformed, and structured *before* storage (ETL process)
- Optimized for fast read operations and complex analytical queries
- Stores time-variant data for trend analysis and reporting
- Organized around business subjects (sales, customers, products)
- High data quality: Curated, validated, and often aggregated data

**Common Technologies**:
- Traditional: Oracle, Microsoft SQL Server, Teradata
- Cloud-based: Snowflake, Amazon Redshift, Google BigQuery, Azure Synapse

### Data Mart
- **Subset of data warehouse** focused on specific business area
- Department or subject-specific (sales, finance, marketing, HR)
- Faster queries due to smaller, focused dataset
- Easier for department users to navigate and understand
- Can be **dependent** (derived from warehouse) or **independent** (built from sources)
- Reduces load on central warehouse by distributing queries
- Tailored to specific analytical needs of a business unit

## Data Flow Architecture

```
Data Sources → Data Lake → Data Warehouse → Data Marts → BI Tools/Reports
   (origin)    (raw dump)   (enterprise DW)  (dept subsets)  (dashboards)
```

### Typical Pipeline
1. **Data Sources**: Operational systems generate data
2. **Data Lake**: Raw data ingested and stored
3. **Data Warehouse**: Data cleaned, transformed, and structured (ETL)
4. **Data Marts**: Subsets created for specific departments
5. **BI Tools**: Dashboards and reports for end users

## When to Use What

### Use Data Lake When:
- You need to store raw, unprocessed data
- Working with unstructured data (logs, images, videos)
- Performing exploratory data analysis
- Building machine learning models
- Need flexible, cost-effective storage
- Don't know all future use cases yet

### Use Data Warehouse When:
- You need fast, reliable business intelligence
- Working with structured, historical data
- Creating standard reports and dashboards
- Tracking KPIs across the organization
- Need consistent, high-quality data
- Supporting executive decision-making

### Use Data Mart When:
- A department needs focused analytics
- Reducing query load on central warehouse
- Providing faster access to frequently-used data
- Tailoring data structure to specific use cases
- Limiting data access to relevant subsets

## Real-World Example

**E-commerce Company Architecture**:

**Data Sources**:
- PostgreSQL (orders, customers)
- Salesforce (CRM data)
- Google Analytics (web traffic)
- Mobile app logs
- Email marketing platform

**Data Lake**:
- AWS S3 storing raw copies of all the above

**Data Warehouse**:
- Snowflake with cleaned, integrated data across all sources

**Data Marts**:
- **Sales Mart**: Revenue, orders, customer segments
- **Marketing Mart**: Campaigns, conversions, attribution
- **Product Mart**: Inventory, product performance
- **Finance Mart**: Expenses, revenue, forecasts

**BI Tools**:
- Tableau dashboards for executives
- Looker for analysts
- Custom reports for departments


# Databricks

> Databricks focused overview — architecture, service hierarchy, SQL support, and when to choose it.

## What is Databricks?


**In a nutshell: A Data Lakehouse platform strong in engineering and AI**


Built on Apache Spark, Databricks excels at large-scale data processing, machine learning, and AI model development.

- Multi-language notebook environment (Python / R / SQL / Scala)
- Handles unstructured data (images, text, etc.)
- Strong MLOps support via MLflow
- Geared toward engineers and data scientists
- Uses Delta Lake as its proprietary data format

## Architecture


A **Lakehouse** design that merges Data Lake and Data Warehouse.


| Layer               | Role                                                      |
| ------------------- | --------------------------------------------------------- |
| Apache Spark Engine | Core distributed processing engine, accelerated by Photon |
| Data Lake Storage   | Raw data on S3 / ADLS / GCS                               |


**Key features**

- **Delta Lake** — adds ACID transactions to Parquet format
- **Apache Spark** — in-memory distributed processing engine
- **Unity Catalog** — centralized data governance and access control
- **MLflow** — experiment tracking and model version management
- **Photon Engine** — high-speed query engine re-implementing Spark in C++

## Service Hierarchy


| | | | | | | | |
| - | ----------------------- | --------------------------------------------------------------------------- | ------------------- | - | ------------------------- | ------------------------------------------------------------------------- | -------------------------- |
| # | Unit                    | Description                                                                 | Example             | ① | Account                   | Contract unit with Databricks. Top-level for billing and user management. | —                          |
| ② | Workspace               | The working environment. Often divided by team or department.               | —                   | ③ | Catalog (Unity Catalog)   | Top-level logical boundary for data. Central to governance.               | prod_catalog / dev_catalog |
| ④ | Schema (Database)       | Grouping within a Catalog.                                                  | raw / silver / gold | ⑤ | Table / View / Volume     | Delta Lake tables, virtual tables, and unstructured file management.      | —                          |
| ⑥ | Cluster / SQL Warehouse | Spark execution environment / SQL-dedicated compute. Used based on purpose. | —                   | ⑦ | Notebook / Job / Workflow | Working environment and scheduled execution mechanism.                    | —                          |
| ⑧ | Group                   | Permission management unit grouping users.                                  | —                   | ⑨ | User                      | The actor belonging to a Group.                                           | —                          |


## SQL Support


### Spark SQL

- Spark SQL (ANSI SQL compliant). Can be used **alongside Python and Scala**.
- Databricks SQL Warehouse supports lightweight BI queries.
- SQL cells and Python cells can coexist in the same Notebook.
- Supports Delta Lake-specific syntax such as MERGE and OPTIMIZE.

```sql
MERGE INTO target_table t
USING source_table s
ON t.id = s.id
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *;
```


## Summary


| Item             | Databricks                          |
| ---------------- | ----------------------------------- |
| Core Strength    | AI/ML, large-scale batch processing |
| Data Format      | Structured to unstructured          |
| Languages        | Python / SQL / R / Scala / Java     |
| Storage Format   | Delta Lake (Parquet + transactions) |
| Setup Difficulty | Moderate                            |
| Pricing Model    | DBU (Databricks Units) usage-based  |


## Choose Databricks when

- You want to develop AI/ML models
- Your workflow is Python-centric
- You need to handle large-scale unstructured data
- Engineers or data scientists are the primary users


# Snowflake

> Snowflake focused overview — architecture, service hierarchy, SQL support, and when to choose it.

## What is Snowflake?


**In a nutshell: A cloud-native Data Warehouse**


Snowflake was designed from the ground up for storing and analyzing data. Its SQL-first design makes it highly compatible with analysts and BI tools, and it is easy to get started.

- Storage and compute are fully separated, enabling flexible scaling
- Multi-cloud support (AWS / GCP / Azure)
- Optimized for structured, tabular data
- Anyone who can write SQL can start using it immediately
- Powerful data sharing capabilities (Data Sharing)

## Architecture


Fully separates storage and compute — a cloud-native design.


| Layer             | Role                                                 |
| ----------------- | ---------------------------------------------------- |
| Virtual Warehouse | MPP compute cluster — multiple can run independently |
| Client / BI Tools | Connect via SQL / JDBC / ODBC                        |


**Key features**

- **Columnar storage** — compressed and optimized for fast aggregation
- **Time Travel** — query historical data from a past point in time
- **Zero-Copy Cloning** — create clone environments without copying data
- **Micro-partitioning** — automatic partitioning for query optimization

## Service Hierarchy


| # | Unit              | Description                                                          | Example                    |
| - | ----------------- | -------------------------------------------------------------------- | -------------------------- |
| ② | Account           | Primary operational unit. Created per cloud / region.                | Snowflake account endpoint |
| ④ | Schema            | Grouping within a Database.                                          | raw / staging / mart       |
| ⑥ | Virtual Warehouse | Compute resource. Size from XS to XL, multiple can run concurrently. | —                          |
| ⑧ | User              | The actor assigned a Role to operate the platform.                   | —                          |


## SQL Support


### SQL Native

- ANSI SQL compliant with proprietary extensions. **SQL is a first-class citizen** — it is the primary interface.
- Execute queries directly from the browser via Snowsight (Web UI).
- Time Travel and Zero-Copy Clone are both operated via SQL.
- Highly compatible with BI tools such as Tableau and Looker.

```sql
SELECT * FROM orders
  AT (TIMESTAMP => '2024-01-01');

CREATE TABLE dev_orders
  CLONE production.orders;
```


## Summary


| Item             | Snowflake                              |
| ---------------- | -------------------------------------- |
| Core Strength    | Analytics, BI, SQL processing          |
| Data Format      | Structured data focused                |
| Languages        | SQL-first (Python etc. also supported) |
| Storage Format   | Proprietary columnar (managed)         |
| Setup Difficulty | Easy                                   |
| Pricing Model    | Credit consumption                     |


## Choose Snowflake when

- You want to analyze data with SQL and connect BI tools
- You want to get started quickly with minimal setup
- Analysts or business teams are the primary users
