---
title: data-design
genre: data
---

## Overview of Data basis
- Data lake
- DWH
- Data mart

## Types of Data set
- Data source 
  - UNF
- Data lake 
  - Anything, non-organized
  - NF
- Data warehouse
  - Single Source of Truth
  - Well-organized
- Data mart
  - dbt (Data Building Tools)
  - Data mart DB

## Problem-solving
### Process of problem-solving
### Types of prolem-solving

## Importance of design
backtracking is the most time-waste tasks
### Essence
- What to make
- How to make
### Functional Requirements
# Functional Requirements

## 1 Overview
- **System Name:**
- **Version:**
- **Last Updated:**
- **Author:**

---

## 2 Actors
| Actor | Description |
|-------|-------------|
| Admin User | |
| End User | |
| External System | |

---

## 3 Functional Requirements

### 3.1 [Feature Name]

#### User Story
> As a [actor],
> I want to [action],
> So that [business value].

#### Use Cases
| ID | Use Case | Description |
|----|----------|-------------|
| UC-01 | | |
| UC-02 | | |

#### Acceptance Criteria
- [ ] Given [context], when [action], then [expected result].
- [ ] Given [context], when [action], then [expected result].

#### Data Flow
| Step | Input | Process | Output |
|------|-------|---------|--------|
| 1 | | | |
| 2 | | | |

#### CRUD Matrix
| Operation | Description | Actor |
|-----------|-------------|-------|
| Create | | |
| Read | | |
| Update | | |
| Delete | | |

---

### 3.2 [Feature Name]
*(repeat structure above)*

---

## 4 Dependencies & Constraints
- **Related IFs (Interface Definitions):**
- **External Systems:**
- **Known Constraints:**

---

## 5 Open Questions / TBD
| # | Question | Owner | Due Date |
|---|----------|-------|----------|
| 1 | | | |
### Non-functional Requirements
- Scalability
- Consistency
- Serviceability / Readability
- Reusability
### Metaphore
1. Construction

## data-design supplement

This post fills in the empty sections of [data-design](../data-design/). The original post is kept as it was written. The original post lists data lake, data warehouse and data mart without explaining them, and leaves Process of problem-solving, Types of problem-solving and Functional Requirements empty.

## From data source to data mart

| Layer | What it holds | Shape of the data | Typical users |
| --- | --- | --- | --- |
| Data source | The systems where data is made: application databases, logs, files, SaaS tools | Whatever each system uses | The systems themselves |
| Data lake | Raw copies of the sources, kept as they arrive | Any: tables, JSON, logs, images. The schema is applied when the data is read (schema-on-read) | Data engineers, data scientists |
| Data warehouse | Cleaned and integrated data from many sources, kept for analysis. It is meant to be the single source of truth | Tables with a fixed schema, decided before loading (schema-on-write) | Analysts, BI tools |
| Data mart | A subset of the warehouse for one department or one use, such as sales or marketing | Tables shaped for that use, often aggregated | One team |

The data moves left to right: extract from the sources, load into the lake, transform into the warehouse, and cut out marts. When the transformation happens inside the warehouse after loading, the flow is called ELT, and dbt (data build tool) is a common tool for writing those transformations as SQL.

## Process of problem-solving

A widely cited process is the four steps of George Polya's How to Solve It:

1. Understand the problem: what is unknown, what data is given, what conditions hold.
2. Devise a plan: find a connection between the data and the unknown, for example by recalling a similar problem.
3. Carry out the plan, checking each step.
4. Look back: check the result, and see whether the method can be used for other problems.

In system design, steps 1 and 2 correspond to requirements and design. This is why the original post says backtracking is the biggest waste of time: a mistake in understanding the problem is found only after building, and everything after it must be redone.

## Types of problem-solving

Herbert Simon divided problems into two kinds:

| Kind | Meaning | Example |
| --- | --- | --- |
| Well-structured | The goal, the allowed steps and the test for success are all clear | Sorting a list, a chess endgame |
| Ill-structured | The goal or the test for success is itself unclear and has to be decided while solving | Designing a data platform for a company |

Design problems are usually ill-structured, so the first task of design is to turn them into well-structured problems: decide what to make before deciding how to make it, as the original post's Essence section says.

## Functional requirements

- A functional requirement says what the system must do: the inputs it takes, the processing and the outputs, such as "a user can export the monthly sales as a CSV file".
- A non-functional requirement says how well it must do it: performance, availability, security, maintainability and so on. ISO/IEC 25010 lists these quality characteristics.

The template in the original post (actors, user stories, use cases, acceptance criteria, data flow, CRUD matrix) is a form for writing down the functional requirements.

## Sources

- [AWS: What is a data lake?](https://aws.amazon.com/what-is/data-lake/)
- [AWS: What is a data warehouse?](https://aws.amazon.com/what-is/data-warehouse/)
- [AWS: What is a data mart?](https://aws.amazon.com/what-is/data-mart/)
- [dbt documentation: What is dbt?](https://docs.getdbt.com/docs/introduction)
- [George Polya: How to Solve It (Princeton University Press)](https://press.princeton.edu/books/paperback/9780691164076/how-to-solve-it)
- [Herbert A. Simon: The structure of ill structured problems, Artificial Intelligence 4 (1973)](https://doi.org/10.1016/0004-3702(73)90011-8)
- [ISO/IEC 25010:2023 Product quality model](https://www.iso.org/standard/78176.html)
