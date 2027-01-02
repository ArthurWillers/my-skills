# Database Models, Engine Gotchas & Extensions

Choose the right data model by algebra and trade-offs (not product hype), and avoid the silent traps of PostgreSQL, MySQL/MariaDB, and SQLite.

---

## Part A — Database Models (SQL vs NoSQL as Technique)

Default to **relational (SQL)** unless the workload has a structural requirement that relational handles poorly — modern PostgreSQL covers JSONB, full-text search, arrays, time-series ranges, and vectors in one transactional engine without distributed consistency pain.

| Model | Core Algebra / Structure | Excels At | Trade-Offs / Traps |
|---|---|---|---|
| **Relational (SQL)** | Tables, FKs, joins, ACID transactions, set algebra | General OLTP, financial ledgers, complex queries, strong invariants | Horizontal write sharding is hard (rarely needed before tens of TB / huge write QPS) |
| **Document** | Self-contained nested JSON/BSON aggregates by key | Truly schema-less, self-contained aggregates read/written whole (CMS blocks, catalogs with wildly varying specs) | Cross-document joins, fan-out updates, and relational invariants get painful fast |
| **Key-Value** | O(1) lookup by opaque key (`GET`/`SET`/TTL) | Caches, sessions, rate-limit counters, ephemeral locks | No secondary queries/joins without maintaining manual indexes |
| **Wide-Column** | Partition key + clustering sort key | Massive write-heavy append workloads modeled strictly around known access patterns | Zero ad-hoc joins; schema must be redesigned per new query pattern |
| **Graph** | Nodes + typed directed edges, pointer-chasing traversal | Deep variable-hop traversals (fraud rings, dependency/knowledge graphs, social hops ≥ 4) | Overkill for 1–3 hop relations or simple trees (SQL recursive CTE / closure table suffices) |
| **Time-Series** | Time-partitioned compressed append-only metrics | High-frequency IoT/telemetry/metrics with downsampling & retention TTL | Poor for arbitrary random updates or relational joins |
| **Full-Text / Vector Search** | Inverted token index / HNSW ANN vector index | Faceted relevance search, typo tolerance, semantic similarity | Eventually consistent secondary index — never the primary source of truth |
| **Embedded (SQLite)** | In-process single-file SQL engine | Local apps, CLI tools, edge read-mostly sites, single-node small apps, test fixtures | Single writer at a time (even in WAL mode); no multi-host shared network access |

---

## Part B — Engine Gotchas & Extensions

### 1. PostgreSQL

**Silent traps to avoid:**
- **No automatic FK indexes:** always index referencing FK columns manually.
- **`TIMESTAMP` vs `TIMESTAMPTZ`:** `TIMESTAMP` (without time zone) discards timezone context — always use `TIMESTAMPTZ` for instants, `DATE` for civil dates.
- **Avoid `MONEY`, `CHAR(n)`, `SERIAL`:** use `NUMERIC(p,s)` (or integer cents), `TEXT` (+ `CHECK` length), and `BIGINT GENERATED ALWAYS AS IDENTITY`.
- **`UNIQUE` with `NULL`s:** allows duplicate `(col, NULL)` rows unless declared `UNIQUE NULLS NOT DISTINCT` (PG15+) or backed by a partial unique index.
- **`now()` vs `clock_timestamp()`:** `now()` returns transaction start time (constant inside a transaction); `clock_timestamp()` returns live wall clock.
- **Unquoted identifiers fold to lowercase:** always use `snake_case`; never quote mixed-case names.
- **MVCC, dead tuples & XID wraparound:** every `UPDATE`/`DELETE` leaves dead tuples until `VACUUM` runs. Never disable autovacuum; avoid long `idle in transaction` sessions; tune `autovacuum_vacuum_scale_factor` down (`0.01–0.05`) per-table on large write-heavy tables; never use `VACUUM FULL` online (takes `ACCESS EXCLUSIVE` lock — use `pg_repack` instead).
- **RLS performance:** wrap session/auth functions in `(SELECT current_setting(...))` inside RLS policies so Postgres evaluates once per statement instead of per row, and always index columns referenced by RLS predicates.

**High-value PostgreSQL extensions (verify availability on target host):**
- **`pg_trgm`:** trigram similarity (`%`, `similarity()`) and GIN/GiST index acceleration for leading-wildcard `LIKE '%term%'` and `ILIKE` searches.
- **`unaccent`:** accent/diacritic folding (essential for pt-BR search, e.g., `Café` → `Cafe`). **Gotcha:** `unaccent()` is `STABLE`, not `IMMUTABLE`; to index it, create an `IMMUTABLE` SQL wrapper calling the two-argument form `public.unaccent('public.unaccent', $1)`.
- **`btree_gist` / `btree_gin`:** combine scalar B-tree columns (`tenant_id`, `room_id`) with GiST/GIN types — **`btree_gist` is required for `EXCLUDE USING gist` non-overlapping constraints!**
- **`pgcrypto`:** cryptographic hashing, HMAC, random bytes, and symmetric encryption inside SQL when DB-side crypto is needed (prefer app-side Argon2id for user passwords).
- **`citext`:** case-insensitive text type for case-insensitive `UNIQUE`/FK constraints (for simple lookups, an expression index on `LOWER(col)` is lighter and avoids extension coupling).
- **`pgvector`:** native `vector` type + HNSW/IVFFlat ANN indexes for embeddings alongside relational filters.
- **`pg_stat_statements`:** essential query telemetry (enable early on every Postgres server).
- **`pg_repack`:** online table/index bloat removal without `VACUUM FULL` downtime.
- **`pg_cron`:** in-database scheduled jobs (maintenance, rollups) when OS cron/worker isn't warranted.
- **`ltree`:** native indexed materialized paths for hierarchies.
- **`postgis`:** full geospatial types, indexes, and distance/polygon queries.
- **`timescaledb`:** automated time-range partitioning, compression, and retention for heavy time-series.

