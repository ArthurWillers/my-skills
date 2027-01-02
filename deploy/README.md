# deploy

Covers reproducible, reversible self-hosted operations on a VPS or bare-metal server using containers or systemd. Light mode (default) uses the state decision tree, pre-deploy checklist, and Prove It Is Live checks for personal services; Complete mode loads the full runbook for third-party data, database migrations, new public exposure, or recovery drills. Does not cover cloud-vendor platform management, application security hardening, or schema migration design.

## Contents

- [SKILL.md](SKILL.md): State decision tree, pre-deploy checklist, rollback triggers, and live verification gates.
- [ATTRIBUTION.md](ATTRIBUTION.md): Sources and licensing notes.
- [references/self-hosted-runbook.md](references/self-hosted-runbook.md): Inventory, 3-2-1 backups with isolated restore drills, rollback rehearsal, resource caps, and zero-to-live recovery.

## Related Skills

- [security](../security/README.md): Secrets handling, auth/TLS hardening, firewall exposure, and supply chain checks.
- [database](../database/README.md): Expand-contract migrations, locks, and consistent dumps.
- [debug](../debug/README.md): Diagnosing services that fail to start, OOM kills, and port or permission errors.
- [lean](../lean/README.md): Baseline scope and verification discipline.
