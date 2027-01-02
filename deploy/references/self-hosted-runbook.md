# Self-Hosted Operations Runbook (Complete Mode)

Load for Complete Mode: production services holding third-party data, new host setup, backup/restore drills, or recovery from zero.

## 1. Host Inventory (Keep Current)

Maintain one concise inventory per server (outside the app repo or in your ops vault):
- **Host:** provider/IP, OS/kernel, SSH access method, firewall rules (allowed inbound ports — typically `22`/tailscale + `80`/`443` only).
- **Services:** name, pinned image/release, reverse proxy domain + TLS issuer, internal port, CPU/memory limits, restart policy.
- **Persistent state:** exact volume/bind paths, owner UID:GID, backup schedule, backup destination, last **tested restore** date.
- **External dependencies:** DNS records, SMTP/email, object storage, monitoring/alert webhook.

## 2. Backup 3-2-1 & Isolated Restore Drill

- **3 copies, 2 media types, 1 off-site encrypted copy** (e.g., local nightly dump + encrypted off-site sync via `restic` / `borg` / `rclone` to separate provider/storage).
- **Consistent DB dumps only:**
  - PostgreSQL: `pg_dump -Fc` (or WAL/PITR via `pgBackRest` for high-change DBs).
  - MySQL/MariaDB: `mysqldump --single-transaction --routines --triggers`.
  - SQLite: `sqlite3 live.db ".backup '/backups/snap.db'"` (safe under WAL mode — never `cp live.db` while writers are active!).
- **Restore drill (quarterly or before major migrations):**
  1. Restore backup into an **isolated** container/temp DB (never onto live!).
  2. Verify table counts, latest timestamps, file checksums, and app boot against the restored copy.
  3. Record time-to-restore (RTO) and actual data age (RPO). Delete isolated test DB afterward.

## 3. Rollback Rehearsal & Migration Coordination

- Keep the previous container image tag/digest and previous config snapshot on disk.
- Rehearse the exact rollback command (`compose up -d` with prior tag / symlink swap + `systemctl reload`) on staging or during initial setup so it isn't tested for the first time during an outage.
- **When a deploy includes a migration (`database`):**
  - Forward-compatible expand migrations allow instant app rollback without touching the DB.
  - Destructive/contract migrations run **only in a later release** after the rollback window closes.

## 4. Exposure, Capacity & Observability

- **Exposure audit (`security`):** run `ss -tulpn` on the host; confirm DB (`5432`/`3306`), Redis (`6379`), and internal admin endpoints bind strictly to `127.0.0.1` or private Docker/Tailscale network — never `0.0.0.0` (remember Docker's `-p 5432:5432` bypasses `ufw` by default unless bound as `-p 127.0.0.1:5432:5432`!).
- **Capacity:** track disk usage (`df -h`), inode usage (`df -i`), DB growth rate, and RAM headroom. Configure Docker JSON log rotation (`max-size: "10m"`, `max-file: "3"`) or `journald` `SystemMaxUse`.
- **External health check:** use an outside ping/uptime check (from a separate machine/service) so a dead VPS actually triggers an alert on a channel you read.

## 5. Recovery From Zero (Checklist)

1. Provision fresh host + firewall + reverse proxy + secret store.
2. Pull pinned service definitions & images (from VCS + pinned digests).
3. Restore latest off-site encrypted backup (DB dump + persistent files) and verify integrity.
4. Start services with read/health checks first, switch DNS if IP changed, run **Prove It Is Live**.
5. Re-enable backups and external uptime alerts; record brief blameless postmortem.
