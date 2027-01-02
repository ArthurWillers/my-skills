# Transactions, Isolation & Concurrency

Concurrency bugs pass every unit test and corrupt production silently. Enforce invariants at the database boundary, keep transactions short, and design for retries. Based on DDIA (Kleppmann, ch. 7) and `supabase/agent-skills` (MIT).

## 1. What Isolation Levels Actually Guarantee

Never assume a transaction automatically prevents race conditions — understand the exact anomalies allowed by your engine's default!

| Anomaly | `READ COMMITTED` (PG default) | `REPEATABLE READ` (PG / MySQL InnoDB default) | `SERIALIZABLE` |
|---|---|---|---|
| **Dirty Read** (reading uncommitted writes) | Prevented | Prevented | Prevented |
| **Non-Repeatable Read** (re-reading same row changes) | **Possible** | Prevented | Prevented |
| **Lost Update** (read → compute in app → overwrite) | **Possible!** | Prevented in PG (errors on conflict); **possible in InnoDB** without `FOR UPDATE` | Prevented |
| **Write Skew** (two txns read overlapping set, mutate disjoint rows violating invariant, e.g. last on-call doctor leaves) | **Possible!** | **Possible!** | Prevented (via serialization failure retry) |

**Key lesson:** Under `READ COMMITTED`, doing `SELECT balance`, checking `balance >= 100` in app code, and running `UPDATE balance = balance - 100` is a classic **race condition / double-spend**.

## 2. Enforcing Invariants Under Concurrency

Pick the lightest mechanism that actually guarantees the invariant:

1. **Database constraint (best when possible):** `UNIQUE`, `CHECK (balance_cents >= 0)`, or `EXCLUDE USING gist` (non-overlapping bookings). Atomic and impossible to bypass.
2. **Atomic conditional `UPDATE`:**
   ```sql
   UPDATE wallets
   SET balance_cents = balance_cents - $amount
   WHERE id = $wallet_id AND balance_cents >= $amount
   RETURNING balance_cents;
   ```
   Zero extra round-trips; row lock held only for the single statement; check affected row count.
3. **Optimistic locking (low contention, user edit forms):** add `version BIGINT NOT NULL DEFAULT 1`, update with `WHERE id = $id AND version = $expected_version` setting `version = version + 1`. If `0` rows affected, conflict detected — reload/retry or return `409 Conflict`.
4. **Pessimistic locking (high contention, multi-row aggregate invariants):** lock the aggregate root first with `SELECT ... FROM accounts WHERE id = $id FOR UPDATE` (or `FOR NO KEY UPDATE` in Postgres to avoid blocking child FK inserts). Use `NOWAIT` to fail fast instead of piling up lock waiters.
5. **`SERIALIZABLE` isolation (cross-row write skew):** when no single parent row exists to lock, use `SERIALIZABLE` **with an application retry loop** on serialization error (`SQLSTATE 40001` in PG / `1213` in MySQL).

## 3. Transaction Hygiene & Deadlock Prevention

- **Zero external I/O inside a transaction:** never call HTTP APIs, payment gateways, email/SMS providers, file uploads, or LLMs while holding an open DB transaction. External latency holds row locks, starves connection pools, and blocks `VACUUM`.
- **Prevent deadlocks by consistent lock order:** whenever a transaction updates or locks multiple rows (e.g., transferring money between two accounts, updating multiple inventory SKUs), always lock them in a **deterministic sorted order** (`ORDER BY id ASC`).
- **Keep transactions narrow and bounded:** set `lock_timeout` (e.g., `2s–5s`) and `idle_in_transaction_session_timeout` (e.g., `30s–2m`) so abandoned transactions cannot wedge the database.

## 4. Idempotency & Transactional Outbox

Networks retry; webhooks deliver twice; users double-click.
- **Idempotency key:** store a `UNIQUE` `(scope, idempotency_key)` record inside the **same transaction** as the domain write (e.g., creating a payment or ledger entry). On duplicate key, return the stored result instead of applying the effect twice.
- **Transactional Outbox (reliable side effects):** never do `DB commit` → `publish event / send webhook` hoping nothing crashes in between. Write an `outbox_events` row inside the **same DB transaction**, commit, and have a separate worker dispatch pending outbox rows idempotently.

## 5. Database-Backed Work Queues (`SKIP LOCKED`)

When volume is small to moderate, a relational queue avoids operating a separate broker (fewer moving parts, transactional enqueue).
- **Use `FOR UPDATE SKIP LOCKED`** (PostgreSQL 9.5+, MySQL 8.0+) so parallel workers claim distinct jobs without blocking each other:
  ```sql
  UPDATE jobs
  SET status = 'processing', worker_id = $1, locked_at = now(), attempts = attempts + 1
  WHERE id = (
    SELECT id FROM jobs
    WHERE status = 'pending' AND run_at <= now()
    ORDER BY priority DESC, run_at ASC
    LIMIT 1
    FOR UPDATE SKIP LOCKED
  )
  RETURNING *;
  ```
- **Guard rails:** index partially (`WHERE status = 'pending'`), add a visibility/lease timeout to reclaim jobs from crashed workers, enforce max attempts + dead-letter status, and make every job handler idempotent.
- **Advisory locks (`pg_advisory_xact_lock`):** useful for app-level singleton coordination (e.g., preventing duplicate cron runs or serializing per-tenant syncs) without locking a real table row — prefer transaction-scoped (`_xact_`) locks over session locks when using connection poolers.

## 6. Eventual Consistency Boundaries

Accept eventual consistency **only** where stale reads are harmless and declared (search indexes, analytics summaries, notification feeds, cache invalidation). Never accept eventual consistency for money balances, inventory/seat reservation, authorization checks, or uniqueness constraints.
