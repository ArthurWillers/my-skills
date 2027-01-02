# Advanced Relationships, Hierarchies & Temporality

Go beyond basic `1:N` and tag pivots when the domain involves rich associations, trees, history, polymorphism, or subtyping.

## 1. Rich Many-to-Many (Associative Entities)

A junction table is rarely just `(a_id, b_id)`. Attributes of the **relationship itself** belong on the junction table, not smeared onto either parent:
- Examples: `team_memberships(team_id, user_id, role, joined_at, invited_by)`, `order_items(order_id, product_id, quantity, unit_price_cents_snapshot)`.
- Decide uniqueness explicitly:
  - One active link per pair → `PRIMARY KEY (a_id, b_id)` or `UNIQUE (a_id, b_id)`.
  - Historical re-joins allowed (user leaves and rejoins a team) → surrogate PK `id` + partial unique index `UNIQUE (team_id, user_id) WHERE left_at IS NULL`.
- Remember: in a composite PK `(a_id, b_id)`, lookups by `b_id` alone need a reverse index `(b_id, a_id)` (or `(b_id)`).

## 2. Self-Referential Relations & Graphs

- **Simple parent/manager/referrer:** `manager_id BIGINT REFERENCES employees(id)` — add `CHECK (manager_id <> id)` to block trivial self-loops, and guard against cycles in application logic or triggers.
- **Undirected symmetric pairs** (friendships, related products): enforce canonical ordering `CHECK (user_a_id < user_b_id)` + `PRIMARY KEY (user_a_id, user_b_id)` so `(1, 5)` and `(5, 1)` can never duplicate.
- **General directed graphs (DAGs, dependencies):** edge table `(from_id, to_id, relation_type)` + recursive CTE with cycle detection (`CYCLE id SET is_cycle USING path` in PG14+, or array path tracking). If multi-hop graph traversals dominate the workload, consider a graph engine (see [database-models-and-engines.md](database-models-and-engines.md)).

## 3. Hierarchies & Trees (Pick by Read/Write Pattern)

Never design a tree without knowing which queries must be fast (ancestors, full subtree, immediate children, move subtree).

| Pattern | Schema | Fast | Costly / Trap | Best for |
|---|---|---|---|---|
| **Adjacency List** | `parent_id REFERENCES self(id)` | Insert, move subtree, immediate children; real FK integrity | Deep subtree/ancestor queries require recursive CTE (`WITH RECURSIVE`) | Default choice for moderate depth (< 10–15 levels) and frequent moves |
| **Materialized Path** | `path TEXT` (e.g. `'/1/4/19/'`) or Postgres `ltree` | Ancestors, full subtree (`LIKE '/1/4/%'` or `ltree` GiST), depth | Moving a subtree rewrites all descendant paths; no native FK on intermediate segments | Read-heavy taxonomies, categories, comments, breadcrumbs |
| **Closure Table** | Separate `node_paths(ancestor_id, descendant_id, depth)` | Instant ancestors, full subtree, exact depth, **and** supports DAGs with real FKs | `O(depth)` rows inserted per node; extra table to maintain on move | Complex permissions/org trees where both reads and structural integrity matter |
| **Nested Sets** | `(lft, rgt)` integers | Single-range subtree queries without recursion | Every insert/move locks and renumbers half the tree | Almost never on live OLTP; only static/read-only catalogs rebuilt offline |

**Rule of thumb:** start with **Adjacency List** + indexed `parent_id` + recursive CTE. Upgrade to **Materialized Path** (with `ltree` in Postgres) or **Closure Table** only when subtree reads are measured bottlenecks.

## 4. Temporality & Versioning

Distinguish **what was true in the business world** from **what the database knew and when**:
- **Effective-dated / Valid-time rows** (prices, tax rates, contracts, plans):
  - Store `valid_from` and `valid_to` (or Postgres `tstzrange` / `daterange` with half-open `[)` bounds: inclusive start, exclusive end — eliminates 1-second/1-day gap bugs).
  - Prevent overlapping effective windows with an `EXCLUDE USING gist (product_id WITH =, valid_period WITH &&)` constraint in PostgreSQL (requires `btree_gist`).
- **Snapshot vs live reference:** an invoice line must snapshot `unit_price_cents` and `tax_rate` at issue time — never join a historical invoice to the mutable current `products.price_cents`.
- **Row versioning / Slowly Changing Dimensions (SCD Type 2):** keep immutable versions `(entity_id, version_num, valid_from, valid_to, ...)` with a partial unique index `WHERE valid_to IS NULL` guaranteeing exactly one current version.
- **Bitemporal (valid time + system/recorded time):** use only when audits require answering *"what did we think the price for March was back in February, before the retroactive correction in April?"* — otherwise standard valid-time + append-only audit log is far simpler.

## 5. Polymorphism With Real Foreign Keys

Avoid untyped `(commentable_type, commentable_id)` when integrity matters — the DB cannot prevent dangling references or cascade deletes. Three FK-safe alternatives:

1. **Reverse junction tables (cleanest for M:N or attachments):** `post_comments(post_id FK, comment_id FK)` and `task_comments(task_id FK, comment_id FK)`. Every FK is real; zero nullable columns; easy to add new target types without altering `comments`.
2. **Exclusive arcs (good for 2–4 fixed parents):** `comments` has nullable `post_id FK`, `task_id FK` plus a strict constraint enforcing **exactly one** is non-null:
   ```sql
   CHECK (num_nonnulls(post_id, task_id) = 1)
   -- Portable SQL: CHECK ((post_id IS NOT NULL)::int + (task_id IS NOT NULL)::int = 1)
   ```
   Index each FK partially (`WHERE post_id IS NOT NULL`).
3. **Common supertype table:** create `commentables(id, kind)` referenced by both `posts(id FK)` / `tasks(id FK)` and `comments(commentable_id FK)`. Clean when many features share the same target hierarchy.

## 6. Table Inheritance (Subtypes)

When entities share core attributes and diverge on subtype-specific ones (e.g., `payments`: card vs PIX vs boleto):

| Strategy | Design | Pros | Cons | When to pick |
|---|---|---|---|---|
| **Single Table (STI)** | One table with `type` discriminator + nullable subtype columns + `CHECK` per type | Zero joins, simplest queries, fast | Sparse nulls if subtypes diverge heavily; must enforce per-type `NOT NULL` via `CHECK` | Few subtypes with mostly shared columns |
| **Class Table (CTI / Joined)** | Base table `payments(id, amount, ...)` + child tables `pix_payments(payment_id PK/FK, ...)` | Strict `NOT NULL` and FKs per subtype, zero sparse columns | Requires joins to assemble full subtype; enforce type match with composite FK `(id, type)` | Distinct subtype attributes and strong constraints (default for complex domains) |
| **Concrete Table** | Separate full tables with duplicated base columns | Fast per-subtype reads | Cross-subtype queries require `UNION ALL`; hard to reference from a single FK | Truly independent entities that rarely appear in the same list |

## 7. Aggregates & Consistency Boundaries

Group tightly coupled tables that share an invariant (e.g., `orders` + `order_items`, `journal_entries` + `journal_lines`) into one **aggregate** mutated inside one short transaction, locking the aggregate root (`SELECT ... FROM orders WHERE id = $1 FOR UPDATE`) before mutating children so concurrent writers cannot violate aggregate-level invariants (like "debit total equals credit total" or "line count <= cap").
