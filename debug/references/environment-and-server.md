# Environment & Server Debugging

Load when the bug lives outside application logic — or when "it works locally and fails on the server." Check in order from highest signal to lowest; redact secrets (`<REDACTED>`) in all outputs. Pair with `deploy` when recovery or rollback is needed.

## 1. Logs & Crash Evidence
- **Systemd / services:** `journalctl -u <service> -n 100 --no-pager` (or `--since "15 min ago"`).
- **Containers:** `docker logs --tail 200 <container>` and `docker inspect <container> --format '{{.State.Status}} exit={{.State.ExitCode}} oom={{.State.OOMKilled}} error={{.State.Error}}'`.
- **Kernel / OOM kills:** `dmesg -T | grep -iE 'oom|killed process|segfault'` — silent `exit 137` almost always means OOM killer (check container memory limit in `deploy`).

## 2. Processes, Ports & Network
- **Is it listening on the right interface?** `ss -tulpn` — binding `127.0.0.1` instead of `0.0.0.0` (or vice versa inside a container) breaks reverse proxy forwarding.
- **Port already in use / zombie process:** `ss -tulpn | grep :<port>` / `ps aux | grep <name>`.
- **Proxy, DNS & TLS chain:** test upstream directly on loopback (`curl -i http://127.0.0.1:<port>/health`), then through the reverse proxy (`curl -Iv https://<host>/health`). Check DNS (`dig +short <host>`), certificate expiry/chain (`openssl s_client -connect <host>:443 -servername <host> </dev/null 2>/dev/null | openssl x509 -noout -dates -subject`), and forwarded headers (`X-Forwarded-Proto`/`Host`).

## 3. Disk, Inodes & File Permissions
- **Disk full AND inode exhaustion:** check **both** `df -h` and `df -i` (100% inodes from session/cache/log files looks identical to "No space left on device" even with 40GB free!).
- **Ownership & permissions:** verify the actual runtime UID/GID (`ps -eo user,group,pid,cmd`), volume mount permissions (`ls -ld <dir>`), writable storage/cache directories, and read-only mount flags (`mount | grep <path>`).

## 4. Clock, Timezone & TLS/Auth Skew
- **Clock drift breaks JWTs, TOTP, OAuth, S3 signatures, and TLS:** check `timedatectl` (NTP synchronized?) and compare host vs container time (`date -u`) and database `SELECT now();`.
- **Timezone mismatch:** check `TZ` env var vs app config vs DB session timezone (`database`).

## 5. Version, Config & Environment Drift
- Compare **exact** runtime versions (`php -v`, `node -v`, `python3 --version`), installed extensions, and committed lockfiles vs deployed container image digest.
- Check effective loaded config (never guess `.env` took effect — verify cached config like Laravel `config:cache`, container env injection, or systemd `EnvironmentFile`).
- Check file descriptors / ulimits (`ulimit -n`) and connection pool saturation when failures appear only under load.
