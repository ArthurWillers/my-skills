# Queries, ORM Discipline & Performance

Write predictable queries, eliminate hidden statement amplification, and verify plans on realistic data. Adapted from `supabase/agent-skills`, `planetscale/database-skills`, and `github/awesome-copilot` (MIT, framework-neutral).

## 1. ORM vs Raw SQL (Decision Rule)

- **Default to ORM / query builder** for normal CRUD, relations, authorization scopes, and dynamic filter composition — it protects against injection, keeps domain types aligned, and stays maintainable.
- **Drop to parameterized raw SQL** when the query genuinely needs SQL expressive power or bulk efficiency: window functions, recursive CTEs, complex reporting aggregations, `INSERT ... ON CONFLICT` bulk upserts, `MERGE`, or `FOR UPDATE SKIP LOCKED` queues.
- **Non-negotiable:** always bind values with parameters (`?` / `$1` / `:name`). Dynamic column/sort/table names must come from a closed server-side allowlist (see `security`).

## 2. Problem → Anti-Pattern → Fix (ORM & Query Traps)

### N+1 Queries & Silent Lazy Loading
- **Problem:** 1 query fetches 50 rows, then rendering/looping fires 50+ queries for related records (including hidden triggers in accessors, serializers, and `@can`/policy checks).
- **Anti-pattern:** relying on implicit lazy loading inside loops, or making associations globally eager everywhere (which over-fetches on every unrelated endpoint).
- **Fix:** choose fetching **per query** (explicit eager loading / `JOIN FETCH` / batched `WHERE parent_id IN (...)` / `withCount` / `withSum`). Enable strict mode in dev/test to throw on lazy loading and missing attributes. Measure statement counts in automated tests.

### `LEFT JOIN` Silently Converted to `INNER JOIN`
- **Problem:** `LEFT JOIN orders o ON o.user_id = u.id WHERE o.status = 'paid'` drops users without orders because `o.status` is `NULL` for unmatched rows.
- **Fix:** put filter predicates on the right-hand table inside the `ON` clause (`LEFT JOIN orders o ON o.user_id = u.id AND o.status = 'paid'`), or check `o.id IS NULL` for anti-joins (better: `NOT EXISTS`).
- **Cardinality explosion:** joining two independent `1:N` child tables in one query multiplies rows (`M × N`) and corrupts `SUM`/`COUNT`. Aggregate each child in a subquery/CTE first, or run two clean queries.

### `OFFSET` Pagination Decay
- **Problem:** `ORDER BY created_at DESC LIMIT 20 OFFSET 100000` scans and discards 100,000 rows; concurrent inserts cause duplicate/skipped items across pages.
- **Anti-pattern:** using `OFFSET` on deep feeds, logs, exports, or background batch loops; omitting a unique tiebreaker in `ORDER BY` (produces non-deterministic page boundaries when timestamps tie).
- **Fix:** **keyset / cursor pagination** with a unique tiebreaker matching a composite index:
  ```sql
  SELECT id, created_at, title
  FROM posts
  WHERE (created_at, id) < ($last_created_at, $last_id)
  ORDER BY created_at DESC, id DESC
  LIMIT 20;
  ```
  Use `OFFSET` only for small, bounded admin tables where arbitrary page-number jumps are required. Never paginate in memory after a collection join fetch.

### Over-Fetching & In-Memory Filtering
- **Problem:** loading whole entities/blobs (`SELECT *`) or fetching all rows and filtering by tenant/owner/status in application code.
- **Fix:** push every filter and tenant/owner predicate into the SQL `WHERE` clause; project only needed columns/DTOs on hot paths and list views; cap maximum page size on the server.

### Row-by-Row Writes
- **Problem:** issuing 10,000 individual `INSERT`/`UPDATE` round-trips inside a loop.
- **Fix:** multi-row batched `INSERT` / `COPY` (500–5,000 rows per batch), `INSERT ... ON CONFLICT DO UPDATE` (updating only when values actually changed via `WHERE ... IS DISTINCT FROM`), or `UPDATE ... FROM (VALUES ...)` / staging table join.

## 3. Window Functions, CTEs & Aggregations

- **Window functions (`ROW_NUMBER()`, `RANK()`, `SUM() OVER (...)`, `LAG()`/`LEAD()`):** compute rankings, running totals, and "latest record per group" in a single pass instead of correlated subqueries or N+1 loops.
  - PostgreSQL shortcut for "one latest row per group": `SELECT DISTINCT ON (user_id) * FROM events ORDER BY user_id, created_at DESC`.
- **Conditional aggregation:** compute multiple counts/sums in one scan (`COUNT(*) FILTER (WHERE status = 'paid')` in Postgres/SQLite, `SUM(CASE WHEN status = 'paid' THEN 1 ELSE 0 END)` portably) rather than running 4 separate `COUNT(*)` queries.
- **CTEs (`WITH`):** in PostgreSQL 12+, non-recursive CTEs referenced once are inlined by default; use `AS MATERIALIZED` / `AS NOT MATERIALIZED` deliberately only when verified in `EXPLAIN`.
- **Recursive CTEs:** always include a depth cap or cycle guard (`CYCLE ...` in PG14+ or path tracking) so corrupt cyclic data cannot loop infinitely.

## 4. Reading Query Plans (`EXPLAIN`) & Statistics

Never guess why a query is slow — measure with the real engine on realistic data volume:
- **PostgreSQL:** `EXPLAIN (ANALYZE, BUFFERS)` — watch:
  - **Estimated vs actual rows** (off by 10x+? Run `ANALYZE`, check skewed values / correlated columns → `CREATE STATISTICS`).
  - **Seq Scan** on large tables (missing index, low-selectivity filter, or function wrapping indexed column).
  - **Heap Fetches** on Index-Only Scans (high count means visibility map is stale → `VACUUM` lagging).
  - **External merge Disk** sorts or hash spills (`work_mem` too small or missing sort index).
  - **Shared hit vs read** buffers (I/O pressure, missing covering index, or over-wide rows).
- **MySQL:** `EXPLAIN ANALYZE` (8.0.18+) — watch `type: ALL`, `Using temporary`, `Using filesort`, `rows` vs actual.
- **SQLite:** `EXPLAIN QUERY PLAN` — watch `SCAN` vs `SEARCH ... USING INDEX` and `USE TEMP B-TREE FOR ORDER BY`.
- **Telemetry:** enable `pg_stat_statements` (Postgres) or Performance Schema (MySQL) early to optimize by **total time × calls**, not gut feeling.

## 5. Connection Pooling & Prepared Statements

- **Pool sizing:** databases degrade sharply under hundreds of active connections due to context switching and memory per backend. Cap app pools conservatively (`~(2 × CPU cores) + disk spindles` active connections per DB node) and place a pooler (**PgBouncer** in transaction mode) in front when many workers/web processes connect.
- **Transaction pooling caveat:** session-level state (`SET`, temp tables, advisory session locks, named session prepared statements without pooler support) breaks under PgBouncer transaction pooling — use `SET LOCAL` inside transactions and check driver prepared-statement compatibility.
- **Timeouts:** always set `statement_timeout`, `lock_timeout`, and `idle_in_transaction_session_timeout` so a single wedged request cannot hold locks or block `VACUUM` indefinitely.
