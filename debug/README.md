# debug

Provides a systematic debugging loop for bugs, failing tests, regressions, flakes, slowness, and server or environment failures. Light mode (default) handles clear stack traces by reproducing, fixing the root cause, and adding a regression test; Complete mode runs the full loop with environment diagnostics and tracing techniques for unknown causes, flakes, multi-component failures, or after a second failed fix. Does not cover slow SQL internals, service rollbacks, or security policy design.

## Contents

- [SKILL.md](SKILL.md): Core debugging loop, hard stops, and escalation packet format.
- [ATTRIBUTION.md](ATTRIBUTION.md): Sources and licensing notes.
- [references/environment-and-server.md](references/environment-and-server.md): Container, log, port, permission, disk/inode, clock, and version-drift checks.
- [references/techniques.md](references/techniques.md): Backward root-cause tracing, condition-based waiting, `git bisect`, and flake isolation.

## Related Skills

- [database](../database/README.md): Slow queries, lock waits, deadlocks, stale stats, and N+1 issues.
- [deploy](../deploy/README.md): Service recovery, rollback triggers, and isolated restores.
- [security](../security/README.md): Secret redaction rules for logs, commands, and reports.
- [lean](../lean/README.md): Baseline scope and verification discipline.
