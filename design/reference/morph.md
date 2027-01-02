# Morph, Microinteractions & Measured Refinement

## Thesis

**Morph is the default for tracked state/layout changes** *that pass the Frequency & Purpose Gates in [motion-rules.md](motion-rules.md)* (100+/day and keyboard-triggered actions stay instant). When an element stays on screen and changes state, it travels rather than teleporting.

See also [motion-rules.md](motion-rules.md) (exact curves, Never Ship, review modes), [gestures.md](gestures.md) (drag/sheet physics), [choreograph.md](choreograph.md) (multi-element coordination), and [animation-vocabulary.md](animation-vocabulary.md) (shared motion glossary).

## Morph Patterns

| Pattern | Behavior | Technique | When NOT to use |
|---|---|---|---|
| **Shared element** | Card becomes page, list item becomes detail panel, thumbnail becomes lightbox — same element interpolates position, size, and radius. | View Transitions API (`startViewTransition` + `view-transition-name`) or FLIP (`getBoundingClientRect` + WAAPI/motion lib). | Unrelated context switches (e.g., global nav to another section) or full workspace switch. |
| **Morphing filter** (`x.com/seanaiux/status/2135845652164649394`) | Removed rows collapse, survivors slide into place and can expand into richer cards as fewer remain; container animates height; clearing reverses along the same path. | FLIP on survivors + `grid-template-rows: 0fr → 1fr` (or measured height); keep anchor text still while extra detail fades. | Virtualized lists with thousands of rows where most nodes leave the viewport at once (animate counter + short fade). |
| **Sliding tab** | Active indicator glides between tabs instead of blinking. | Single indicator animated via `transform` (`translateX`/`scaleX` or `layoutId`/FLIP). | Tabs triggering a full page reload that unmounts the shell. |
| **Collapse on delete** | Deleted item shrinks in height and opacity, pulling neighbors smoothly, with **Undo**; never vanish instantaneously. | `opacity: 0` + `grid-template-rows: 1fr → 0fr` (or measured height/margin) before unmount. | Bulk deletion of dozens of items at once (collapse the block or short fade + counter update). |
| **Rolling numbers** | Changing values (filter, edit, calculation, live update) roll digits instead of swapping text dry. | `tabular-nums` digit columns rolling via `translateY` inside a masked box (one progress value for both baselines); animate only changed digits. | Static landing-page metrics counting `0→N` on scroll (**B7** in `tells.md`), or updates >5/s. |
| **Staggered entrance** | List/grid items enter in a short top-down cascade, not one flat block. | 25–45 ms incremental delay per item (cap ~200–250 ms), or 45–85 ms between related structural layers. | Routine re-renders, fast pagination, or repeated marketing section fade-ups (**B7**). |

## Timing & Easing

Single source of truth for UI durations and curves across `design`. Adjust to distance and consequence, keeping tracked transitions watchable (**right end state with instant jump is a bug**).

| Role | Starting duration | Behavior |
|---|---:|---|
| Press response (`:active`) | `90–150 ms` | Small local compression or darken anchored at contact |
| Icon or color feedback | `160–240 ms` | Continuous interpolation, no flash |
| Label replacement / rolling text | `240–280 ms` | Old label rises as the new one enters below; button/card stay put |
| Hover highlight (row follower) | `200–320 ms` | Retarget smoothly from its present bounds |
| Interruptible / reversible control (toggle, drag, panel close, cancel) | `~250 ms` (spring, `bounce: 0` or CSS transition) | Preserves velocity and reverses cleanly (no dead stop/restart); keep bounce zero on routine UI |
| Perceptible morph (sliding tab, collapse, filter reflow, shared element) | `250–450 ms` | Core default (`250–300 ms` short, `300–450 ms` larger travel) |
| Tab / panel change (multi-layer) | `350–550 ms` | Shared anchor and restrained travel |
| Object unfolding / reassembly or full-view focal morph | `480–780 ms` | Preserve physical connections and edge alignment |
| Reading hold | `0.8–2.5 s` | Extend for decisions or long text (toasts hold `4–6 s`) |

