---
name: deploy
description: "Deploy and operate self-hosted services (VPS/own server, containers or systemd/bare-metal): pinned reproducible deploys, state decision tree, rollback triggers, 3-2-1 backups with isolated restore tests, Prove It Is Live verification, resource limits, logs, and actionable alerts. Trigger when deploying, updating, hardening ops, planning rollbacks/backups, or recovering a self-hosted service."
---

# Deploy (Self-Hosted Operations)

Reproducible, reversible self-hosted operations (containers or systemd/bare-metal), zero cloud-vendor bloat. Assumes `lean`.

## Neighbors
- **Secrets, auth/TLS hardening, firewall/exposure, signed supply chain:** `security`.
- **DB migrations, expand-contract rollout, locks/dumps:** `database` ([migrations-and-backfills.md](../database/references/migrations-and-backfills.md)).
- **Service won't start, OOM-killed, port/permission errors:** `debug` ([environment-and-server.md](../debug/references/environment-and-server.md)).

## Modes & References
- **Light (default):** state table + checklist below for personal services.
- **Complete (third-party data, DB migrations, new public exposure, or explicit request):** load [references/self-hosted-runbook.md](references/self-hosted-runbook.md) (inventory, 3-2-1 backup + isolated restore drill, rollback rehearsal, resource caps, zero-to-live recovery).

## State Decision Tree

| Current State | Sequence |
|---|---|
| **First deploy** | Pin version/digest → externalize volumes/state → minimal public surface (reverse proxy + TLS) → backup + restore test + log rotation + down-alert → deploy → Prove It Is Live |
| **Routine update** (no schema break) | Verify artifact/digest exists → retain previous version → deploy → Prove It Is Live (rollback immediately if unhealthy) |
| **Update + DB/file migration** | Verify expand-contract (`database`) → verified pre-migration backup → apply migration → deploy app → Prove It Is Live *(image rollback does NOT undo incompatible DDL)* |
| **Degraded / erroring post-deploy** | Roll back first if thresholds tripped → diagnose root cause in isolation (`debug`) |
| **Host loss / corrupted data** | Follow isolated restore & zero-to-live runbook ([references/self-hosted-runbook.md](references/self-hosted-runbook.md)) |

## Pre-Deploy Checklist
- [ ] **Pinned & reproducible:** exact image digest/tag or git release tag — never `:latest` or silent auto-updates on critical services.
- [ ] **Externalized state:** persistent data in named volumes or documented host paths with known owner/permissions.
- [ ] **Secrets isolated:** never in images, git, logs, or reports; inject via dedicated secret path, never casually synced `.env` (`security`).
- [ ] **Minimal public surface:** DB, cache, queues, admin panels stay on loopback/private network; only reverse proxy faces internet over TLS.
- [ ] **Config & artifact ready:** validate effective config (`compose config`/syntax) without printing secrets; confirm target artifact exists before stopping current version.
- [ ] **Backup & rollback ready:** backup affected state; retain previous release; write down exact rollback command.
- [ ] **Resource limits:** cap CPU/memory per service so a runaway process OOMs itself, not the DB or host.
- [ ] **Destructive guard:** `stop`, `recreate`, and `delete volume/data` are distinct — **deleting data/volumes always requires explicit confirmation**.

## Stage: Prove It Is Live (Mandatory)
`Container Up` / `systemd active` proves nothing. Pass all 5 before calling done:
1. **Public HTTPS:** expected `2xx` + valid TLS cert/chain.
2. **Core flow:** smoke-test primary read + safe write/health probe (including DB/cache).
3. **Clean logs:** watch live logs 1–2 min — zero new uncaught exceptions, crash loops, or permission errors.
4. **Data & workers:** workers/schedulers running, queues draining, state intact.
5. **Rollback window:** keep previous image/version retained until stable.

## Rollback Triggers (Act Immediately)
Roll back before debugging live if: error rate `> 2×` baseline or new 5xx on core routes; P95 latency `> 50%` worse or memory climbing to OOM; any data-integrity, auth, or security regression.

## Backups, Logs & Alerts Floor
- **Untested backup = no backup:** prove via **isolated restore** (never overwrite live data). DB backups = consistent dumps (`pg_dump`, `mysqldump --single-transaction`, SQLite `.backup`), never raw live DB directory copies.
- **Logs:** rotation/retention configured so disk/inodes never fill (`debug`); structured, zero secrets/PII.
- **Alerts:** actionable only — service down, backup failed, disk `> 85%`, TLS expiry `< 14d`. Silence noise.
