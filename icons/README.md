# icons

Creates, matches, animates, audits, and ships original vector SVG icons plus app icons and favicons, following `DESIGN.md` or an explicit brief. Uses a dual engine from a single `icons.json` source: a static pure-SVG engine (zero JS, `currentColor`, standalone SVGs, Blade components, or `sprite.svg` via `<use>`) and an animated engine (static rest pose plus a ~3 KB damped-spring browser runtime gated by hover/pointer media queries and `prefers-reduced-motion`). Includes a 16/20/24px clarity audit (`--score`) and tree-shaken Blade/Livewire/sprite builds (`--used-in`). Never uses AI image generators (not even for drafts) and does not cover pixel-grid raster art.

Always disclose the animated-icon memory cost before enabling them and on delivery: each animated instance ships inline `<svg>`, `<g data-part>`, and JSON attrs alongside the shared ~3 KB runtime, uses WAAPI compositor layers while active, and adds heavier Livewire morph work than a static `<use>` sprite (2 DOM nodes, zero RAM/GPU cost). Keep animated icons to focal chrome (around 15 to 20 per page) and use static sprites for repeated table or list rows.

## Contents

- Core: [SKILL.md](SKILL.md), [ATTRIBUTION.md](ATTRIBUTION.md).
- References (`references/`): [workflow.md](references/workflow.md), [style-system.md](references/style-system.md), [animated-motion.md](references/animated-motion.md), [blade-livewire-architecture.md](references/blade-livewire-architecture.md), [audit-and-small-sizes.md](references/audit-and-small-sizes.md), [app-favicon.md](references/app-favicon.md).
- Scripts (`scripts/`): [scan_design_system.py](scripts/scan_design_system.py), [inventory.py](scripts/inventory.py), [validate.py](scripts/validate.py), [build.py](scripts/build.py), [hover.py](scripts/hover.py), [iconlib.py](scripts/iconlib.py), [icon-motion-runtime.js](scripts/icon-motion-runtime.js), [icon_tool.py](scripts/icon_tool.py), [render_icon.py](scripts/render_icon.py), [export_app_icon.py](scripts/export_app_icon.py).

## Usage

```bash
python3 -I scripts/validate.py icons.json --score --strict
python3 -I scripts/build.py icons.json --out ./dist --used-in ./resources/views
python3 -I scripts/hover.py icons.json --all --out-dir ./animated
```

## Related Skills

- [design](../design/README.md): `DESIGN.md`, motion rules, and the shared animation vocabulary.
- [pixelart](../pixelart/README.md): Deterministic pixel-grid raster icons and sprites.
- [lean](../lean/README.md): Baseline scope and verification discipline.
