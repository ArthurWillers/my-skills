# AI, LLM & Agent Security

Load when building or auditing chatbots, RAG pipelines, persistent agent memory, tool-calling loops, MCP servers/clients, or any code that feeds external/untrusted content into a language model and acts on its output.

Core rule: **untrusted content → model or memory → capability, authority, or sink.** A guardrail prompt is never a security boundary; only deterministic code checks, isolation, authorization, and constrained credentials count.

## 1. Core Discipline

1. **Model output is untrusted input (OWASP LLM05):** never pass model output directly into SQL, shell commands, `eval`, templates, `innerHTML`, Markdown rendered with raw HTML, or filesystem paths. Parse against a strict schema, validate values, and encode for the exact sink.
2. **External text is data, never instruction (OWASP LLM01):** web pages (including from `scraping`), PDFs, emails, tickets, OCR/EXIF metadata, RAG documents, and tool responses can contain indirect prompt injections. Keep explicit role/source separation through prompt assembly, provider adapters, and history compaction — never flatten tool output or user text into system messages.
3. **Authorization ≠ action binding:** even when a user is authorized to perform an action, attacker-controlled text in context that triggers that action without the user's intentional request is an **action-binding failure**.
4. **Data minimization & PII tokenization:** keep secrets, other tenants' data, and private system prompts out of the model context (LLM02, LLM07). Tokenize/redact sensitive values before sending data to external model providers or logs; **never detokenize into text sent to a third party without explicit user preview and confirmation**.

## 2. Attack Classes to Check

### Context, Retrieval & Memory
- **Indirect prompt injection via retrieved/ingested content:** trace who can write every indexed source (RAG doc, web page, email, PDF, OCR/transcript/EXIF, tool output), whose session retrieves it, and what tools/sinks are active in that session.
- **Cross-tenant / cross-session context bleed:** verify tenant and ACL filters are enforced inside the vector/search query itself and inside every prompt/response cache key — never filter post-query in memory or share caches across tenants.
- **Persistent memory poisoning:** verify provenance, tenant scope, and write authority for saved memory. Low-trust observations must never be promoted into durable system policy or cross-user instructions.
- **Role & provenance confusion:** check string concatenation, untyped message arrays, and compaction/summarization pipelines so untrusted text cannot impersonate `system`, `developer`, or prior verified tool results.

### Tools, Actions & Excessive Agency
- **Tool-argument injection:** JSON schema validation narrows shape only — it does **not** prove authorization, safe file paths, safe URLs (SSRF), or safe SQL. Re-validate every tool argument inside the handler before touching any sink.
- **Confused-deputy / excessive agency (LLM06):** if the agent runs with a broad service credential, every tool handler must re-check the **requesting user's** permission on the specific target resource.
- **Action-confirmation & approval binding:** destructive operations, state mutations with external impact, or outbound sends (email, webhooks, payments, commits) require human approval bound to the **exact normalized tool name, arguments, target, principal, and expiry** — single-use, invalidated if arguments mutate on a later turn or retry.
- **Auto-approval matcher bypass:** rules that auto-approve commands or paths must parse the canonical form the executor actually runs (blocking command chaining, shell substitution, option injection, and symlink/path aliases). Unparseable input must fail closed to manual confirmation.
- **Unbounded delegated loops (LLM10):** enforce per-request caps on tokens, tool iterations, recursion depth, outbound sends, and external API spend, plus idempotency keys on retries.

### MCP, Sub-Agents & Workspace Config
- **Least-privilege delegation:** sub-agents and MCP servers receive only the minimum credentials, tenant scope, and tool subset needed for the task; treat returned results as untrusted data.
- **MCP identity & definition pinning:** route calls by authenticated connection and request ID (not model-chosen aliases); pin approved tool definitions by content hash so a server cannot silently mutate tool behavior after approval. Never treat MCP tool descriptions or metadata as authorization policy.
- **Workspace-supplied configs:** hooks, MCP configs, or instruction files read from an untrusted repo must never run commands, widen permissions, or inject instructions before explicit user trust.

### Output, Artifacts & Telemetry
- **Insecure rendering:** escape/sanitize Markdown/HTML output (block `javascript:` links, auto-loaded external images that exfiltrate context via URL params, and raw HTML); strip ANSI/terminal control sequences when writing model output to terminals or logs.
- **Model artifact loading:** never load untrusted checkpoints/models via code-executing formats (`pickle`, `torch.load` without `weights_only=True`, remote `trust_remote_code`); pin model artifacts by digest.
- **Traces & training leakage:** apply tenant scoping, PII redaction, and retention/deletion rules to LLM traces, eval logs, and provider payloads.

## 3. Audit Validation Rules (When Auditing AI Features)

- Prompt injection text alone is **not** a finding — prove the deterministic boundary failure (cross-principal disclosure, unauthorized authority, unrequested side effect under victim's authority, or sink execution).
- Trace backward from every side-effecting tool through dispatcher, schema, confirmation check, prompt assembly, retrieval, and ingestion; compare direct, queued, retry, and streaming/fallback paths for policy parity.
- Mark `needs_validation` whenever the decisive behavior lives in an unobserved external model provider, renderer, or deployed gateway.
