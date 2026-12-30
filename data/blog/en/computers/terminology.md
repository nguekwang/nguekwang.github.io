---
title: Tech Terminology
genre: computers
---

This page is a growing glossary of general-purpose tech and CS concepts — broadly applicable ideas that are worth knowing regardless of specific tools or domains.

## Sandbox

**Definition**

A sandbox is an isolated execution environment that prevents code or processes from affecting the surrounding system. Anything running inside a sandbox cannot — by design — read, write, or interfere with resources outside of it, and vice versa.

---

## Key Characteristics

- **Isolation**: The sandboxed process is separated from the host environment
- **Containment**: Any side effects (file writes, network calls, crashes) stay within the boundary
- **Security**: Even if the sandboxed code is malicious or buggy, the damage is limited

---

## Where Sandboxes Appear

| Context          | Example                                  |
| ----------------- | ----------------------------------------- |
| Browser          | WebAssembly (Wasm), JavaScript runtime   |
| OS / Mobile      | macOS App Sandbox, Android app isolation |
| Containers       | Docker, LXC                              |
| Virtual Machines | VMware, VirtualBox                       |
| Security / AV    | Malware analysis environments            |
| CI/CD            | Ephemeral test runners                   |

---

## Core Idea

The concept is the same across all contexts: _what happens in the sandbox, stays in the sandbox._ The scope of containment varies — a browser sandbox limits DOM access, while a container sandbox limits OS-level access — but the underlying principle is identical.

## Fallback

**Definition**

A fallback is a backup behavior or value that is used when the primary option is unavailable, fails, or is unsupported. The system "falls back" to an alternative to maintain functionality rather than failing outright.

---

## Key Characteristics

- **Resilience**: The system continues to function even when something goes wrong
- **Transparency**: Ideally, the user experiences little to no disruption
- **Hierarchy**: Fallbacks often form a chain — if option A fails, try B; if B fails, try C

---

## Where Fallbacks Appear

| Context        | Example                                                           |
| --------------- | ------------------------------------------------------------------ |
| Frontend / CSS | Font stacks: `font-family: "CustomFont", Arial, sans-serif`       |
| APIs           | If the primary endpoint is down, route to a secondary one         |
| Authentication | If SSO fails, fall back to password login                         |
| Localization   | If a translation is missing, fall back to the default language    |
| Databases      | If the primary DB is unreachable, read from a replica             |
| AI / ML        | If model inference times out, return a cached or default response |

---

## Core Idea

Fallback is fundamentally about **graceful degradation** — the idea that a system should handle failure in a controlled way, preserving as much functionality as possible rather than crashing entirely. The best fallbacks are invisible to the end user.

## Graceful

**Definition**

"Graceful" is an adjective used in engineering to describe a system's ability to handle unexpected situations — failures, shutdowns, errors — in a controlled and non-destructive way. Rather than crashing abruptly, a graceful system takes deliberate steps to preserve state, notify users appropriately, and leave room for recovery.

---

## Key Characteristics

- **Controlled**: The system responds to problems in a predictable, defined manner
- **Non-destructive**: Data integrity and system state are preserved as much as possible
- **User-aware**: End users are shielded from raw technical failures (e.g. no stack traces exposed)
- **Recoverable**: The system leaves itself — and its dependencies — in a state that allows recovery

---

## Common Patterns

| Pattern                     | What it means                                                                                                      |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Graceful degradation**    | When part of a system fails, the rest continues to function at reduced capacity rather than going down entirely    |
| **Graceful shutdown**       | Before terminating, a process finishes in-flight requests and releases resources cleanly, avoiding data corruption |
| **Graceful error handling** | Errors are caught and communicated meaningfully, rather than exposing raw stack traces or crashing silently        |
| **Graceful retry**          | On failure, the system retries with backoff rather than hammering the dependency or giving up immediately          |

---

## Core Idea

Graceful is fundamentally about **respect for state and continuity**. The opposite — an abrupt or forceful response — prioritizes speed of failure over safety. A classic example of _non-graceful_ behavior is `kill -9` on a Unix process: it terminates immediately with no cleanup, potentially leaving data in an inconsistent state.

Graceful behavior asks: _"What is the least harmful way to handle this situation?"_

---

## Related Terms

- **Fallback** — a specific mechanism for graceful degradation
- **Circuit breaker** — a pattern that gracefully cuts off a failing dependency
- **Idempotency** — allows graceful retries without side effects

## Snapshot

**Definition**

A snapshot is a point-in-time copy of the state of a system, dataset, or resource. It records exactly what something looks like at a specific moment, without continuously tracking every change that occurs afterward.

---

## Key Characteristics

- **Point-in-time**: Captures state at a single, specific moment — not a continuous recording
- **Read-only reference**: Typically treated as immutable once taken; the original continues to change independently
- **Efficiency**: Modern implementations often use _copy-on-write_, meaning only the _differences_ from the original are stored, keeping snapshots lightweight
- **Restorability**: Snapshots are commonly used to roll back to a known-good state if something goes wrong

---

## Where Snapshots Appear

| Context                | Example                                                                            |
| ------------------------- | ------------------------------------------------------------------------------------- |
| Databases              | Capturing table state at a given timestamp for auditing or time-travel queries     |
| Cloud infrastructure   | AWS EBS snapshots, Azure disk snapshots                                            |
| Version control        | Git commits are conceptually snapshots of the entire repository at a point in time |
| Virtual Machines       | VM snapshots for backup or rollback before risky changes                           |
| File systems           | ZFS, Btrfs snapshot features                                                       |
| Data pipelines / DWH   | Snapshot tables in dbt, incremental models with snapshot strategy                  |
| CDPs / Marketing tools | Capturing segment membership or attribute values at a specific date                |

