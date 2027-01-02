# Security Hardening Checklist & Patterns

Load on demand when implementing specific controls during Light Mode or verifying fixes.

## 1. Authentication, Sessions & Recovery

- **Password storage:** Argon2id (preferred), scrypt, or bcrypt (cost ≥ 12) with per-password random salt. Rehash automatically on login when parameters upgrade; keep zero legacy fast-digest (`md5`/`sha1`/`sha256`) fallback paths.
- **Session lifecycle:**
  - Generate session IDs with OS CSPRNG (≥ 128 bits of entropy).
  - Rotate session ID on login, privilege elevation, and password change (prevents session fixation).
  - Cookies: `HttpOnly; Secure; SameSite=Lax` (or `Strict`), explicit `Max-Age`/idle + absolute expiry. Never store auth tokens in `localStorage` or `sessionStorage`.
  - Support per-device revocation and global "log out all sessions" on password reset/compromise.
- **Step-up authentication:** require fresh password/MFA confirmation for email/password change, MFA removal, API key creation, billing/payout changes, and account deletion.
- **Account recovery & invites:** single-use, short-lived tokens hashed at rest (store `SHA-256(token)`, never plaintext). Bind tokens to the exact user and email address. Return identical HTTP status, response shape, and approximate timing whether an account exists or not.
- **Canonical identifiers:** normalize email/username case and Unicode form (NFKC/casefold) identically across registration, login, password reset, rate-limit keys, and cache keys so an attacker cannot bypass uniqueness or rate limits with case/Unicode variants.

## 2. Authorization & Data Isolation

- **Object-level access control (IDOR/BOLA):** resolve the record scoped by the authenticated principal/tenant inside the query (see `database`), or enforce a centralized policy immediately after fetch on **every** endpoint — including detail, update, delete, batch, export, import, preview, and webhook/job callbacks.
- **Property-level read & write control:**
  - **Write:** explicit allowlist of mutable fields per role and state (never bind raw request payloads into ORM models). Reject aliases or nested attributes that bypass the allowlist.
  - **Read:** explicit output serializer/DTO per role. Never dump full hydrated models or relations into API responses, HTML data attributes, emails, or error bodies.
- **Sibling & path parity:** list every way to reach a protected effect (web route, API v1/v2, Livewire/RPC action, batch endpoint, CLI/job, webhook). Verify every sibling enforces the same authentication, authorization, validation, and rate limit.
- **Request-scoped state hygiene:** never leak principal, tenant, headers, or session settings across requests in module globals, singletons, pooled DB connections, or warm workers. Clear context on every exit including exceptions.

## 3. Injection, Parsers & Serialization

- **SQL / NoSQL / Query builders:** parameterized queries always. For dynamic identifiers (sort column, direction, filter operator, table/field name), map through a closed server-side allowlist — value escaping does not protect identifiers. Reject caller-supplied query operator objects (`$gt`, `$where`) in document stores.
- **Command execution:** avoid shell invocation (`shell=True`, `sh -c`, `system`, backticks). Pass an argument vector directly, insert `--` (end-of-options) before any positional user value to block option injection (e.g., `--output=...`), and validate allowed flags/values strictly.
- **Templates & XSS:** keep auto-escaping enabled everywhere. Treat raw helpers (`{!! !!}`, `|safe`, `dangerouslySetInnerHTML`, `v-html`) as high-risk sinks requiring either static server-owned HTML or strict allowlist sanitization (e.g., DOMPurify/HTML Purifier). Never compile template strings from user input (SSTI). Match encoding to exact output context (HTML body, quoted attribute, JS JSON serialization, URL with `https:`/`http:`/`mailto:` allowlist blocking `javascript:`/`data:`).
- **Deserialization & XML:** never deserialize untrusted bytes with type-constructing decoders (`unserialize`, `pickle`, `Marshal.load`, unsafe `yaml.load`, Java `ObjectInputStream`, JSON type tags). Disable DTDs, external entities, and XInclude in XML parsers.
- **Formula / CSV injection in exports:** when exporting user data to CSV/XLSX, treat cells starting with `=`, `+`, `-`, `@`, tab, or CR (even after leading whitespace) as literal text — write string cells in native spreadsheet formats or prefix/quote safely for CSV.

## 4. File Uploads & Destructive Filesystem Operations