- **Curves:** start with `cubic-bezier(0.22, 0.8, 0.2, 1)` for a confident settle (alongside `cubic-bezier(0.16, 1, 0.3, 1)` for fast-decelerating morph arrivals) and `cubic-bezier(0.4, 0, 0.2, 1)` for local replacements. Exit faster than entrance.
- **Overshoot & pacing:** overshoot stays rare and forbidden in routine UI (**E9** in `tells.md`). If motion feels rubbery, **remove the overshoot first**. If it feels slow, **cut dead time before speeding it up**. When overshoot is earned, apply it only to the **carrier/container — never to the text glyph**.
- **Rhythm & dashboards:** one main movement per beat; supporting motion only when it explains direction, contact, hierarchy, or completion. Let the result settle before the next action. In dashboards, **animate the filter/control before updating the chart** ("control flips first, content follows").

## Rules

- **Verify by watching, not screenshots:** watch transitions at normal speed in final size, without sound (`motion-capture` in `animate.md`, normal + reduced). Check **rest, contact, midpoint, settled, expanded, dismissed, and loop-boundary** frames. Overlap, accidental clipping, and visible resets are failures.
- **Reduced motion:** `prefers-reduced-motion: reduce` delivers a static readable view with manual navigation (short fade `100–150 ms` or direct state/color swap) without breaking the end state or erasing feedback. No exceptions.
- **Stability:** anchor text stays put during morph (only new detail fades); loading never resizes (`grid-area: 1 / 1`, inactive at `opacity: 0`, fixed width); morph never pushes a neighbor under the pointer; hover never moves the hovered element itself; morph never hides info that wasn't already reachable.

## Masked Rolling Labels & Numbers

- Measure both strings and clip to the label bounds including ascenders and descenders (give each line its own mask for multi-line copy).
- Reserve a stable width so the button, adjacent icon, card, and screen stay stationary.
- Drive both baselines from a **single progress value** (old rises out as new enters from below).
- For numbers, use `tabular-nums`, preserve separators and units, reserve the widest expected state of the primary value, and animate only changed digits. Do not roll supporting labels when only the value changes.

## Interaction States, Interruption & Mechanics

- **Complete states:** specify `idle`, `focus`, `hover`, `pressed`, `changing`, `settled`, `cancelled`, and `error` — only the states the surface actually uses. Every reachable panel has content and a clear exit.
- **Interruption & close:** an interrupted animation starts from the current visible state and cancels stale timers and callbacks; rapid repeat clicks never leave the UI stuck between panels. Closing a panel or picker is a first-class state: return focus to the trigger, avoid layout jump, avoid stray text selection, and never reopen on its own.
- **Activation & feedback:** pick one expressive response per activation — do not stack bounce, glow, ripple, and label roll on every button. Place feedback near the action, keep the original button width, show real success only after the operation succeeds, and offer **Undo** where appropriate.
- **Restrained UI sound (optional, opt-in):** if a product uses subtle audio feedback, keep it ultra-short, low-volume, off by default or muteable in one click, and never the sole indicator of state.
- **Hover highlight (row follower):** use a single rounded highlight that interpolates position and size from its current bounds, updating foreground contrast as it passes and restoring the selected row on leave.
- **Navigation continuity:** keep an anchor still (title, avatar, or selected item), reveal the destination from the control that caused it, and keep unrelated surfaces stable.

## Microinteractions

Patterns already covered above (shared element/expanding card, morphing filter, sliding tab, collapse on delete, rolling numbers, staggered entrance, no-resize loading) follow **Morph Patterns**.