---

### 2. MySQL / MariaDB (InnoDB)

**Silent traps to avoid:**
- **Broken 3-byte `utf8` (`utf8mb3`):** always use `utf8mb4` + `utf8mb4_0900_ai_ci` (MySQL 8+) or `utf8mb4_unicode_ci` (MariaDB) — 3-byte `utf8` silently truncates or errors on emojis and 4-byte Unicode.
- **Non-strict SQL modes:** without `STRICT_TRANS_TABLES` / `NO_ZERO_DATE`, MySQL can silently truncate strings, clamp numbers, or insert `0000-00-00` dates. Always enforce strict mode.
- **`TIMESTAMP` 2038 limit:** MySQL `TIMESTAMP` overflows in January 2038; use `DATETIME(6)` stored strictly in UTC for instants beyond 2038 (or future dates).
- **Clustered PK & secondary index bloat:** InnoDB physically orders the table by PK and appends the PK to every secondary index. Keep PKs narrow and monotonic (`BIGINT AUTO_INCREMENT` or UUIDv7); random UUIDv4 PKs cause severe page splits.
- **Implicit DDL commits:** DDL statements (`ALTER TABLE`, `CREATE INDEX`) cause an **implicit commit** in MySQL — DDL is **not** transactional like PostgreSQL!
- **Collations handle case & accent folding:** `_ci` = case-insensitive, `_ai_ci` = accent- & case-insensitive, `_bin` = exact binary. Beware: `_ai_ci` makes `Cafe` and `Café` collide on `UNIQUE` indexes!
- **JSON indexing:** index specific JSON fields via generated virtual/stored columns + B-tree index (MySQL 8+ also supports multi-valued indexes on JSON arrays).

**Native equivalents to Postgres extensions:**
- Accent/case folding → native collations (`utf8mb4_0900_ai_ci`).
- Full-text search → InnoDB `FULLTEXT` index (note: weaker than `pg_trgm` for arbitrary substring wildcards).
- Query telemetry → **Performance Schema** (`events_statements_summary_by_digest`).
- Scheduled DB jobs → **Event Scheduler** (`CREATE EVENT`).
- Vector search → MySQL 9.0+ native `VECTOR` type (MariaDB 11.7+ native `VECTOR`).
- Defragmentation → `OPTIMIZE TABLE` (check lock behavior on large tables; prefer `pt-online-schema-change` / `gh-ost` for zero-downtime rebuilds).

---

### 3. SQLite

**Silent traps to avoid:**
- **Foreign keys are OFF by default per connection!** Must execute `PRAGMA foreign_keys = ON;` on **every** connection open.
- **Dynamic typing ("type affinity"):** SQLite happily stores `'hello'` inside an `INTEGER` column unless you declare `STRICT` tables (SQLite 3.37+) and explicit `CHECK` constraints.
- **Concurrency & `SQLITE_BUSY`:** default rollback journal blocks readers during writes. For any web/multi-process app, always configure at startup:
  ```sql
  PRAGMA journal_mode = WAL;
  PRAGMA synchronous = NORMAL;
  PRAGMA busy_timeout = 5000;
  PRAGMA foreign_keys = ON;
  ```
  Even in WAL mode, SQLite allows **only one writer at a time** — use `BEGIN IMMEDIATE` for write transactions so conflicts wait cleanly on `busy_timeout` instead of failing mid-transaction with `SQLITE_BUSY` on upgrade from read to write!
- **No native `TIMESTAMPTZ` or `NUMERIC`:** store money as `INTEGER` cents (`BIGINT`) and instants as ISO-8601 UTC text (`YYYY-MM-DDTHH:MM:SS.SSSZ`, lexicographically sortable) or integer Unix milliseconds.
- **Limited `ALTER TABLE`:** complex column/constraint changes require creating the new table, copying rows, swapping, and recreating indexes inside a transaction (with `PRAGMA foreign_keys = OFF` + `PRAGMA foreign_key_check` carefully orchestrated).

**Native modules & equivalents:**
- Full-text & substring search → built-in **`FTS5`** virtual table (`tokenize='trigram'` for `%substring%` search, `unicode61 remove_diacritics 2` for pt-BR accent folding).
- Case-insensitive text → `COLLATE NOCASE` (ASCII-only; full Unicode case/accent folding needs ICU or app normalization).
- Vector search → **`sqlite-vec`** loadable extension.
- Encryption at rest → **SQLCipher**.
- Defragmentation → `VACUUM` (rewrites full DB file; needs 2× free disk space and exclusive lock).
