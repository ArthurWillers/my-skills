# my-skills

Personal skills for coding agents. Each skill keeps a short `SKILL.md` router loaded by default and pulls deeper docs from `references/` only on demand. Every skill ships its own `README.md` and `ATTRIBUTION.md` and is written in English, except `humanizer-pt` for Brazilian Portuguese.

## Install

```bash
./install.sh
```

The script links every folder containing a `SKILL.md` into `~/.agents/skills/` (or `$SKILLS_DIR`), marks `design/scripts/design` executable, and removes stale symlinks from older or merged names (`design-craft`, `webscraping-expert`, `humanizer-pt-br`, `persistencia`, `dados`, `banco`, `enxuto`, `icones`, `prototipagem`, `seguranca`).

## Layout and Requirements

- **Structure:** `<skill>/README.md` (human overview), `<skill>/SKILL.md` (short router), `<skill>/ATTRIBUTION.md` (sources and licenses), `<skill>/references/` (on-demand guides), plus optional `scripts/` and `agents/`.
- **CLI scripts:** Python 3 across all skills (stdlib-only for `design`, `icons`, and `seo`; `pixelart` uses Pillow via `uv run --with pillow python3` when Pillow is not installed globally). JavaScript is kept strictly for browser runtimes (`icons/scripts/icon-motion-runtime.js` and `design/scripts/live-browser*.js`).
- **Community boundaries:** `lean` is the baseline assumed by every other skill; `security` cuts across `database`, `deploy`, `design`, and `scraping` (and is explicitly suspended in feature prototypes); every skill states what it does not cover and points to its neighbor.

## Skills (13)

- [`lean`](lean/SKILL.md): base engineering rules assumed by every other skill. Minimal scope, strong DRY, safe early abstraction, Chesterton's Fence, and the Rule of 500.
- [`security`](security/SKILL.md): light hardening mode by default (threat model, Always/Ask/Never rules, auth, SSRF, uploads, supply chain, LGPD, and AI/LLM risks) plus a full audit mode run only on explicit request.
- [`database`](database/SKILL.md): conceptual modeling, indexing, query and ORM performance, transactions and concurrency, zero-downtime migrations, CSV/spreadsheet import and deduplication, and PostgreSQL/MySQL/SQLite traps and extensions.
- [`design`](design/SKILL.md): UI craft, UX laws, WCAG 2.2 AA accessibility, motion and gesture rules, `:user-invalid`/`:user-valid` forms, multi-width browser checks, read-only headless UI adaptation, `scripts/audit.py`, helper agents (`design/agents/`), and local live preview (`scripts/design`).
- [`icons`](icons/SKILL.md): original vector SVG icons with a multi-style static engine and a damped-spring animated browser runtime, tree-shaken Blade/Livewire/sprite output, 16/20/24px clarity scoring, app icon and favicon exports, mandatory animated-icon memory disclosure, and no AI image generators.
- [`prototyping`](prototyping/SKILL.md): disposable prototypes with a written question first and a 3 to 5 line learning log before deletion. Covers local uncommitted feature branches and backend-free design mocks.
- [`debug`](debug/SKILL.md): reproduce before theorizing, trace backward to the root cause, wait on real conditions instead of sleeps, debug server and environment failures, and build structured escalation packets.
- [`deploy`](deploy/SKILL.md): self-hosted operations for VPS, containers, or bare metal. Includes a state decision tree, pinned deploys, live verification, rollback triggers, and 3-2-1 backups with isolated restore tests.
- [`scraping`](scraping/SKILL.md): web data extraction starting with the cheapest path (API, hidden XHR, TLS fingerprinting, browser bootstrap, headless listener, stealth browser), accessibility snapshots to cut token use, and raw bronze output. Keeps its core files and eight topic chapter folders under [`scraping/references/`](scraping/references/README.md).
- [`seo`](seo/SKILL.md): plain technical and on-page SEO for personal sites, blogs, and project pages, paired with `scripts/seo_scan.py`. Light mode by default, full scored audit on request.
- [`pixelart`](pixelart/SKILL.md): deterministic Python/Pillow pixel art (`pixelstudio.py`, `effects.py`, `pixelpipe.py`) and Aseprite MCP workflows. AI image generators are banned, even for rough drafts.
- [`humanizer`](humanizer/SKILL.md): English prose editing to strip AI writing habits without flattening the author's voice. Holds the shared structural patterns referenced by `humanizer-pt`.
- [`humanizer-pt`](humanizer-pt/SKILL.md): the same idea for Brazilian Portuguese prose and UI copy, paired with pt-BR patterns and plain-language rules.
