# Conceptual Modeling & Invariants

Model facts and invariants so illegal states are unrepresentable at the database boundary. Based on Codd's normal forms, *SQL Antipatterns* (Karwin), and *Designing Data-Intensive Applications* (Kleppmann, ch. 2).

## 1. Normalization & Deliberate Denormalization

- **Design to 3NF by default:** every non-key attribute depends on the key, the whole key, and nothing but the key. This eliminates insert, update, and delete anomalies.
- **Model the domain, not the UI:** screens reorganize every quarter; a fact stored in the wrong table taxes every query and migration for years.
- **When to denormalize (only after measurement):**
  1. Prove the normalized join is an actual bottleneck under realistic volume (`EXPLAIN`).
  2. Name the **single owner** responsible for updating the copy (trigger, generated column, transactional outbox, or materialized view).
  3. Define the **staleness contract** (strictly transactional vs eventually consistent) and a reconciliation query to detect/repair drift.
  - Never leave a derived column (`cached_total`, `items_count`) with "remember to update it in every controller."

## 2. Keys & Identity

- **Stable, meaningless surrogate primary keys:** use `BIGINT GENERATED ALWAYS AS IDENTITY` (or equivalent 64-bit auto-increment) for internal joins and compact B-tree indexes. Never use mutable business attributes (email, document number, slug) as primary keys — changing them cascades through every referencing table.
- **Natural keys become `UNIQUE` constraints**, not primary keys.
- **Public opaque identifiers:** when exposing sequential IDs leaks business volume or invites enumeration, expose a separate public ID column (or use time-ordered **UUIDv7 / ULID** as PK). Avoid random UUIDv4 as a primary key on large write-heavy tables (especially clustered-PK engines like InnoDB) because random inserts fragment B-tree pages and wreck cache locality.
- **Sequence gaps are normal:** rollbacks and concurrent transactions leave gaps (`1, 2, 5`). Never build gapless numbering on auto-increment; legal sequential numbers (invoice numbers) require an explicit serialized counter table inside a narrow transaction.

## 3. Types That Tell the Truth

- **Money:** integer minor units (`amount_cents BIGINT` + `currency CHAR(3)`) or exact `NUMERIC(p, s)` — **never** `FLOAT`/`DOUBLE` (binary rounding bugs) or Postgres `MONEY` (locale-dependent formatting).
- **Time:**
  - **Instants (events that happened):** UTC timestamp (`TIMESTAMPTZ` in Postgres, UTC `DATETIME` in MySQL, ISO-8601 UTC or Unix epoch in SQLite).
  - **Civil dates / local wall times (birthdays, recurring "09:00 America/Sao_Paulo" schedules):** store `DATE` or `(local_time, iana_timezone)` separately — converting future wall times to UTC breaks when daylight-saving rules change.
- **Strings:** unbounded `TEXT` + explicit `CHECK (length(col) <= n)` when a domain limit exists (avoids painful `VARCHAR` resize locks; enforce real limits like ISO codes or CPF/CNPJ length).
- **Closed enums:** use `TEXT` + `CHECK (status IN (...))` or a lookup table for evolving business states (altering native DB enums in production is rigid); reserve native `ENUM` only for tiny, truly immutable sets.
- **Booleans:** `BOOLEAN NOT NULL` unless tri-state (`unknown`) has real domain meaning. Often a nullable timestamp (`verified_at TIMESTAMPTZ`) is strictly better than `is_verified BOOLEAN` because it records *when* the fact became true.

## 4. Constraints as Executable Specification

Application validation produces good UX messages; database constraints guarantee truth across background jobs, imports, admin scripts, and concurrent requests.

- **`NOT NULL`:** default posture. Every nullable column is a conscious decision documenting that "unknown / not applicable" is valid. `NULL` means unknown — never overload it to mean `0`, `""`, or `false`.
- **`UNIQUE`:** enforce real-world uniqueness (`email`, `(tenant_id, slug)`, `(order_id, line_number)`). Remember standard SQL `UNIQUE` allows multiple `NULL`s — use `UNIQUE NULLS NOT DISTINCT` (Postgres 15+) or partial unique indexes (`WHERE deleted_at IS NULL`) when at most one active/null row may exist.
- **`CHECK`:** enforce row invariants (`price_cents >= 0`, `ends_at > starts_at`, `(status <> 'shipped') OR (shipped_at IS NOT NULL)`). Remember `CHECK` passes on `NULL` (3-valued logic), so pair with `NOT NULL`.
- **`FOREIGN KEY`:** always declare explicit `ON DELETE` / `ON UPDATE` semantics (`RESTRICT` by default, `CASCADE` only on true owned children, `SET NULL` only when an orphan is meaningful).
- **`EXCLUDE` (PostgreSQL with `btree_gist`):** enforce non-overlapping intervals directly in the DB (e.g., room bookings, effective-dated prices: `EXCLUDE USING gist (room_id WITH =, period WITH &&)`).

## 5. History, Soft Delete & Audit

- **Append-only ledgers for facts that matter:** financial movements, stock adjustments, status transitions, and contracts should be **append-only** — a correction inserts a compensating entry rather than overwriting history. Current state is a projection or latest-row view.
- **Soft delete (`deleted_at`) only with a declared reason:** soft delete contaminates every `SELECT`, breaks standard `UNIQUE` constraints (requiring partial indexes), complicates `FOREIGN KEY` cascades, and can violate LGPD/GDPR erasure requirements (see `security`). Prefer:
  1. Explicit domain lifecycle state (`active` / `archived` / `canceled`).
  2. Dedicated archive table for cold data.
  3. Real `DELETE` plus a minimal immutable audit log entry.
- **Audit by design:** add `created_by`, `created_at`, `updated_by`, `updated_at` (or an append-only audit log table) where accountability matters — not blindly on every lookup/join table.
- **Naming:** pick singular or plural table names and stay consistent across the entire schema; use `snake_case`, avoid cryptic abbreviations, name FKs clearly (`customer_id` referencing `customers(id)`).

## 6. Classic Antipatterns to Refuse

| Antipattern | Why it hurts | Correct design |
|---|---|---|
| **Comma-separated list in one column** (`tag_ids = "1,4,9"`) | Breaks FKs, indexing, uniqueness, and joins; forces regex/LIKE hacks | Normalized junction table (or native array + GIN only for truly non-relational tags) |
| **Entity-Attribute-Value (EAV)** for core domain fields | Destroys data types, `NOT NULL`, FKs, and turns simple reads into N self-joins | Real columns for stable domain attributes; `JSONB` (with `CHECK` schema validation) only for genuinely open-ended per-tenant/optional attributes |
| **Polymorphic `entity_type` + `entity_id` without FK** | Database cannot enforce referential integrity; orphans accumulate silently | Exclusive arcs, supertype table, or per-parent junction tables (see [advanced-relationships.md](advanced-relationships.md)) |
| **Unowned derived column** | Drifts out of sync on batch jobs, direct updates, or race conditions | Compute on read, use generated column, or assign single transactional owner + reconciliation |
| **Naive tree without query pattern** | Recursive reads or subtree updates blow up unexpectedly | Pick the right hierarchy model for read/write ratio (see [advanced-relationships.md](advanced-relationships.md)) |
| **Multi-column arrays** (`phone1, phone2, phone3`) | Arbitrary fixed limit, painful search across columns | Child table (`contact_phones`) with explicit type/priority |
