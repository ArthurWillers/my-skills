# my-skills

Personal skills for coding agents. Each skill keeps a short `SKILL.md` router always loaded and pulls detailed `references/` files only when needed. Everything is written in English except `humanizer-pt`, which targets Brazilian Portuguese.

## Install

```bash
./install.sh
```

The script links every folder containing a `SKILL.md` into `~/.agents/skills/` (or `$SKILLS_DIR`) and removes stale symlinks from older or merged names (`design-craft`, `webscraping-expert`, `humanizer-pt-br`, `persistencia`, `dados`, `banco`, `enxuto`, `icones`, `prototipagem`, `seguranca`).

## Skills (13)

- `lean`: base coding rules assumed by every other skill. Minimal scope, strong DRY, safe early abstraction, Chesterton's Fence, and the Rule of 500.
- `security`: light hardening mode by default (threat model, Always/Ask/Never rules, auth, SSRF, uploads, supply chain, LGPD, and AI/LLM risks) plus a heavier full audit mode run only on request.
- `database`: conceptual modeling, queries, ORM vs. raw SQL, concurrency, zero-downtime migrations, CSV/spreadsheet import and deduplication, and PostgreSQL/MySQL/SQLite traps and extensions.
- `design`: UI craft, UX laws, WCAG 2.2 AA accessibility, motion and gesture rules, `:user-invalid`/`:user-valid` forms, multi-width browser checks, a read-only headless UI reference, and `scripts/audit.py`.
- `icons`: original vector SVG icons with both a static engine and a lightweight animated browser runtime, tree-shaken Blade/Livewire/sprite output, 16/20/24px clarity checks, and app icon or favicon exports.
- `prototyping`: disposable prototypes with a written question first and a 3 to 5 line learning log before deletion. Covers local uncommitted feature branches and backend-free design mocks.
- `debug`: reproduce first, trace the root cause, wait on real conditions instead of sleeps, debug server and environment failures, and build clean escalation packets.
- `deploy`: self-hosted operations for VPS, containers, or bare metal. Includes a state decision tree, pinned deploys, live verification, rollback triggers, and 3-2-1 backups with isolated restore tests.
- `scraping`: web data extraction starting with the cheapest path (API, then XHR, then TLS fingerprinting, then browser), accessibility snapshots to cut token use, and raw bronze output.
- `seo`: plain technical and on-page SEO for personal sites, blogs, and project pages. Light mode by default, full scored audit on request.
- `pixelart`: deterministic Python/Pillow pixel art (`pixelstudio.py`, `effects.py`, `pixelpipe.py`) and Aseprite MCP workflows. AI image generators are banned, even for rough drafts.
- `humanizer`: English prose editing to strip AI writing habits without flattening the author's voice. Holds the shared structural patterns referenced by `humanizer-pt`.
- `humanizer-pt`: the same idea for Brazilian Portuguese prose and UI copy, paired with pt-BR-specific patterns and plain-language rules.