---

## Snapshot vs. Backup

The two terms are often confused but serve different purposes:

- A **snapshot** is fast and lightweight — it's a frozen reference to a state, not necessarily a full independent copy
- A **backup** is a complete, standalone copy intended for long-term retention and disaster recovery

Snapshots are typically used for _short-term_ rollback; backups are for _long-term_ protection.

---

## In Data Contexts

In data engineering and analytics, "snapshot" often refers to a strategy for handling **slowly changing dimensions (SCD)**. Rather than overwriting a record when it changes, a snapshot strategy inserts a new row with the updated values and a timestamp, preserving the full history.

This allows queries like:

> _"What did this customer's attributes look like on a given date?"_

Tools like **dbt** have a built-in `snapshot` command specifically for this pattern.

---

## Core Idea

A snapshot answers a simple but powerful question: _"What did this look like at that moment?"_ Whether the subject is a disk, a database, or a customer record, the principle is the same — freeze the state, preserve it, and make it retrievable.

## XaaS (Everything as a Service)

詳細は `[computing-reference.md](../../life/notes/computing-reference.md)` を参照。

## Layer 1 — Infrastructure

**IaaS (Infrastructure as a Service)**

**NaaS (Network as a Service)**

**STaaS (Storage as a Service)**

Exposes raw or object storage independently of compute. Examples: AWS S3, Cloudflare R2, Google Cloud Storage.

## Layer 2 — Platform

**PaaS (Platform as a Service)**

**FaaS (Function as a Service)**

**CaaS (Container as a Service)**

Orchestrates containerized workloads, abstracting away the container runtime and cluster management. Examples: AWS ECS, Google Cloud Run, Fly.io.

**DBaaS (Database as a Service)**

Manages database provisioning, scaling, backups, and failover. Examples: PlanetScale, Supabase, AWS RDS.

**MLaaS (Machine Learning as a Service)**

Provides managed infrastructure for model training and inference. Examples: AWS SageMaker, Google Vertex AI.

## Layer 3 — Application

**SaaS (Software as a Service)**

**BaaS (Backend as a Service)**

**IDaaS (Identity as a Service)**

Offloads authentication and authorization to a dedicated provider. Examples: Auth0, Okta, AWS Cognito.

## Layer 4 — Domain-Specific

**SECaaS (Security as a Service)**

**DRaaS (Disaster Recovery as a Service)**

Automates failover and recovery operations to meet RTO/RPO requirements. Examples: AWS Elastic Disaster Recovery.

**DaaS (Desktop as a Service)**

Streams virtual desktop environments to end users. Examples: AWS WorkSpaces, Citrix.

**COMPaaS (Communications as a Service)**

Exposes telephony, messaging, and email delivery as programmable APIs. Examples: Twilio, SendGrid.

## Key Trade-off

## Reductionism and Wholism

日本で比較的定着している定義では、還元主義（Reductionism）とは、考察・研究している対象の中に階層構造を見つけ出し、上位階層において成立する基本法則や基本概念が、「いつでも必ずそれより一つ下位の法則と概念で書き換えが可能」としてしまう考え方のこと。あるいは、複雑な物事でも、それを構成する要素に分解し、それらの個別（一部）の要素**だけ**を理解すれば、元の複雑な物事全体の性質や振る舞いもすべて理解できるはずだ、と想定する考え方を指す。上記のような考え方・主張に対する否定的な呼称として使われることも多く、**要素還元主義**とも言う。

一方、「要素還元主義」に対して「全体論（ホーリズム）」という考え方がある。ホーリズム（Holism）とは、ある系（システム）全体は、それの部分の算術的総和以上のものである、とする考えのことである。あるいは、全体を部分や要素に還元することはできない、とする立場である。

## First-class functions

あるプログラミング言語が**第一級関数 (First-class functions)** を持つと言われる場合、その言語の関数がその他の変数と同様に扱われることを表す。こうした言語では、関数を他の関数への引数として渡したり、他の関数から返却したり、変数の値として代入したりすることができる。

## Module (library)

Collective components which have certain functions and work on their own. This term originally comes from architecture. It enables engineers to share roles and collaborate on development.

## UML Use Case Diagram

A use case diagram is a type of UML (Unified Modeling Language) diagram that visually represents the interactions between users (actors) and a system. It helps to define the functional requirements of a system by showing how users interact with it.

**Key components**

1. **Actors** – Represent users or external systems that interact with the system (e.g., customer, admin, payment gateway).
2. **Use Cases** – Represent specific functionalities or tasks that the system provides (e.g., "Login", "Make Payment").
3. **System Boundary** – Defines the scope of the system, indicating what is included and excluded.
4. **Relationships** – Show connections between actors and use cases. These include:
   - Association (solid line) – Represents an interaction between an actor and a use case.
   - Include (dashed arrow with `<<include>>`) – Indicates that a use case is always called within another use case.
   - Extend (dashed arrow with `<<extend>>`) – Indicates that a use case is conditionally added to another use case.

**Example**

For an Online Shopping System, a simple use case diagram might include:

- Actors: Customer, Admin
- Use Cases: Browse Products, Add to Cart, Make Payment, Manage Orders
- Relationships:
  - The Customer can "Browse Products" and "Make Payment."
  - "Make Payment" includes "Enter Payment Details."
  - "Manage Orders" extends "Make Payment" (e.g., only if payment is successful).

Use case diagrams help in software development by clarifying system behavior, aiding communication between stakeholders, and serving as a foundation for further design and documentation.

## UML Activity Diagram

### 処理
- 分岐
- マージ

### 並行処理
- フォーク
- ジョイン
- タイヤ制御
