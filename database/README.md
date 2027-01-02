# database

Covers high-impact database engineering: domain modeling, indexing, query and ORM performance, transactions, concurrency, zero-downtime migrations, external data imports, and engine-specific traps across PostgreSQL, MySQL, and SQLite. Light mode (default) applies the core rules and loads only matching references; Complete mode adds entity/invariant mapping, `EXPLAIN (ANALYZE, BUFFERS)`, expand-contract rollout plans, or full staging reconciliation for high-stakes work. Does not cover permission/RLS policy design, PII/LGPD compliance, encryption, or backup/host operations.

## Contents

- [SKILL.md](SKILL.md): Core rules, mode selection, and reference index.
- [ATTRIBUTION.md](ATTRIBUTION.md): Sources and licensing notes.
- [references/conceptual-modeling.md](references/conceptual-modeling.md): 3NF modeling, invariants, constraints, exact types, keys, and antipatterns.
- [references/indexes-and-physical-schema.md](references/indexes-and-physical-schema.md): Composite, FK, partial, covering, GIN/GiST indexes, JSONB, and partitioning.
- [references/queries-orm-and-performance.md](references/queries-orm-and-performance.md): N+1 prevention, JOIN semantics, cursor pagination, CTEs/windows, `EXPLAIN`, and pooling.
- [references/transactions-and-concurrency.md](references/transactions-and-concurrency.md): Isolation levels, lost updates, write skew, deadlocks, idempotency, and `SKIP LOCKED` queues.
- [references/migrations-and-backfills.md](references/migrations-and-backfills.md): Expand-contract rollouts, concurrent indexes, and batched backfills.
- [references/advanced-relationships.md](references/advanced-relationships.md): Rich pivots, hierarchies, temporal/versioned rows, and FK-safe polymorphism.
- [references/import-cleaning-dedup.md](references/import-cleaning-dedup.md): CSV/OFX/XLSX/JSON staging, Brazilian formats, quarantine, and deduplication.
- [references/database-models-and-engines.md](references/database-models-and-engines.md): SQL vs NoSQL trade-offs and PostgreSQL/MySQL/SQLite gotchas.

## Related Skills

- [security](../security/README.md): RLS authorization policies, PII/LGPD handling, encryption, and SQLi threat models.
- [deploy](../deploy/README.md): Backups, isolated restore tests, and deployment order.
- [debug](../debug/README.md): General root-cause debugging loop for failures outside the database layer.
- [lean](../lean/README.md): Baseline scope and abstraction discipline.
