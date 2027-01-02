# AI Search / GEO & Crawler Control

Google's stated position: optimizing for generative search **is** solid SEO. There is no separate secret trick — `llms.txt`, artificial chunking, or rewriting "for AI" are not magic levers.

## What Actually Helps Citation
- Indexable, snippet-eligible page (no accidental `noindex`/block).
- Clear entity identity: consistent name/bio across site, GitHub, and profiles linked via `Person.sameAs`.
- Direct, self-contained answer passages with concrete facts, dates, and first-hand experience; scannable headings, lists, and tables.

## Per-Product AI Crawler Policies (`robots.txt`)
Do not lump all AI bots together — decide by category and document the choice with comments in `robots.txt`:
- **Model training** (e.g., `GPTBot`, `ClaudeBot`, `Google-Extended`): blocking opts out of training without removing search indexing.
- **AI Search indexing** (e.g., `OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`): blocking removes the site from that product's search results.
- **User-triggered fetch** (e.g., `ChatGPT-User`, `Claude-User`): blocking stops an assistant from reading the page when a user explicitly pastes your URL.

For a personal/project site wanting discovery, a sensible default is allowing search/user-fetch bots and choosing training opt-in/out deliberately. Verify current bot user-agents in provider docs before writing rules. Never promise AI Overview placement or invent citation percentages.
