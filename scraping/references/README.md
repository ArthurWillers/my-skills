# References

**Scope:** Quick lookup material: libraries, copy-paste patterns, architecture, skill-wide contracts (medallion architecture), anti-patterns, the self-critique discipline, and the final HTML report spec. Not narrative; just look up what you need.

## Core Files

| File | Contents |
|---|---|
| [`libraries.md`](libraries.md) | Full library catalogue: install, when to use, examples. `curl_cffi`/`primp`/`rnet`, `playwright`/`patchright`/`camoufox`/`nodriver`, `scrapling`/`crawl4ai`/`firecrawl`, `beautifulsoup4`, `lxml`, `pdfplumber`, etc. |
| [`ai-extraction.md`](ai-extraction.md) | LLM-driven & adaptive scraping: `crawl4ai`, `firecrawl`, `scrapling`, `ScrapeGraphAI`, `browser-use`; the roll-your-own markdown->LLM->schema pattern; when NOT to use AI. |
| [`scrapling.md`](scrapling.md) | Deep dive on Scrapling (~67k stars): fetcher-tiers->ladder mapping, adaptive selectors, `solve_cloudflare`, HTTP/3, spider (pause/resume, multi-session), CLI, MCP server. |
| [`common-patterns.md`](common-patterns.md) | Copy-paste working snippets for the most common needs (session setup, JSON paginated fetch, table parsing, fallback/mirror sources, fixture-fallback). |
| [`scraper-architecture.md`](scraper-architecture.md) | End-to-end scraper design, layout, and routing reference for larger extraction projects. |
| [`medallion-architecture.md`](medallion-architecture.md) | Bronze-first delivery contract. Defines bronze / silver / gold, when silver/gold are opt-in by user level, and minimum bronze schema. |
| [`anti-patterns.md`](anti-patterns.md) | "What NOT to do": bad/good code pairs covering process, stack choice, site-pattern gotchas, validation, hygiene. |
| [`self-critique.md`](self-critique.md) | Five-category checklist (Gaps / Unvalidated / Assumptions / Staleness / Recommendations) to run before declaring done. Calibrated per user level. |
| [`recon-report.md`](recon-report.md) | Final HTML deliverable spec: neutral monochrome report the agent generates at end of every scrape. Section structure, style rules, full boilerplate. |

## Chapter Folders

| Folder | Scope |
|---|---|
| [`approach/`](approach/README.md) | Intake flows gated by the user's experience level (Q1 first, then load the matching flow). |
| [`discovery/`](discovery/README.md) | Finding what to scrape and where the data lives before writing extraction code. |
| [`site-patterns/`](site-patterns/README.md) | Playbooks for recognizable site stacks (ASP.NET, GraphQL, SPAs, Next.js RSC, OData, Tableau, etc.). |
| [`networking/`](networking/README.md) | Transport layer: proxies, geo-targeting, and sticky sessions. |
| [`anti-bot/`](anti-bot/README.md) | HTTP/TLS protections, vendor matrix, fingerprinting, CAPTCHAs, rate limits, and ban diagnosis. |
| [`browser-automation/`](browser-automation/README.md) | Real browser fallback when HTTP alone is not enough (challenges, cookies, XHR capture). |
| [`parsing/`](parsing/README.md) | Turning raw responses into structured records (HTML, JSON, PDF, XLSX, HAR) and handling schema drift. |
| [`reliability/`](reliability/README.md) | Concurrency, crash resume, idempotent re-runs, retries, and progress monitoring. |
