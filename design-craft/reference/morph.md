# Morph, Microinteractions & Measured Refinement

## Thesis

**Morph is the default, not decoration.** Every state change the user tracks must read as the same element transforming, never a hard cut. An element that stays on screen travels; it never teleports.

Applies to every mode — including **Operate**. There is no generic brake against motion in operational tools; **the only brake is function**: motion that communicates neither origin, destination, nor change gets cut.

## Morph Patterns

| Pattern | Behavior | Technique | When NOT to use |
|---|---|---|---|
| **Shared element** | Card becomes page, list item becomes detail panel, thumbnail becomes lightbox — same element interpolates position, size, and radius. | View Transitions API (`startViewTransition` + `view-transition-name`) or FLIP (`getBoundingClientRect` + WAAPI/motion lib). | Unrelated context switches (e.g., global nav to another section) or full workspace switch. |
| **Morphing filter** (`x.com/seanaiux/status/2135845652164649394`) | Removed rows collapse, survivors slide into place and can expand into richer cards as fewer remain; container animates height; clearing reverses along the same path. | FLIP on survivors + `grid-template-rows: 0fr → 1fr` (or measured height); keep anchor text still while extra detail fades. | Virtualized lists with thousands of rows where most nodes leave the viewport at once (animate counter + short fade). |
| **Sliding tab** | Active indicator glides between tabs instead of blinking. | Single indicator animated via `transform` (`translateX`/`scaleX` or `layoutId`/FLIP). | Tabs triggering a full page reload that unmounts the shell. |
| **Collapse on delete** | Deleted item shrinks in height and opacity, pulling neighbors smoothly, with **Undo**; never vanish instantaneously. | `opacity: 0` + `grid-template-rows: 1fr → 0fr` (or measured height/margin) before unmount. | Bulk deletion of dozens of items at once (collapse the block or short fade + counter update). |
| **Rolling numbers** | Changing values (filter, edit, calculation, live update) roll digits instead of swapping text dry. | `tabular-nums` digit columns rolling via `translateY` (Number Flow or per-digit reel); animate only changed digits. | Static landing-page metrics counting `0→N` on scroll (**B7** in `tells.md`), or updates >5/s. |
| **Staggered entrance** | List/grid items enter in a short top-down cascade, not one flat block. | 25–45 ms incremental delay per item with a total delay cap (~200–250 ms). | Routine re-renders, fast pagination, or repeated marketing section fade-ups (**B7**). |

## Rules

- **Watchable duration (250–450 ms by distance):** `250–300 ms` for short changes (tab, collapse, number); `300–450 ms` for larger travel or layout morph (up to `500 ms` for page morph). Ease-out settle (`cubic-bezier(0.16, 1, 0.3, 1)`), no bounce/elastic. Control flips first, content follows. **Right end state with instant jump is a bug.**
- **Verify at normal speed:** watch transitions in real time (or `motion-capture` in `animate.md`, normal + reduced). **Static screenshots and skipped frames never approve motion.**
- **Reduced motion:** `prefers-reduced-motion: reduce` uses a short fade (100–150 ms) or direct state/color swap without breaking the end state or erasing feedback. No exceptions.
- **Stability:** anchor text stays put during morph (only new detail fades); loading never resizes (`grid-area: 1 / 1`, inactive at `opacity: 0`, fixed width); morph never pushes a neighbor under the pointer; hover never moves the hovered element itself; morph never hides info that wasn't already reachable.

## Microinteractions

Patterns already covered above (shared element/expanding card, morphing filter, sliding tab, collapse on delete, rolling numbers, staggered entrance, no-resize loading) follow **Morph Patterns**.

| Microinteraction | Behavior | Duration / curve | When to use |
|---|---|---|---|
| **Submenu safe triangle** | Keep submenu open while pointer moves diagonally inside the triangle corridor toward it; switch items only when pointer stops or leaves. | Intent delay ~150–300 ms; open 150–200 ms `ease-out`. | Cascading menus, nested dropdowns, mega-menus. |
| **Hold to delete** | Holding fills the button until it triggers; releasing early cancels and drains fast. Modal-free confirmation (+ keyboard equivalent). | Fill ~2 s `linear`; release drain ~200 ms `ease-out`. | Frequent or compact destructive actions where a modal breaks flow. |
| **Concentric corners** | `inner radius = outer radius − padding` (shared center, uniform corner gap). | Static (or interpolated during morph). | Any rounded element nested inside another. |
| **Immediate press feedback** | Visible `:active` state (`scale(0.97–0.98)` or surface darken) confirming tap/click. | <100 ms (60–90 ms `ease-out`). | Every button, chip, clickable row, and tactile control. |
| **Layout-stable hover reveal** | Secondary actions fade in inside reserved or overlaid space without shifting text or row height (+ touch/keyboard equivalent). | 120–180 ms `ease-out` (no exit delay). | Table rows, dense lists, cards with secondary actions. |
| **Custom focus ring** | Intentional `:focus-visible` ring in theme color with consistent `outline-offset`, replacing browser default. | 100–150 ms `ease-out` (or instant). | Every focusable element. |
| **Content-matched skeleton** | Mirrors exact columns, proportions, and height of real content; crossfades with zero CLS. | Shimmer 1.4–1.8 s `linear` (static in reduced); swap 200–250 ms `ease-out`. | Async blocks, lists, tables, and cards. |
| **Non-intrusive toast** | Never steals focus (`aria-live="polite"`), pauses on hover/focus, auto-dismisses, includes **Undo** when reversible. | In 250–300 ms `ease-out`; out 180–220 ms `ease-in`; hold 4–6 s. | Action confirmations (never critical errors). |
| **Validate on blur** | Stay silent on first typing; validate `onBlur`, show specific error beside the field, revalidate live once user edits to fix. | Error entrance 180–220 ms `ease-out`. | Forms (signup, edit, checkout, settings). |
| **Actionable empty state** | Explains why it's empty and offers the next CTA (create/import/clear filter), never bare "No items". | Entrance 200–250 ms `ease-out`. | Empty tables, lists, inboxes, zero-result searches. |
| **Drag elevation & drop zone** | Dragged item lifts with shadow + `scale(1.02)`; drop zone shows a clear placeholder/line. | Pickup 150–200 ms `ease-out`; drop settle 250–300 ms `cubic-bezier(0.16, 1, 0.3, 1)`. | Reorderable lists, kanban boards, drag-and-drop upload. |
| **Origin-anchored zoom/expand** | `transform-origin` anchored to trigger or tap point, never screen center. | 250–350 ms `cubic-bezier(0.16, 1, 0.3, 1)` (exit ~200 ms). | Context menus, popovers, lightboxes, anchored previews. |

## Measured Refinement (Unslop)

Refine one section at a time in order: **color → spacing → icons**, logging computed numbers:
- Spacing signals grouping: label→field gap much tighter than between-group gap (ref. `8px` vs `32px`).
- Button horizontal padding = `2×` vertical padding.
