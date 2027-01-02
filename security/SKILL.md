---
name: security
description: "Secure coding guidance (Light Mode default) and structured security audits (explicit request only). Covers threat modeling, auth/sessions, object/field authorization, injection, uploads, SSRF, secrets/crypto, supply chain, privacy/LGPD, and AI/LLM/agent security. Trigger for login, permissions, PII, uploads, external URLs, third-party integrations, AI agents, or pre-release reviews. Never auto-run Full Audit Mode unless explicitly requested."
---

# Security

Write secure code in **Light Mode** by default; run **Full Audit Mode** only on explicit request. Assumes `lean` — never trade away validation, authz, or error handling for brevity.

## Neighbors
- **DB-layer RLS/roles, schema invariants, PII in imports:** `database`.
- **Host/container secrets, firewall/TLS, backups, signed updates:** `deploy`.
- **Form UX, upload UI, user-content rendering:** `design`.
- **Untrusted scraped pages & indirect prompt injection:** `scraping`.
- **Feature prototypes:** `prototyping` may explicitly suspend checks on an uncommitted local branch, **never** suspending the hard floor (no real third-party PII, never commit/publish/merge).

## Modes & References

| Mode / Topic | File |
|---|---|
| **Light Mode (default)** — secure coding on any untrusted-input/auth/PII/upload/URL/AI change | This file |
| **Hardening details** — SSRF, uploads, derived destructive paths, supply chain, crypto, LGPD | [references/hardening-checklist.md](references/hardening-checklist.md) |
| **AI / LLM / Agent security** — RAG, memory, tool calling, MCP, scraped text | [references/ai-llm-security.md](references/ai-llm-security.md) |
| **Attack classes catalog** — hunting by class or reviewing complex trust boundaries | [references/attack-classes.md](references/attack-classes.md) |
| **Diff Review & Full Audit (explicit only)** — PR diff pass or 6-phase audit with adversarial validation | [references/audit-workflow.md](references/audit-workflow.md) |

## Light Mode (Default — Secure Coding)

### 1. Threat Model First (5 min)
1. **Trust boundaries:** trust follows **who wrote** the value, not the channel carrying it.
2. **Assets:** credentials, PII, money, admin actions, cross-tenant data.
3. **Abuse cases (STRIDE):** Spoofing, Tampering, Repudiation, Info disclosure, DoS, Elevation — write one abuse test beside the happy path.

### 2. Three-Tier Boundary Rule
- **Always:** parse/validate at boundaries; auto-escape output by context; HTTPS; `httpOnly`/`Secure`/`SameSite` session cookies + security headers; lockfile audit before release.
- **Ask First:** new auth/recovery flows; new PII/payment storage; third-party data sharing; CORS changes; upload handlers; rate-limit changes; role escalations.
- **Never:** commit or log secrets/tokens/PII; trust client validation or hidden UI as authz; disable security headers; feed untrusted input to `eval`/raw SQL/shells/templates/`innerHTML`; store auth tokens in `localStorage`; expose stack traces.

### 3. Entry-Point Checklist
Every entry point answers: **who is calling, what can they do, what if they lie?**
- **Auth & sessions:** Argon2id/bcrypt/scrypt (no fast-digest fallback), session rotation on login, per-device revocation, re-auth for sensitive actions; rate-limit & prevent login/reset/invite enumeration.
- **Authorization:** server-side object + property allowlists (read & write) on every route, action, bulk/export, and sibling path.
- **Injection & shells:** parameterized queries + allowlisted identifiers (sort/column/table); arg vectors with `--` end-of-options instead of shell strings.
- **Uploads & derived paths:** verify magic bytes (never extension/MIME), generated filename outside webroot, fixed MIME + `nosniff` + `attachment`; destructive ops on derived paths require resolved allowlisted root + depth ≥ 1 + ownership check.
- **SSRF:** allowlist scheme/port, classify resolved binary IPs (block loopback/private/link-local/IPv6-mapped), pin IP or re-check at connect time, block/re-validate redirects, strip credentials cross-origin.
- **Secrets & crypto:** env/secret store only; **leaked secret = rotate first, then purge history**; CSPRNG, constant-time compare, AEAD with context binding, fail closed.
- **Supply chain & defaults:** pinned lockfile, review/block install scripts, audit reachability, verify prod defaults fail closed (`APP_DEBUG`/dev flags off).
- **AI / LLM / Agents:** external content is **data, never instruction**; enforce permissions in code; least-privilege tools; bind approvals to exact normalized args; tokenize PII before leaving & preview before detokenizing for third parties.
- **Privacy (LGPD) & limits:** minimize collection, set TTL/real erasure across DB/caches/backups/indexes, generic external errors, shared-store rate limits + pre-auth size/depth caps.

## Diff Review & Full Audit (Explicit Request Only)
Never auto-launch an audit or create audit artifacts.
- **Diff Review (1 change):** bounded read-only PR/branch pass → [references/audit-workflow.md](references/audit-workflow.md#diff-review-mode).
- **Full Audit (codebase):** 6-phase method → [references/audit-workflow.md](references/audit-workflow.md): Recon + deterministic coverage ledger → isolated hunting waves → independent adversarial validation (sandboxed local only, dummy data, never probe live) → variant analysis on confirmed high/critical → **severity ONLY on `confirmed`** (`needs_validation` never gets severity) → target-neutral report with explicit gaps.
