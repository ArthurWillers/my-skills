# Physical Schema & Indexing

Indexes are deliberate trade-offs, never reflexes. Every index speeds specific reads while slowing every `INSERT`, `UPDATE` (blocking HOT updates in Postgres), and `DELETE`, plus consuming RAM and disk. Adapted from `supabase/agent-skills`, `planetscale/database-skills`, and `wshobson/agents` (MIT).

## 1. Foreign Keys & Mandatory Indexes

- **PostgreSQL does NOT automatically index foreign key columns.** Always create an explicit index on the referencing column (`CREATE INDEX idx_orders_user_id ON orders (user_id)`):
  - Speeds `JOIN`s and `WHERE user_id = ?` lookups.
  - Prevents full table scans and heavy lock waits on the child table whenever a parent row is deleted or its key updated.
- **MySQL InnoDB** *does* auto-create an index on FK columns if none exists — verify it isn't duplicated by a wider composite index.
- **SQLite** does **not** auto-index FK columns — create them explicitly.

## 2. Composite Index Column Order (Leftmost Prefix)

A composite B-tree index `(a, b, c)` serves queries filtering on `(a)`, `(a, b)`, or `(a, b, c)` — **not** `(b)` or `(c)` alone.

**Golden ordering rule: Equality → Sort / Range** (ESR):
1. **Equality (`=`, `IN`) columns first** (most selective or always-present tenant/owner key first, e.g. `tenant_id`).
2. **Sort (`ORDER BY`) or Range (`>`, `<`, `BETWEEN`) column last** — once a range predicate is hit, trailing columns cannot narrow the B-tree scan range (though they can still filter or cover).
3. **Direction matches sort** for mixed `ORDER BY a ASC, b DESC` (`CREATE INDEX ON t (a ASC, b DESC)`).

## 3. Specialized Index Types & When Each Wins

| Index | Purpose | Example / Note |
|---|---|---|
| **B-tree** (default) | `=`, `<`, `<=`, `>`, `>=`, `BETWEEN`, `ORDER BY`, prefix `LIKE 'abc%'` (with C/byte collation or `text_pattern_ops`) | Default for scalars; low-cardinality columns (`boolean`, 3-value `status`) rarely justify standalone B-trees — pair in composite or use partial index |
| **Partial** | Hot small subset of a large table | `CREATE INDEX ON jobs (run_at) WHERE status = 'pending'` — tiny index, stays in RAM; query `WHERE` must imply the index predicate |
| **Covering (`INCLUDE`)** | Enables **Index-Only Scans** without heap fetches | `CREATE INDEX ON orders (user_id, created_at DESC) INCLUDE (status, total_cents)` (Postgres/SQL Server; MySQL uses trailing key columns) |
| **Expression / Functional** | Queries transforming a column (`LOWER(email)`, `(payload->>'sku')`) | Function on a column kills plain B-tree; query expression must match the index expression verbatim |
| **Unique** | Enforces uniqueness *and* speeds lookups | `CREATE UNIQUE INDEX ... WHERE deleted_at IS NULL`; Postgres 15+ supports `NULLS NOT DISTINCT` |
| **GIN** (Postgres) | Multi-value containment: `JSONB`, arrays, `tsvector`, `pg_trgm` | Slower writes than B-tree; use `jsonb_path_ops` for smaller/faster `@>`-only JSONB indexes (sacrifices `?` key-existence operators) |
| **GiST** (Postgres) | Ranges (`tstzrange`), geometry/PostGIS, `ltree`, `EXCLUDE` constraints, `pg_trgm` KNN | Required for `EXCLUDE USING gist` overlap prevention |
| **BRIN** (Postgres) | Huge append-only tables physically ordered by column (timestamps, IDs) | Tiny footprint (KB vs GB); useless if physical disk order does not correlate with column order |

## 4. Index Traps & Hygiene

- **Leading wildcard (`LIKE '%term%'`) ignores B-tree:** use PostgreSQL `pg_trgm` GIN index, full-text search (`tsvector` + GIN / SQLite `FTS5` trigram / MySQL `FULLTEXT`), or a dedicated search engine.
- **Function or type mismatch kills index use:** `WHERE DATE(created_at) = '2026-01-01'` or comparing `TEXT` column to an integer parameter prevents B-tree use. Rewrite as range: `WHERE created_at >= '2026-01-01' AND created_at < '2026-01-02'`.
- **Redundant indexes:** if `(a, b)` exists, a standalone index on `(a)` is redundant (unless `(a)` is `UNIQUE`). Audit and drop unused indexes (`pg_stat_user_indexes` where `idx_scan = 0` over a full business cycle — keep unique constraints and FK indexes).
- **JSONB discipline:** keep core relational attributes and FKs as real columns. Use `JSONB` for optional/semi-structured metadata, enforce shape with `CHECK (jsonb_typeof(meta) = 'object')`, and if a JSONB scalar needs range/sort queries, extract it as a `GENERATED ALWAYS AS (...) STORED` column with a B-tree index.

## 5. Storage, Bloat, Partitioning & Workload Patterns

- **Update-heavy tables (Postgres):** keep frequently updated columns off wide tables if possible, avoid indexing rapidly mutated columns, and consider `fillfactor = 85–90` to allow **HOT (Heap-Only Tuple)** updates that skip index writes.
- **Clustered PK vs Heap:**
  - **MySQL InnoDB:** table rows are physically stored in PK B-tree order, and every secondary index stores the full PK value as its pointer. Keep PKs small and monotonically increasing (`BIGINT` or UUIDv7, never wide strings or random UUIDv4).
  - **PostgreSQL:** heap storage (not clustered by PK); `CLUSTER` is one-time and locks the table.
- **Partitioning (declarative `RANGE` / `LIST` / `HASH`):** justify only for very large tables (typically tens/hundreds of millions of rows) or fast retention drops (`DROP TABLE partition_2024_01` beats `DELETE` of 50M rows).
  - Queries must include the partition key for partition pruning.
  - Global `UNIQUE`/PK constraints in Postgres must include the partition key.
- **Temporary / Unlogged staging tables:** use `UNLOGGED` (Postgres) or `TEMPORARY` tables for rebuildable staging/import workloads to skip WAL overhead (never for durable user data — `UNLOGGED` truncates on crash).
