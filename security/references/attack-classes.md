# Attack Classes Catalog

Load during focused security reviews, Diff Review, or Full Audit hunting waves. Select only the classes that match real trust boundaries found in the target. Adapted from `cloudflare/security-audit-skill` (MIT).

## 1. Injection & Interpreters
Trace untrusted input from every entry point (including stored second-order values, headers, keys, field names, and metadata) to every dangerous sink:
- **Queries:** SQL, NoSQL operator objects, ORM raw fragments, search/graph/analytics filters, dynamic identifiers (column/table/sort names require allowlists, not value escaping).
- **Commands & processes:** shell strings (`sh -c`, `shell=True`, `exec`, backticks) and **option injection** in argument vectors (missing `--` end-of-options marker).
- **Templates & markup:** server-side template injection (template text from input), XSS via raw helpers (`{!! !!}`, `|safe`, `dangerouslySetInnerHTML`, `v-html`), wrong context encoding (attribute/URL/JS/CSS), `javascript:` URLs.
- **Secondary sinks:** CSV/XLSX formula cells in exports, SMTP/header CRLF injection, log forging / terminal ANSI escape injection, regex/format-string injection, dynamic runtime resolution (reflection, autoload, dynamic `include`/`require`).

## 2. Access Control & Authorization
Do not merely check whether a permission check exists — verify it enforces the **right** rule on the **right** resource via the **right** mechanism:
- Authentication present, authorization absent (IDOR / BOLA).
- **Property-level read exposure:** serializers/projections/expanders returning whole models or protected fields.
- **Property-level write bypass:** mass assignment, nested attributes, field aliases, or import rows overriding restricted fields.
- **Multi-path & bulk bypass:** batch/bulk, export, import, legacy API versions, webhooks, or background jobs skipping per-item ownership/tenant checks.
- **Auth & session lifecycle:** weak password hashing/legacy fallback, session fixation, missing revocation on password reset/downgrade, recovery/invite enumeration, non-canonical identifier matching (case/Unicode), credentials leaked across cross-origin redirects or connection reuse.

## 3. Resource, File Handling & Outbound Requests (SSRF)
- **Path traversal & rooted paths:** `..`, symlinks, encoded separators, absolute/rooted paths discarding base path in `path.join`, caller-selected file targets without opaque IDs.
- **Uploads & archives:** extension/MIME-only checks, polyglots, storage inside executable webroot, `.htaccess`/`.user.ini` override, Zip Slip, decompression bombs, filename collision/header injection.
- **Destructive derived paths:** delete/move/overwrite without resolved allowlisted root + depth ≥ 1 + ownership verification, or TOCTOU race between check and use.
- **Unsafe deserialization & XML:** type-constructing decoders (`unserialize`, `pickle`, `Marshal`, unsafe YAML, `phar://`), signed client state with weak/known key, XXE / external DTD / XInclude / XSLT.
- **SSRF:** hostname regex instead of binary IP classification, missing IPv6/IPv4-mapped/link-local blocks, redirects bypassing initial check, DNS rebinding between resolve and connect, derived fetches in PDF/browser renderers, stored webhooks not re-checked on retry.

## 4. Cryptography, Secrets & Certificates
- Hardcoded secrets, secrets in logs/errors/URLs/client bundles/source maps, weak/predictable randomness (non-CSPRNG, modulo bias, forked RNG state).
- Obsolete algorithms (`md5`, `sha1`, `ecb`), caller-selectable algorithms, unauthenticated encryption, static IV/nonce reuse, missing cryptographic context binding (AAD/domain separation).
- Timing side-channels on secret/HMAC comparison, padding/decrypt error oracles, compressing secrets with attacker input.
- Signature verification mismatch: verifying bytes then re-parsing or fetching a different representation for execution.
- TLS misconfiguration: disabled cert/hostname validation, weak minimum TLS version, downgrade on opportunistic upgrade.

## 5. Business Logic & Abuse of Value
Standard scanners miss these; trace critical workflows end-to-end:
- **State machine violations:** skipping steps, reversing terminal states, replaying completed actions, partial failure without rollback.
- **Race conditions (TOCTOU):** non-atomic check-then-act enabling double-spend, double-redemption of coupons/credits, quota bypass, or duplicate first-run setup.
- **Numeric & money manipulation:** negative/zero quantities, float precision loss, overflow, client-trusted price/discount/tax instead of server recomputation from stored quote.
- **Payment & approval lifecycle:** unauthenticated/un-deduplicated payment webhooks, cumulative refunds exceeding captured amount, approvals not cryptographically bound to exact executed action/amount/requester.
- **Entitlement & time logic:** plan limits/downgrades not enforced server-side across all paths; boundary/timezone/clock-skew errors on expiry and rate windows.

## 6. Feature Abuse & Data Leakage
Legitimate features abused across trust boundaries:
- **Export/backup exfiltration:** low-privilege users exporting private, deleted, draft, or cross-tenant records.
- **Import/restore injection:** imports bypassing validation, ownership, or write permissions.
- **Search/filter/sort oracles:** probing existence or hidden field values via search counts, filter errors, or sort ordering.
- **Side-effect enumeration:** differing status, body, size, or timing on login, reset, invite, or registration.
- **Preview/cache/diagnostic leakage:** overly broad preview tokens, drafts exposed in sitemaps/feeds/search, CDN caching private responses, production source maps/profilers/debug endpoints left reachable.
- **Outbound abuse:** unbounded email/SMS/notification triggers used for harassment or spend exhaustion.

## 7. Absent & Uneven Controls (Start From What Should Be There)
Before reading an implementation, write down the controls the entry point **must** have, then verify each line:
- **Sibling comparison:** compare handlers/methods/endpoints doing similar work — did a newer or legacy sibling drop authz, validation, or rate limiting?
- **One option, every path:** verify security options (TLS, allowlists, timeouts, redirect limits, sandbox flags) survive clones/merges and reach retries, fallbacks, and streaming paths.
- **Check and use on the same form:** compare exact bytes/encoding/Unicode/case between validator/router/WAF and downstream parser/sink; reject unparseable or over-limit input instead of passing it through.
- **Failure paths (fail closed):** check every `catch`, timeout, empty config, missing env var, and mode flag (`APP_DEBUG`, `NODE_ENV`) — defaults and errors must deny, never allow.
- **State outliving its request:** module globals, caches, pooled DB connections, or async contexts carrying tenant/user state into the next request.
- **Pre-auth work limits:** body size, nesting depth, pagination caps, and failed-attempt limits enforced before expensive work or authentication.

## 8. Chained Boundaries, Supply Chain & AI
- **Cross-component & second-order gaps:** guarantee produced by component A weaker than assumption in component B; trusted headers (`X-Forwarded-*`, proxy auth) spoofable on direct/alternate paths; rollback/undelete skipping current ownership checks.
- **Supply chain & deployment:** retired/shadow API routes still reachable, sample/demo accounts in release builds, unpinned deps, unreviewed install scripts, CI pipeline reading untrusted PR configs.
- **AI / LLM / Agents:** see [ai-llm-security.md](ai-llm-security.md).
