---
title: Transactions
genre: data
---

A **transaction** is a logical unit of work that groups one or more database operations. Everything in this directory answers the same question at five widening scopes: what a transaction guarantees, how it ends, how it survives a crash, how it coexists with other transactions, and how it spans machines.

The five layers are the classification axis for this directory, and each depends on the one before it. An outcome is only meaningful given atomicity; recovery only replays committed outcomes; concurrency control only matters once outcomes interleave; distributed coordination only arises once a single outcome spans nodes.

| Layer | Concern | File |
| --- | --- | --- |
| 0 | Foundational concept — what a transaction is, ACID | `acid.md` |
| 1 | Outcome control — commit and rollback | `commit-rollback.md` |
| 2 | Failure recovery — roll-forward | `roll-forward.md` |
| 3 | Concurrency control — shared and exclusive locks | `locks.md` |
| 4 | Distributed coordination — 2-phase commit | `two-phase-commit.md` |

## Concept Map

```
Transaction
├── Outcome Control
│   ├── Commit         → save permanently
│   └── Rollback       → discard changes
├── Recovery
│   └── Roll-forward   → replay after crash
├── Concurrency
│   ├── Shared Lock    → read only, shareable
│   └── Exclusive Lock → read/write, exclusive
└── Distribution
    └── 2-Phase Commit → atomic across nodes
```

## Related

The SQL surface for these concepts — `BEGIN`, `COMMIT`, `ROLLBACK`, `SAVEPOINT` — is the TCL sublanguage, documented in `../SQL/tcl.md`.

---

# What Is a Transaction

A **transaction** is a logical unit of work that groups one or more database operations. It follows the **ACID** properties:

- **Atomicity** — All operations succeed together, or none of them do.
- **Consistency** — The database moves from one valid state to another.
- **Isolation** — Concurrent transactions do not interfere with each other.
- **Durability** — Once committed, changes persist even after a system crash.

> Think of a transaction as a "contract" between the application and the database.

---

# Commit and Rollback

Commit and rollback are the two possible **endings** of a transaction — the layer that controls its outcome.

## Commit

- Finalizes all changes made during the transaction.
- Writes changes permanently to the database.
- Once committed, the changes cannot be undone by normal rollback.

## Rollback

- Cancels all changes made during the transaction.
- Restores the database to the state it was in before the transaction began.
- Triggered manually (application-level) or automatically (on error or deadlock).

| Action | Outcome |
| --- | --- |
| Commit | Changes are saved permanently |
| Rollback | Changes are discarded |

---

# Roll-forward

Roll-forward is a **recovery mechanism** used after a system crash.

## How It Works

1. The DB restores from the last known good **backup**.
2. It then **replays** committed transactions recorded in the **transaction log** (WAL — Write-Ahead Log).
3. The DB is brought up to the state it was in just before the crash.

## Rollback vs. Roll-forward

|  | Rollback | Roll-forward |
| --- | --- | --- |
| Trigger | Explicit cancel / error during TX | Crash recovery |
| Direction | Undo changes | Redo committed changes |
| Scope | Within a single transaction | Across many transactions |

> Roll-forward answers: *"What committed work was lost due to a crash?"*

---

# Locks

When multiple transactions run simultaneously, **locks** prevent data conflicts.

## Shared Lock (S-Lock)

- Allows **reading** the data.
- Multiple transactions can hold a shared lock on the same resource **simultaneously**.
- Blocks any exclusive lock (i.e., no writes allowed while shared locks exist).

## Exclusive Lock (X-Lock)

- Allows **reading and writing** the data.
- Only **one** transaction can hold an exclusive lock on a resource at a time.
- Blocks all other locks — both shared and exclusive.

## Compatibility Matrix

|  | S-Lock requested | X-Lock requested |
| --- | --- | --- |
| **S-Lock held** | OK Compatible | NG Blocked |
| **X-Lock held** | NG Blocked | NG Blocked |

> Rule of thumb: *Readers can share; writers need exclusive access.*

## Deadlock

A deadlock occurs when two transactions each hold a lock the other needs. The DB resolves this by rolling back one of the transactions automatically.

---

# 2-Phase Commit (2PC)

2PC is a protocol used when a **single transaction spans multiple nodes** (e.g., microservices, sharded databases).

## Why It Exists

In a distributed system, you cannot issue a simple `COMMIT` because each node is independent. 2PC ensures **all-or-nothing** atomicity across nodes.

## The Two Phases

**Phase 1 — Prepare (Voting)**

1. The **Coordinator** sends a `PREPARE` message to all **Participants**.
2. Each Participant checks if it can commit (validates, locks resources, writes to log).
3. Each Participant replies with `VOTE-YES` or `VOTE-NO`.

**Phase 2 — Commit or Abort (Decision)**

- If **all** Participants vote YES -> Coordinator sends `COMMIT` to all.
- If **any** Participant votes NO -> Coordinator sends `ABORT` (rollback) to all.

## Message Flow

```
Coordinator          Participant A     Participant B
    |--- PREPARE -------->|                 |
    |--- PREPARE ----------------->         |
    |<-- VOTE YES --------|                 |
    |<-- VOTE YES ----------------->        |
    |--- COMMIT --------->|                 |
    |--- COMMIT ----------------->          |
```

## Known Limitation

2PC has a **blocking problem**: if the Coordinator crashes after Phase 1, Participants are left in an uncertain "prepared" state until recovery. This is addressed by 3PC or Paxos/Raft-based protocols in modern systems.
