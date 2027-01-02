# security

Secure coding guidance and structured security audits covering threat modeling, auth/sessions, object and field authorization, injection, uploads, SSRF, secrets/crypto, supply chain, privacy/LGPD, and AI/LLM/agent security. By default it runs in Light Mode during everyday coding changes; Diff Review and the 6-phase Full Audit Mode only run when explicitly requested. It does not cover host/container operations or DB-layer role design directly (those live in `deploy` and `database`).

## Contents

| File | Description |
| --- | --- |
| [SKILL.md](SKILL.md) | Light Mode threat modeling, three-tier boundary rule, and entry-point checklist |
| [ATTRIBUTION.md](ATTRIBUTION.md) | Sources and credits |
| [references/hardening-checklist.md](references/hardening-checklist.md) | SSRF, uploads, derived destructive paths, supply chain, crypto, and LGPD details |
| [references/ai-llm-security.md](references/ai-llm-security.md) | RAG, memory, tool calling, MCP, and indirect prompt injection defenses |
| [references/attack-classes.md](references/attack-classes.md) | Catalog of attack classes for complex trust-boundary reviews |
| [references/audit-workflow.md](references/audit-workflow.md) | Explicit-only Diff Review and 6-phase Full Audit workflow |

## Related Skills

- [database](../database/README.md) for RLS/roles, schema invariants, and PII in imports
- [deploy](../deploy/README.md) for host/container secrets, TLS, firewalls, and backups
- [design](../design/README.md) for form UX, upload UI, and user-content rendering
- [scraping](../scraping/README.md) for handling untrusted scraped content safely
- [prototyping](../prototyping/README.md) for the security hard floor during local spikes
