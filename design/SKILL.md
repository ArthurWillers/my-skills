---
name: design
description: "Design, redesign, shape, critique, audit, polish, simplify, harden, animate, or improve frontend UI (sites, apps, dashboards, components, forms, mobile web/PWA, native). Covers Laws of UX, hierarchy, typography, color, motion/gestures/choreography, WCAG 2.2 AA, worst-case hardening, CLS fixes, AI-slop audit, multi-width browser verification, read-only headless UI adaptation, and DESIGN.md. Not for backend-only tasks."
argument-hint: "[shape|init|document|extract|critique|audit|polish|bolder|quieter|distill|harden|onboard|animate|colorize|typeset|layout|delight|overdrive|clarify|adapt|optimize|live|generate|motion|break-ui|learn-taste] [target]"
user-invocable: true
---

# Design

Visual and UX center: **Laws of UX**, WCAG 2.2 AA, and motion with judgment — **100% local** (`telemetry: off`). Assumes `lean`.

## Neighbors
- **SVG icons, favicons, app icons:** `icons` (obeys `DESIGN.md` + `design`'s motion/vocabulary).
- **Microcopy & prose voice:** `humanizer-pt` (pt-BR) / `humanizer` (EN) alongside `clarify`.
- **Uploads, XSS/HTML sanitization, form auth/CSRF:** `security`.
- **SEO, meta tags, CWV/image indexing:** `seo`.
- **Disposable UI mocks:** `prototyping` (design mode loads this skill).
- **Pixel art & sprites:** `pixelart`.

## Core Principles
- **Project `DESIGN.md`, tokens, and brief win:** never impose a house style or fork CSS tokens.
- **Finish end-to-end** (except user-supplied assets). **Refinement preserves; redesign replaces.**
- **Objective UX** (`references/laws-of-ux.md`: Fitts, Hick, Jakob, Miller, Doherty `<400ms`, Gestalt, Postel, Tesler, Von Restorff).
- **Verify rendered pages across real widths** (mobile, tablet, desktop) before done — `references/browser-verification.md` (browser MCP or `scripts/design shot <page>`).
- **Forms:** use CSS `:user-invalid` / `:user-valid` so errors appear only after interaction.
- **Glass:** never ship heavy Liquid Glass on web; only subtle functional translucency when earned.
- **Motion gate:** 100+/day and keyboard-initiated actions **never animate**. Exact curves/durations only; always ship `prefers-reduced-motion` + `@media (hover: hover) and (pointer: fine)`.

## Setup
1. Run `<skill-base-dir>/scripts/design context` once per session from project cwd (`--target <path>` if scoped). If unavailable, notify once and read `PRODUCT.md` + `DESIGN.md`.
2. Load only needed playbook(s) below. New surfaces / full redesigns: `references/new-work.md` (+ `new-work-world.md` or `new-work-comp.md`).
3. Read `references/craft-floor.md` before any UI edit (skip for pure planning).

## Surface Modes (Pick by Surface)
- **Persuade:** decide & act (landing, pricing).
- **Operate:** complete a task (apps, dashboards — `references/operate.md`).
- **Read:** understand (docs, articles).
- **Experience:** inside the artifact (portfolios, showcases).

## Reference Index (Load on Demand)

| Command / Topic | Reference |
|---|---|
| `shape` / `init` / `document` / `extract` | [shape.md](references/shape.md), [init.md](references/init.md), [document.md](references/document.md), [extract.md](references/extract.md) |
| `critique` / `audit` / `polish` | [critique.md](references/critique.md) (+ [critique-rubric.md](references/critique-rubric.md)), [audit.md](references/audit.md), [polish.md](references/polish.md) |
| `bolder` / `quieter` / `distill` / `delight` / `overdrive` | [bolder.md](references/bolder.md), [quieter.md](references/quieter.md), [distill.md](references/distill.md), [delight.md](references/delight.md), [overdrive.md](references/overdrive.md) |
| `harden` / `break-ui` / `layout-shift` | [harden.md](references/harden.md), [break-ui.md](references/break-ui.md), [layout-shift.md](references/layout-shift.md) |
| `animate` / `motion` / `gestures` / `choreograph` | [motion-rules.md](references/motion-rules.md), [morph.md](references/morph.md), [gestures.md](references/gestures.md), [choreograph.md](references/choreograph.md), [animate.md](references/animate.md) |
| `animation-vocabulary` (shared with `icons`) | [animation-vocabulary.md](references/animation-vocabulary.md) |
| `accessibility` (WCAG 2.2 AA, E50–E57) | [accessibility.md](references/accessibility.md) |
| `typeset` / `layout` / `colorize` / `clarify` / `onboard` / `adapt` / `optimize` | [typeset.md](references/typeset.md), [layout.md](references/layout.md), [colorize.md](references/colorize.md), [clarify.md](references/clarify.md), [onboard.md](references/onboard.md), [adapt.md](references/adapt.md), [optimize.md](references/optimize.md) |
| `mobile-web` (iOS safe areas/PWA, Android edge-to-edge) | [mobile-web.md](references/mobile-web.md), [mobile-web-ios.md](references/mobile-web-ios.md), [mobile-web-android.md](references/mobile-web-android.md) |
| `browser-verification` (multi-width render/measure/shots) | [browser-verification.md](references/browser-verification.md) |
| `headless-ui-sdk` (read `vercel-labs/ui` → rebuild in Livewire/Alpine; never install) | [headless-ui-sdk.md](references/headless-ui-sdk.md) |
| `learn-taste` (session fixes → rules + `Why` in `DESIGN.md`, propose & stop) | [learn-taste.md](references/learn-taste.md) |
| `laws-of-ux` / `tells` / `live` / `generate` / `doctor` / `hooks` | [laws-of-ux.md](references/laws-of-ux.md), [tells.md](references/tells.md), [live.md](references/live.md), [generate.md](references/generate.md), [doctor.md](references/doctor.md), [hooks.md](references/hooks.md) |

## Static Audit (`scripts/audit.py`)
AI tells A/B/C/E, WCAG E50–E57, Never-Ship motion E58–E61 on HTML/Blade/CSS/JSX/Vue/Svelte:
```bash
python3 -I <skill-base-dir>/scripts/audit.py <file-or-dir>
```
No args → read `references/routing.md` and show its menu (never auto-execute). Native mobile (`ios`/`android`) → `audit-native.md`, `adapt-native.md`, `ios.md`, `android.md`.