| Microinteraction | Behavior | Duration / curve | When to use |
|---|---|---|---|
| **Submenu safe triangle** | Keep submenu open while pointer moves diagonally inside the triangle corridor toward it; switch items only when pointer stops or leaves. | Intent delay ~150–300 ms; open 150–200 ms `ease-out`. | Cascading menus, nested dropdowns, mega-menus. |
| **Hold to delete** | Holding fills the button until it triggers; releasing early cancels and drains fast. Modal-free confirmation (+ keyboard equivalent). | Fill ~2 s `linear`; release drain ~200 ms `ease-out`. | Frequent or compact destructive actions where a modal breaks flow. |
| **Concentric corners** | `inner radius = outer radius − padding` (shared center, uniform corner gap). | Static (or interpolated during morph). | Any rounded element nested inside another. |
| **Immediate press feedback** | Visible `:active` state (`scale(0.97–0.98)` or surface darken) confirming tap/click. | `90–150 ms` `ease-out` (anchored at contact). | Every button, chip, clickable row, and tactile control. |
| **Layout-stable hover reveal** | Secondary actions fade in inside reserved or overlaid space without shifting text or row height (+ touch/keyboard equivalent). | 120–180 ms `ease-out` (no exit delay). | Table rows, dense lists, cards with secondary actions. |
| **Custom focus ring** | Intentional `:focus-visible` ring in theme color with consistent `outline-offset`, replacing browser default. | 100–150 ms `ease-out` (or instant). | Every focusable element. |
| **Content-matched skeleton** | Mirrors exact columns, proportions, and height of real content; crossfades with zero CLS. | Shimmer 1.4–1.8 s `linear` (static in reduced); swap 200–250 ms `ease-out`. | Async blocks, lists, tables, and cards. |
| **Non-intrusive toast** | Never steals focus (`aria-live="polite"`), pauses on hover/focus, auto-dismisses, includes **Undo** when reversible. | In 250–300 ms `ease-out`; out 180–220 ms `ease-in`; hold 4–6 s. | Action confirmations (never critical errors). |
| **Validate on blur** | Stay silent on first typing; validate `onBlur`, show specific error beside the field, revalidate live once user edits to fix. | Error entrance 180–220 ms `ease-out`. | Forms (signup, edit, checkout, settings). |
| **Actionable empty state** | Explains why it's empty and offers the next CTA (create/import/clear filter), never bare "No items". | Entrance 200–250 ms `ease-out`. | Empty tables, lists, inboxes, zero-result searches. |
| **Drag elevation & drop zone** | Drag follows the pointer directly (pointer capture, clamped range, cancellation handling); item lifts with shadow + `scale(1.02)`; drop zone shows a clear placeholder/line. Easing runs **only on release**, plus a keyboard alternative. | Pickup 150–200 ms `ease-out`; drop settle 250–300 ms `cubic-bezier(0.22, 0.8, 0.2, 1)`. | Reorderable lists, kanban boards, drag-and-drop upload. |
| **Origin-anchored zoom/expand** | `transform-origin` anchored to trigger or tap point, never screen center. | 250–350 ms `cubic-bezier(0.16, 1, 0.3, 1)` (exit ~200 ms). | Context menus, popovers, lightboxes, anchored previews. |
| **Background task indicator** | Long upload/import/processing runs without locking the user on a waiting screen: persistent subtle indicator with real progress, inspect/cancel, and completion notice; source page stays immediately usable. | Indicator enters/exits with 180–220 ms fade; progress updates without stealing focus. | Uploads, imports, exports, batch jobs. |
| **Blurred placeholder sharpening** | Compact blurred preview of the actual image fills the reserved box immediately and crossfades to the crisp image on load — zero empty box, zero layout shift. | Crossfade 200–300 ms `ease-out` on load complete. | Photos, covers, gallery cards. |

## Measured Refinement (Unslop)

Refine one section at a time in order: **color → spacing → icons**, logging computed numbers. Starting values below are adjustable baselines for a compact card (`344–400 px` wide); an approved brief or reference always wins.

| Element | Starting range | Rule |
|---|---|---|
| Outer padding | `20–28 px` | Align header, content, and controls to shared edges |
| Related items | `6–12 px` | Keep label→field much tighter than between-group gap (ref. `8 px` vs `32 px`) |
| Sections | `16–28 px` | Use space before adding lines or nested panels |
| Supporting text | `13–15 px` | Legible at final size |
| Action & body text | `15–17 px` | Medium/semibold weight for actions; button horizontal padding = `2×` vertical padding |
| Title | `20–28 px` | Distinct role above metadata |
| Primary value | `34–48 px` | `tabular-nums`; reserve widest expected state |
| Avatar | `28–36 px` | Optical alignment with neighboring text |
| Icon (filled) | `≥18 px` lists / `≥22 px` nav | Follow filled-icon rule in `craft-floor.md` (never thin outline) |
| Touch target | `≥44×44 px` | Expand hit area without inflating the glyph |
