# Attribution (database)

This skill merges earlier `banco`, `persistencia`, and `dados` skills. The conceptual modeling sections are original; the physical PostgreSQL, ORM, and migration material adapts work from five MIT-licensed repositories:

- **Supabase `agent-skills` (`supabase-postgres-best-practices`)** (MIT License, Copyright (c) 2026 Supabase), https://github.com/supabase/agent-skills
  Impact-ordered index layout, on-demand references, indexing patterns, performant RLS, `SKIP LOCKED`, cursor pagination, connection pooling, and monitoring.
- **PlanetScale `database-skills` (`postgres`)** (MIT License, Copyright (c) 2026 PlanetScale), https://github.com/planetscale/database-skills
  MVCC and `VACUUM` notes, physical storage layout, query patterns, and tuning advice.
- **Seth Hobson `wshobson/agents` (`postgresql-table-design`)** (MIT License, Copyright (c) 2024 Seth Hobson), https://github.com/wshobson/agents
  Physical PostgreSQL table design, types to avoid, `EXCLUDE` constraints, `JSONB`, partitioning, and workload trade-offs.
- **Affaan Mustafa `ECC` (`database-migrations`)** (MIT License, Copyright (c) 2026 Affaan Mustafa), https://github.com/affaan-m/ECC
  Forward-only migrations, expand-contract rollouts, concurrent index creation, and batched backfills.
- **GitHub `awesome-copilot` (`java-hibernate-jpa`)** (MIT License, Copyright GitHub, Inc.), https://github.com/github/awesome-copilot
  Problem, anti-pattern, and fix format adapted to generic ORM usage (N+1 queries, lazy loading, tiebreaker pagination, and locking).

## Classic References

Techniques rewritten from:
- *SQL Antipatterns* (Bill Karwin)
- *Designing Data-Intensive Applications* (Martin Kleppmann)
- *Use The Index, Luke* (Markus Winand)
- Codd's normal forms and official PostgreSQL, MySQL/MariaDB, and SQLite documentation.
