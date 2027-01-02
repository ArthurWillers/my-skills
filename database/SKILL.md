---
name: database
description: "Database engineering for complex schema design, indexing, query/ORM performance (N+1, EXPLAIN, cursor pagination, window functions), transactions/concurrency (locks, SKIP LOCKED, idempotency), zero-downtime migrations/backfills, external data import/cleaning/dedup (CSV/OFX/spreadsheets), SQL vs NoSQL models, and PostgreSQL/MySQL/SQLite gotchas & extensions. Trigger for schema design, query/lock optimization, migrations, or data import."
---

# Database

High-impact database engineering focused on traps models forget (not basic SQL). Assumes `lean`.

## Neighbors
- **Permissions/RLS policy, PII/LGPD, encryption, SQLi threat model:** `security` (DB-layer mechanics stay here).
- **Backups/tested restores, host ops, deploy order:** `deploy`.
- **General bug loop:** `debug` (points back here for slow queries/locks/deadlocks).

## Modes
- **Light (default):** apply Core Rules + load only the matching reference(s).
- **Complete (new domain, large overhaul, prod migration on big tables, slow-query/lock audit, high-stakes import):** entity/invariant map, antipattern audit, `EXPLAIN (ANALYZE, BUFFERS)` on hot queries, expand-contract + rollback plan, or full staging/reconciliation.

## Reference Index (Load on Demand)

| Priority | Topic | File |
|---|---|---|
| **CRITICAL** | Conceptual modeling, 3NF, invariants, constraints, types, keys, history, antipatterns | [references/conceptual-modeling.md](references/conceptual-modeling.md) |
| **CRITICAL** | Physical schema, composite/FK/partial/covering/GIN/GiST indexes, JSONB, partitioning | [references/indexes-and-physical-schema.md](references/indexes-and-physical-schema.md) |
| **CRITICAL** | Queries, N+1, JOIN semantics, cursor pagination, CTEs/windows, EXPLAIN, ORM vs SQL, pooling | [references/queries-orm-and-performance.md](references/queries-orm-and-performance.md) |
| **HIGH** | Isolation levels, lost updates/write skew/deadlocks, idempotency, `SKIP LOCKED` queues | [references/transactions-and-concurrency.md](references/transactions-and-concurrency.md) |
| **HIGH** | Schema/data/file-coupled migrations, expand-contract, concurrent indexes, batched backfills | [references/migrations-and-backfills.md](references/migrations-and-backfills.md) |
| **HIGH** | Rich pivots, hierarchies/trees, temporal/versioned data, FK-safe polymorphism, inheritance | [references/advanced-relationships.md](references/advanced-relationships.md) |
| **HIGH** | CSV/OFX/XLSX/JSON import, Brazilian formats (`;`, `,`, `DD/MM/YYYY`), staging, quarantine, dedup | [references/import-cleaning-dedup.md](references/import-cleaning-dedup.md) |
| **MEDIUM** | SQL vs NoSQL models; PostgreSQL/MySQL/SQLite traps & extensions | [references/database-models-and-engines.md](references/database-models-and-engines.md) |

## Always-On Core Rules
1. **Model the domain, not the screen (3NF first):** one source per fact; denormalize only for a measured read bottleneck with a declared copy owner. Refuse CSV-in-column, EAV workarounds, FK-less polymorphism, and unowned derived state.
2. **Enforce invariants in DB constraints:** `NOT NULL`, `UNIQUE`, `CHECK`, `FOREIGN KEY`, `EXCLUDE` protect every writer (app, jobs, imports, admin).
3. **Exact types:** money as integer cents or `NUMERIC` (never float); UTC instants (`TIMESTAMPTZ`) separate from civil `DATE`; `NULL` = unknown, never 0/empty/false.
4. **Deliberate indexes + FK indexes:** justify every index via `EXPLAIN` against write cost. **PostgreSQL does NOT auto-index foreign keys** — add them explicitly to speed joins and avoid parent-delete locks.
5. **ORM by default, parameterized raw SQL when specialized:** ORM for standard CRUD/composition; parameterized raw SQL for windows, reports, bulk upserts, locks. Never concatenate values or unvalidated identifiers.
6. **Prevent N+1 and unbounded reads:** explicit eager loading; cursor pagination with unique tiebreaker on large sets; push tenant/owner filters into SQL.
7. **Short transactions, no external I/O inside:** don't trust `READ COMMITTED` for check-then-act — use unique constraints, atomic `UPDATE ... WHERE`, ordered row locks, or stricter isolation. Use `FOR UPDATE SKIP LOCKED` for queues.
8. **Forward-only, old-code-safe migrations:** separate DDL from batched backfills; expand-contract for breaking changes; short `lock_timeout`; concurrent indexes; state honestly when irreversible.
9. **Never import raw into live tables:** keep originals untouched; profile encoding/delimiters; load via staging; normalize to compare while preserving display value; quarantine bad rows with reasons; idempotent + reconcile totals.
10. **DB security hygiene:** least-privilege roles; in RLS, index policy columns and wrap stable auth lookups in `(SELECT ...)` so they evaluate once per query (`security`).