- **One file-type decision:** validate from decoded content (magic bytes or actual parser success), not filename extension or client `Content-Type`. Reject polyglots/ambiguous files.
- **Storage & serving:** store uploads outside any webroot or script-executable directory (never allow `.htaccess`, `.user.ini`, or `.php`/`.phtml` execution). Use a generated opaque filename on disk; keep the user display name only as escaped metadata. Serve downloads with fixed MIME type, `X-Content-Type-Options: nosniff`, and `Content-Disposition: attachment` (or from an isolated sandbox domain).
- **Archive extraction (Zip Slip & bombs):** reject entries with absolute paths, `..` traversal, symlinks, or device files; enforce uncompressed byte count, file count, and compression-ratio caps before writing.
- **Destructive operations on derived paths (delete/move/overwrite):** trust follows who wrote the path (form field, job payload, config, CLI arg). Require **all three** before executing:
  1. Resolve symlinks (`realpath`) and verify the target stays strictly under an **allowlisted root**.
  2. Verify the target is at least **one level below** that root (never delete the root itself).
  3. Verify **ownership evidence** before the operation (and watch for TOCTOU races). On refusal, log the rejected path and abort — never fall back to a broader default path.

## 5. SSRF & Outbound Requests

For any server-side fetch influenced by user input (webhooks, link previews, import-by-URL, PDF/image renderers, headless browsers):
1. Allowlist scheme (`https` only unless explicitly justified) and fixed port set (`443`/`80`); disable unused protocol handlers (`file://`, `gopher://`, `ftp://`).
2. Reject userinfo (`user@host`), ambiguous delimiters, and repeated encodings before parsing.
3. Resolve **all** `A` and `AAAA` DNS records and classify the **parsed binary IP** (not host string regex): block loopback (`127.0.0.0/8`, `::1`), private (`10/8`, `172.16/12`, `192.168/16`, `fc00::/7`), link-local & cloud metadata (`169.254.0.0/16`, `fe80::/10`), IPv4-mapped IPv6 (`::ffff:0:0/96`), multicast, and unspecified (`0.0.0.0`, `::`).
4. **Pin the approved IP** at connect time (or route through a filtering egress proxy) so DNS rebinding between check and connect cannot bypass the check.
5. Disable redirects or re-run the full validation on every redirect hop. Drop `Authorization`, `Cookie`, and client certs whenever scheme, host, or port changes.
6. Re-apply the policy on webhook retries/replays and on derived fetches inside renderers (images, stylesheets, iframes in PDF/browser generators).

## 6. Secrets, Cryptography & Insecure Defaults

- **Secrets management:** load from environment/secret manager; commit `.env.example` with placeholders only; gitignore real `.env*` and keys; scan staged diffs before commit. If a secret ever hits a remote repo or log, **rotate it first**, then purge history.
- **Cryptography rules:**
  - Use authenticated encryption (AES-GCM, ChaCha20-Poly1305) with unique nonces and AAD/context binding (key version, tenant, purpose) so ciphertext cannot be transplanted across contexts.
  - Constant-time comparison (`hash_equals`, `hmac.compare_digest`, `timingSafeEqual`) for signatures, MACs, and API tokens.
  - Verify tag/signature **before** decrypting, unpadding, or parsing; return uniform errors on failure. Never compress secrets together with attacker-controlled text before encryption.
  - Never roll custom crypto primitives or allow caller-selected algorithms (`alg: none`, `md5`, `sha1`, `ecb`).
- **Insecure defaults check:** audit every framework/library default you rely on — debug/dev flags (`APP_DEBUG`, `NODE_ENV`, `DEBUG`), CORS defaults, cookie defaults, XML parser defaults, template auto-escape, mass-assignment defaults, and error handlers. Every security decision must **fail closed** when config is missing, a dependency times out, or a check throws.

## 7. Dependencies & Supply Chain

1. **Authoritative boundary:** one committed lockfile per project boundary; pin package manager version; fail CI on lockfile drift.
2. **Install-script gate:** disable lifecycle/install scripts by default during install where supported; inspect before approving any package that executes scripts on install.
3. **New dependency review:** check license, active maintenance, release age, transitive footprint, and typosquatting before adding. Never add a dependency for a few lines of code (see `lean`).
4. **Audit triage:** run native lockfile audit (`composer audit`, `npm audit`, `pip-audit`, etc.) before release. Triage critical/high by **reachability** (production runtime vs build/test) and fix availability. Never blindly run `--force` major upgrades; test upgrades and document any deferral with rationale and review date.

## 8. Privacy & Data Lifecycle (LGPD / GDPR)

- **Classify fields on creation:** non-personal | PII (name, email, phone, IP, document) | sensitive (health, biometrics, financial credentials).
- **Minimization:** collect only against a stated purpose; strip PII from logs, traces, error trackers, and analytics.
- **Retention & real erasure:** set TTL up front. Account/data deletion must actually erase or irreversibly anonymize across primary DB, replicas/caches, search indexes, object storage, and export pipelines — not merely toggle `deleted_at` while leaving copies everywhere.
- **Data-subject rights:** design schema (see `database`) so a user's records can be located cleanly for export and deletion. Sending PII to an external API or LLM requires explicit purpose, minimization/tokenization, and consent/DPA.
