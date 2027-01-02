---
name: debug
description: "Systematic debugging for bugs, failing tests, regressions, flakes, slowness, and server/environment failures: tight red feedback loop before theorizing, backward root-cause tracing, condition-based waiting, regression tests at the right seam, and structured escalation. Trigger whenever something is broken, intermittent, failing, or slow without an obvious cause."
---

# Debug

Never patch symptoms. Build a tight failing loop first, trace the true root cause, fix once, and lock it with a regression test. Assumes `lean`.

## Neighbors
- **Slow SQL, lock waits, deadlocks, stale stats, N+1:** `database` ([queries-orm-and-performance.md](../database/references/queries-orm-and-performance.md), [transactions-and-concurrency.md](../database/references/transactions-and-concurrency.md)).
- **Service down, failed deploy, rollback, restore:** `deploy`.
- **Secret redaction:** replace tokens/passwords/auth headers with `<REDACTED>` in every log, command, or output (`security`).

## Modes & References
- **Light (default):** clear stack trace / known failure → reproduce, fix root cause, add regression test.
- **Complete:** unknown cause, flake, multi-component failure, or **2nd fix failed** → run full loop below + load references:
  - Server/container/logs/ports/permissions/disk/inodes/clock/version drift → [references/environment-and-server.md](references/environment-and-server.md)
  - Backward tracing, condition-based waiting (no `sleep`), `git bisect`, flake isolation → [references/techniques.md](references/techniques.md)

## Core Loop (In Order)
1. **Read the full error first:** stack trace, exit code, logs, plus recent `git diff`/config/env changes.
2. **Build a tight red loop BEFORE theorizing:** one fast deterministic command failing on the exact symptom and passing when fixed.
   - *Flakes:* amplify repro rate first (loop 100×, parallelize, add load).
   - *No red loop? Stop.* Report what you tried and ask for access, redacted logs/HAR, or instrumentation — never guess fixes blindly.
3. **Minimize the repro:** strip unrelated inputs/setup until every piece is load-bearing.
4. **Rank 3–5 falsifiable hypotheses:** *"If X causes it, changing Y changes the failure."* Test one variable at a time; revert failed probes.
5. **Trace backward to origin:** find where the bad value was *born* and compare against a working sibling path. Prefix temporary logs with `[DEBUG-<tag>]` for one-grep cleanup.
6. **Fix at root + regression test at the real seam:** watch it fail on old code, pass on fixed code, re-run the un-minimized loop. If no testable seam exists, state that gap.
7. **Close:** state root cause in 1 sentence (`file`, `function`, `why`) and strip all `[DEBUG-...]` logs.

## Hard Stops & Escalation
- **3 failed fixes = STOP:** question the design/architecture with the user before trying patch #4.
- **Escalating to a stronger model:** send a tight packet (never raw chat): (1) symptom + 1-line red repro & redacted output; (2) minimized `file:line`; (3) disproved hypotheses + evidence; (4) suspect invariant + exact open question.
