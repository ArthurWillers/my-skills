# scraping

Web scraping and data extraction following a strict cheap-first escalation ladder: direct API, hidden XHR, TLS/HTTP2 impersonation, browser bootstrap, headless network listener, and stealth browser as a last resort. It favors structured payloads, accessibility snapshots over full-DOM dumps, and untouched bronze-first raw output. It does not cover frontend visual QA (use `design`) or cleaning and loading data into a database (use `database`).

## Contents

| File | Description |
| --- | --- |
| [SKILL.md](SKILL.md) | Intake rules, bronze-first output, escalation ladder, and closing checks |
| [ATTRIBUTION.md](ATTRIBUTION.md) | Sources and credits |
| [references/README.md](references/README.md) | Index of core lookup guides (libraries, medallion, Scrapling, self-critique, recon report) |
| [references/approach/README.md](references/approach/README.md) | Intake flows by user experience level |
| [references/discovery/README.md](references/discovery/README.md) | Hidden API discovery, HAR workflows, and link-graph traversal |
| [references/anti-bot/README.md](references/anti-bot/README.md) | Block diagnosis, vendor matrix, TLS clients, and stealth browsers |
| [references/browser-automation/README.md](references/browser-automation/README.md) | Network listeners, session handoff, and session caching |
| [references/networking/README.md](references/networking/README.md) | Proxies, geo-targeting, and sticky sessions |
| [references/parsing/README.md](references/parsing/README.md) | Structured data (`JSON-LD`, OG, microdata) and document extraction |
| [references/site-patterns/README.md](references/site-patterns/README.md) | Playbooks for Next.js RSC, GraphQL, OData, Tableau, ASP.NET, PX-Web, SDMX, SPAs, and CKAN |
| [references/reliability/README.md](references/reliability/README.md) | Concurrency, idempotent runs, crash resume, and live monitoring |

## Related Skills

- [design](../design/README.md) for visual UI QA and multi-width browser verification
- [security](../security/README.md) for treating scraped content as untrusted data, SSRF, and PII/LGPD
- [database](../database/README.md) for cleaning, deduplicating, and loading extracted data
- [lean](../lean/README.md) for shared engineering rules
