---
name: icons
description: "Create, match, animate, audit, and ship original vector SVG icons (static & animated) plus app icons/favicons. Open multi-style engine (two-tone solid 16/24px default, 4-variant line 24px, layered 31x29) following DESIGN.md or brief, with damped-spring browser runtime, 16/20/24px clarity audit (--score), and tree-shaken Blade/Livewire/sprite output. Never uses image generators. Trigger for custom icons, icon sets, animated icons, favicons, app icons, replacing emojis, or auditing SVGs."
---

# Icons

Original vector icons hand-authored in SVG geometry, inspected at **16/20/24px**, and validated. **Never use AI image generators** (not even drafts). No bundled icon pack — every project gets a tailored set (or uses Heroicons). Assumes `lean`.

## Neighbors
- **Design & motion law:** `design` (`DESIGN.md`, [motion-rules.md](../design/references/motion-rules.md), single glossary [animation-vocabulary.md](../design/references/animation-vocabulary.md)).
- **Pixel-grid raster icons/sprites:** `pixelart`.

## Style Priority
1. Project `DESIGN.md` / scanned tokens (`scripts/scan_design_system.py`).
2. User's explicit brief.
3. Default: **two-tone solid / bulk** (primary ≤ 60% of ink), simplifying to **duotone rounded** below ~18px; **line (24×24, 4 variants)** or **layered rich (31×29)** when requested or matched.

## Two Engines (Shared `icons.json` + `icon-style.json`)
- **Static (pure SVG):** zero JS, `currentColor` + CSS tone vars → standalone SVGs, Blade components, `sprite.svg` (`<use>` = 2 DOM nodes, zero RAM/GPU cost).
- **Animated (inline SVG + ~3 KB browser JS):** static pre-rendered rest pose (zero JS at rest), shared cached `scripts/icon-motion-runtime.js`, `hover|parent|auto|none` triggers, build-time `@media (hover:hover) and (pointer:fine)` + `prefers-reduced-motion`.

## Reference Index (Load on Demand)

| Task | Load |
|---|---|
| New set / replace emojis (scan → style → 6–8 sample → set) | [references/workflow.md](references/workflow.md), [references/style-system.md](references/style-system.md) |
| Match single icon to existing set | [references/style-system.md](references/style-system.md), [references/audit-and-small-sizes.md](references/audit-and-small-sizes.md) |
| Animated motion, damped springs & memory budget | [references/animated-motion.md](references/animated-motion.md) |
| Laravel / Blade / Livewire tree-shaken delivery | [references/blade-livewire-architecture.md](references/blade-livewire-architecture.md) |
| SVG audit & 16/20/24px clarity (`--score`) | [references/audit-and-small-sizes.md](references/audit-and-small-sizes.md) |
| App icon / favicon / PWA export | [references/app-favicon.md](references/app-favicon.md) |

## Non-Negotiable Rules
- **Original paths only:** never copy paths from icon packs; third-party brand logos use official SVGs.
- **Prove on a sample first:** approve 6–8 stress-test icons next to real UI (light/dark, 16/20/24px) before drawing the full set.
- **16/20/24px sharpness (even animated):** primary tone alone identifies the icon at 16px; min feature ≥ 1.8 units (24-grid); tight hover amplitudes so motion never blurs or clips.
- **Accessibility:** decorative → `aria-hidden="true"`; standalone informative → `role="img"` + `<title>` (or parent `aria-label`).
- **Always disclose animated memory cost to the user:** before adding/enabling animated icons and on delivery, explicitly state the DOM/RAM/GPU trade-off vs. static `<use>` sprites (inline `<svg>` + `<g data-part>` + JSON attrs per instance, ~3 KB runtime, WAAPI + GPU compositor layers while active, heavier Livewire morphs) — keep animated icons to focal chrome (≤ 15–20/page) and use static `<use>` sprites for repeated table/list rows.
- **`validate.py` must pass** before showing or shipping.

## Scripts (Python stdlib + Browser Runtime JS)
- `scan_design_system.py` — extract tokens/theme/fonts/radius/existing icons (`file:line`).
- `inventory.py` — propose icon list from routes, menus, enums, emojis.
- `validate.py` — validate schema, live area, optical center, tone balance, 16/20/24px clarity, hover bounds (`--score`).
- `build.py` — emit `svg/`, `blade/`, `sprite.svg`, `icons.css`, `manifest.json`, `catalog.html` (`--hover`, `--used-in <views-dir>` tree-shaking).
- `hover.py` — standalone animated SVGs (`open`, `swing`, `wiggle`, `bounce`, `shake`, `slide`, `draw`, `pulse`, `spin`, `accent`).
- `icon-motion-runtime.js` — shared ~3 KB vanilla JS runtime (damped-spring WAAPI + two-state toggle).
- `icon_tool.py` / `render_icon.py` / `export_app_icon.py` — audit standalone SVGs, rasterize 512..16px, export favicons/PWA/stores.
