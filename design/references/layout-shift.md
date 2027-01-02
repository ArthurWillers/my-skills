# Layout Shift Prevention & Fixes (Zero-CLS)

Adapted from Emil Kowalski's `fix-layout-shift` skill (MIT), streamlined without a heavy video-recording harness. Fix the **cause** (make final dimensions known before content arrives) — never mask a jump by hiding, fading, or delaying content.

## Core Rules

1. **Expected movement ≠ shift.** Content moving immediately in direct response to a user action (opening an accordion) is feedback. Content moving when data arrives, a font swaps, a banner injects, or a validation message pushes a button is a **layout shift**.
2. **Fix the root cause in the shared component**, not per-page hacks.
3. **Check load AND post-interaction shifts** at mobile (`390px`) and desktop (`1440px`) with network throttling / cold cache (or inspect DevTools Performance → Layout Shifts track & Rendering → Layout Shift Regions).

## Cause → Fix Catalog

| Shift / Symptom | Root Cause | Root-Cause Fix |
|---|---|---|
| Page jumps when web fonts load | Fallback font has different x-height/width metrics | Self-host font + metric-matched fallback `@font-face` (`size-adjust`, `ascent-override`, `descent-override`) + `font-display: swap` |
| Images/avatars/cards push content down on load | Missing intrinsic dimensions | Explicit `width` & `height` attributes or CSS `aspect-ratio` + blurred placeholder in reserved box |
| Banner/alert pushes buttons down after load | Async top bar has no reserved slot | Reserve height if expected, or anchor non-blocking notices as overlay/toast without pushing interactive targets |
| Skeleton swaps to taller/shorter real content | Skeleton doesn't match final layout | Mirror exact columns, line-height, and height of real content (`audit.py` **E17**) |
| Button resizes when label switches (`Save` → `Saving…` / `Copied!`) | Intrinsic text width changes | Stack labels in `display: grid; grid-area: 1 / 1` (inactive `visibility: hidden` / `opacity: 0`) so widest label holds width |
| Numbers/timers/prices wiggle neighbors | Proportional digits | `font-variant-numeric: tabular-nums` |
| Bold/border on `:hover` shifts adjacent links/tabs | Font-weight or border adds width | Keep border width constant (`transparent` at rest) or use `outline`/background/color instead of bolding on hover |
| Form error text pushes submit button down right before click | Error container mounts from 0px | Reserve error line height or place inline/beside without shifting primary submit button mid-click |
| Page shifts sideways when modal/dialog locks scroll | Scrollbar disappears | `scrollbar-gutter: stable` on `html` |
| Dynamic/infinite list jumps reading position | Prepending items or unmeasured heights | `overflow-anchor: auto` and stable item heights |
| Viewport height jumps on mobile scroll | `100vh` vs retracting address bar | Use `100dvh` / `100svh` (`references/mobile-web.md`) |

## Reporting Format (When Auditing Shifts)

Rank by severity: **Mis-tap** (interactive control moves while tappable) → **Jump** (visible layout shift with no user action) → **Jitter** (repeated small width/height wiggle). For each cause, report `Severity | Where | What moved | Cause | Fix (file:line)` and state whether verified visually in browser or inferred from CSS.
