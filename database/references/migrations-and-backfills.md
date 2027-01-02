# Safe Migrations & Backfills

Evolve live schemas, data, and file-backed assets without downtime, table locks, or surprise data loss. Adapted from `affaan-m/ECC` (`database-migrations`, MIT) and `planetscale/database-skills` (MIT). Coordinate deploy sequencing and pre-migration backups with `deploy`.

## 1. Non-Negotiable Rules

1. **Every change is a versioned migration:** never run ad-hoc DDL in production; never edit a migration that has already been applied.
2. **Forward-only in production:** treat production recovery as a new forward migration (or backup restore), never blindly running `down()` on destructive changes.
3. **Separate schema DDL from data backfills:** one logical change per migration; never mix table alters and million-row `UPDATE`s in one transaction.
4. **Old app code must keep working during rollout:** during deploy, old and new app versions coexist against the same schema.
5. **Test on production-like volume and real engine:** a migration taking 5ms on 100 dev rows can hold an `ACCESS EXCLUSIVE` lock for 20 minutes on 10M rows.
6. **Honest rollback declaration:** before applying, state explicitly whether the migration is cleanly reversible or **irreversible** (e.g., column drop, destructive transform, type narrowing) — irreversible steps require a verified backup first (see `deploy`).

## 2. Lock Hygiene (Why Fast DDL Still Causes Outages)

Even a 1ms `ALTER TABLE` takes an `ACCESS EXCLUSIVE` lock in PostgreSQL. If a long-running report query holds a read lock, the `ALTER TABLE` **queues behind it — and every subsequent normal query queues behind the `ALTER TABLE`**, causing an instant site outage!

- **Always set a short `lock_timeout`** (e.g., `SET lock_timeout = '2s'`; `SET statement_timeout = '10s'`) inside migrations and retry on timeout. Failing fast beats piling up traffic.
- **Avoid full-table rewrites:**
  - PG 11+: `ADD COLUMN x BOOLEAN NOT NULL DEFAULT false` is instant (metadata-only) for **non-volatile** defaults. A **volatile** default (`clock_timestamp()`, `gen_random_uuid()`, `random()`) rewrites the whole table!
  - Changing column types (e.g., `INT` → `BIGINT`, shrinking `VARCHAR`) rewrites the table — use expand-contract instead.
- **Build indexes without blocking writes:**
  - PostgreSQL: `CREATE INDEX CONCURRENTLY` and `DROP INDEX CONCURRENTLY` (must run **outside** a transaction block; if a concurrent build fails, it leaves an `INVALID` index that you must `DROP INDEX CONCURRENTLY` and rebuild).
  - MySQL InnoDB: specify `ALGORITHM=INPLACE, LOCK=NONE` where supported.
- **Validate large constraints in two steps (PostgreSQL):**
  1. `ALTER TABLE orders ADD CONSTRAINT chk_pos CHECK (total_cents > 0) NOT VALID;` (fast metadata lock; enforces on new writes immediately).
  2. `ALTER TABLE orders VALIDATE CONSTRAINT chk_pos;` (scans table with `SHARE UPDATE EXCLUSIVE` — does **not** block reads or writes!).
  - Same two-step pattern works for `FOREIGN KEY` and `NOT NULL` (add a `CHECK (col IS NOT NULL) NOT VALID`, validate it, then `SET NOT NULL` — PG12+ reuses the validated check without a full scan!).

## 3. Expand-Contract (Zero-Downtime Breaking Changes)

Use for renaming columns/tables, changing types, splitting/merging columns, or dropping columns:

1. **Expand (Migration 1):** add the new column/table (nullable or safe default).
2. **Dual-write (App v2):** app still reads OLD, writes **both** OLD and NEW atomically across every writer (controllers, jobs, imports, CLI). Drain old-only writers before backfilling.
3. **Backfill (Separate script/job):** copy/transform historical rows in committed batches; verify zero mismatches (`WHERE new_col IS DISTINCT FROM old_col`).
4. **Cutover reads (App v3):** app reads NEW, keeps writing BOTH throughout the rollback window (so rolling back to App v2 still sees fresh data!).
5. **Stop dual-write (App v4):** once rollback window closes, migrate constraints/indexes to NEW, remove all code references to OLD, deploy App v4.
6. **Contract (Migration 2, later release):** drop OLD column/table in a separate migration after confirming zero remaining readers.

## 4. Batched Data Migrations (Transformations & Backfills)

Never run `UPDATE huge_table SET col = transform(col);` in one transaction (locks table, bloats MVCC/WAL, risks OOM/replication lag).

- **Walk bounded primary-key ranges** (`WHERE id > $cursor AND id <= $cursor + 5000`) or use `FOR UPDATE SKIP LOCKED` in committed batches of 1,000–10,000 rows.
- **Idempotent & resumable:** re-running from any checkpoint produces the same state (`AND new_col IS DISTINCT FROM computed_value`).
- **Throttle & vacuum:** add brief pauses between batches on busy servers and run `VACUUM ANALYZE` periodically on PostgreSQL to keep dead tuples under control.
- **Do not read-modify-write stale snapshots** into app memory when concurrent live traffic mutates the row — compute in SQL (`SET new_col = old_col`) or guard with optimistic version/predicate checks.

## 5. File-Coupled Migrations (DB + Disk / Object Storage)

When a migration transforms or moves data stored in **files** (uploads, generated PDFs, images, JSON blobs on disk or S3/R2) referenced by DB rows:

1. **Never overwrite or delete source files in place** during the migration.
2. **Write new files to a new path/key** (versioned or content-hashed) and verify checksum/readability before updating the DB pointer.
3. **Commit per item or small batch** with an explicit migration status column (`migrated_at` / `storage_version`) so interruptions resume cleanly without orphaned pointers.
4. **Keep old files untouched** during a soak/rollback window; clean up old files only in a separate, verified garbage-collection pass after confirming zero DB rows still reference them.
5. Verify disk/storage headroom before starting (dual-storage temporarily requires up to 2× space).

## 6. Pre-Deploy Migration Checklist

- [ ] Lock modes checked; `lock_timeout` set; indexes created `CONCURRENTLY`.
- [ ] Old app code remains compatible with the post-migration schema.
- [ ] Schema DDL and data backfill separated; backfill is batched, resumable, and idempotent.
- [ ] File-coupled steps write-verify-switch without destructive in-place edits.
- [ ] Tested on a real engine clone with production-like row count (up + app smoke + rollback/forward-fix plan).
- [ ] Irreversible steps explicitly declared and preceded by a verified backup (`deploy`).
