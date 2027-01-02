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
- **Objective UX** (`reference/laws-of-ux.md`: Fitts, Hick, Jakob, Miller, Doherty `<400ms`, Gestalt, Postel, Tesler, Von Restorff).
- **Verify rendered pages across real widths** (mobile, tablet, desktop) before done — `reference/browser-verification.md` (browser MCP or `scripts/design shot <page>`).
- **Forms:** use CSS `:user-invalid` / `:user-valid` so errors appear only after interaction.
- **Glass:** never ship heavy Liquid Glass on web; only subtle functional translucency when earned.
- **Motion gate:** 100+/day and keyboard-initiated actions **never animate**. Exact curves/durations only; always ship `prefers-reduced-motion` + `@media (hover: hover) and (pointer: fine)`.

## Setup
1. Run `<skill-base-dir>/scripts/design context` once per session from project cwd (`--target <path>` if scoped). If unavailable, notify once and read `PRODUCT.md` + `DESIGN.md`.
2. Load only needed playbook(s) below. New surfaces / full redesigns: `reference/new-work.md` (+ `new-work-world.md` or `new-work-comp.md`).
3. Read `reference/craft-floor.md` before any UI edit (skip for pure planning).

## Surface Modes (Pick by Surface)
- **Persuade:** decide & act (landing, pricing).
- **Operate:** complete a task (apps, dashboards — `reference/operate.md`).
- **Read:** understand (docs, articles).
- **Experience:** inside the artifact (portfolios, showcases).

## Reference Index (Load on Demand)

| Command / Topic | Reference |
|---|---|
| `shape` / `init` / `document` / `extract` | [shape.md](reference/shape.md), [init.md](reference/init.md), [document.md](reference/document.md), [extract.md](reference/extract.md) |
| `critique` / `audit` / `polish` | [critique.md](reference/critique.md) (+ [critique-rubric.md](reference/critique-rubric.md)), [audit.md](reference/audit.md), [polish.md](reference/polish.md) |
| `bolder` / `quieter` / `distill` / `delight` / `overdrive` | [bolder.md](reference/bolder.md), [quieter.md](reference/quieter.md), [distill.md](reference/distill.md), [delight.md](reference/delight.md), [overdrive.md](reference/overdrive.md) |
| `harden` / `break-ui` / `layout-shift` | [harden.md](reference/harden.md), [break-ui.md](reference/break-ui.md), [layout-shift.md](reference/layout-shift.md) |
| `animate` / `motion` / `gestures` / `choreograph` | [motion-rules.md](reference/motion-rules.md), [morph.md](reference/morph.md), [gestures.md](reference/gestures.md), [choreograph.md](reference/choreograph.md), [animate.md](reference/animate.md) |
| `animation-vocabulary` (shared with `icons`) | [animation-vocabulary.md](reference/animation-vocabulary.md) |
| `accessibility` (WCAG 2.2 AA, E50–E57) | [accessibility.md](reference/accessibility.md) |
| `typeset` / `layout` / `colorize` / `clarify` / `onboard` / `adapt` / `optimize` | [typeset.md](reference/typeset.md), [layout.md](reference/layout.md), [colorize.md](reference/colorize.md), [clarify.md](reference/clarify.md), [onboard.md](reference/onboard.md), [adapt.md](reference/adapt.md), [optimize.md](reference/optimize.md) |
| `mobile-web` (iOS safe areas/PWA, Android edge-to-edge) | [mobile-web.md](reference/mobile-web.md), [mobile-web-ios.md](reference/mobile-web-ios.md), [mobile-web-android.md](reference/mobile-web-android.md) |
| `browser-verification` (multi-width render/measure/shots) | [browser-verification.md](reference/browser-verification.md) |
| `headless-ui-sdk` (read `vercel-labs/ui` → rebuild in Livewire/Alpine; never install) | [headless-ui-sdk.md](reference/headless-ui-sdk.md) |
| `learn-taste` (session fixes → rules + `Why` in `DESIGN.md`, propose & stop) | [learn-taste.md](reference/learn-taste.md) |
| `laws-of-ux` / `tells` / `live` / `generate` / `doctor` / `hooks` | [laws-of-ux.md](reference/laws-of-ux.md), [tells.md](reference/tells.md), [live.md](reference/live.md), [generate.md](reference/generate.md), [doctor.md](reference/doctor.md), [hooks.md](reference/hooks.md) |

## Static Audit (`scripts/audit.py`)
AI tells A/B/C/E, WCAG E50–E57, Never-Ship motion E58–E61 on HTML/Blade/CSS/JSX/Vue/Svelte:
```bash
python3 -I <skill-base-dir>/scripts/audit.py <file-or-dir>
```
No args → read `reference/routing.md` and show its menu (never auto-execute). Native mobile (`ios`/`android`) → `audit.native.md`, `adapt.native.md`, `ios.md`, `android.md`.
