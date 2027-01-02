# Motion Rules, Gates & Review Modes

Adapted from Emil Kowalski's design engineering skills (MIT) for CSS, Alpine, and Livewire (React Native, Swift, Sonner-specific APIs, and React library lists omitted). Pairs with [morph.md](morph.md), [gestures.md](gestures.md), [choreograph.md](choreograph.md), and [animation-vocabulary.md](animation-vocabulary.md).

Two failure modes — the first is worse:
1. **Animating something that should not animate.** Zero lines of motion code is often the right outcome.
2. **Animating the right thing with wrong ingredients:** `ease-in` on entrance, `scale(0)`, keyframes on interruptible UI, or sluggish durations.

## Hard Rules

1. **Run the Build Sequence in order.** Steps 1–2 gate everything before touching a curve.
2. **No approximated values.** Every curve and duration comes from existing project tokens or the tables below — never invent a random `cubic-bezier(...)`.
3. **Extend existing tokens; never fork a parallel motion system.**
4. **`prefers-reduced-motion` and `@media (hover: hover) and (pointer: fine)` ship with every animation**, never as a follow-up.
5. **Cheapest tool that works.** Never load a JS animation library for a CSS transition.

---

## The Build Sequence

### 1. Frequency Gate — Should this animate at all?

| Frequency | Decision |
|---|---|
| **100+ times/day** (keyboard shortcuts, command palette toggle, quick filters) | **No animation. Ever.** Stop here. |
| **Tens of times/day** (hover states, list navigation, dropdowns) | Near-imperceptible only: fast and subtle, or instant |
| **Occasional** (modals, drawers, toasts, disclosures) | Standard purposeful animation |
| **Rare / first-time** (onboarding, completion, celebration) | Delight budget lives here |

**Keyboard-initiated actions are a hard disqualifier.** If an action fails this gate, say so plainly and offer an instant state change or static affordance.

### 2. Purpose Gate — Name the reason in one phrase

Allowed purposes: **Feedback** · **Spatial consistency** · **State indication** · **Preventing a jarring teleport** · **Explanation** (marketing/onboarding only) · **Delight** (rare/first-time tier only).
- Cannot name one? Do not animate.
- Data the user is actively reading or acting on must not move for decoration.

### 3. Tool Ladder — Stop at the first tool that fits

1. **CSS `transition`:** hover, press, color, Alpine/Livewire class or attribute toggles.
2. **CSS `@starting-style`:** mount entrance transitions without extra JS state.
3. **CSS `@keyframes`:** predetermined, non-interruptible motion that must stay smooth on the compositor under page load.
4. **WAAPI (`element.animate()`):** programmatic control with compositor performance, zero dependencies.
5. **JS physics / spring engine:** drag with momentum, gesture-driven interruptible springs (only when CSS/WAAPI cannot carry velocity).

### 4. Exact Curves & Durations (No Approximations)

```css
/* Define these in the project's token stylesheet if not already present */
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);       /* strong ease-out for UI entrances/exits */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);   /* strong ease-in-out for on-screen movement */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);    /* full-width edge sheet curve */
--ease-morph: cubic-bezier(0.22, 0.8, 0.2, 1);    /* tracked layout/element morph settle */
```

- **Easing decision order:** entering/exiting → `var(--ease-out)` · moving/morphing already on screen → `var(--ease-in-out)` or `var(--ease-morph)` · hover/color → `ease` · constant progress/marquee/hold-to-confirm → `linear` · **Never `ease-in` on UI** (starts slow right when the user is watching).
- **Durations (product UI stays ≤ 300ms except documented morph/sheet/toast exceptions):**

| Element | Duration | Notes |
|---|---|---|
| Button press (`:active`) | `100–160 ms` | `scale(0.97)` anchored at contact |
| Tooltips, small popovers | `125–200 ms` | `transform-origin` at trigger |
| Dropdowns, selects, menus | `150–250 ms` | Origin-aware, no stagger on items |
| Modals, drawers, sheets | `200–500 ms` | Floating drawer ~200ms; full edge sheet 500ms `--ease-drawer` |
| Toasts | `200–250 ms` (frequent) / `400 ms ease` (occasional) | CSS transition, never keyframes |
| Interruptible control (toggle, cancel, panel close) | `~250 ms` (spring `bounce: 0` or CSS transition) | Retargets from current visible position |
| Exits | Slightly faster than entrance (`250ms` in → `200ms` out) | Exit along the same axis it entered |

### 5. Properties, Interruption & Hiding Closed Elements

- Animate **`transform` and `opacity`** only (exceptions: `clip-path`, measured accordion `height`/`grid-template-rows`, short `blur(<20px)` crossfade mask).
- **Never `scale(0)`** — start at `scale(0.9–0.97)` + `opacity: 0`.
- **Never drive child transforms from a CSS variable on a parent** (recalculates styles on every child).
- **Closed mounted elements:** pair `opacity: 0` with `visibility: hidden` (transition `visibility` discreetly at exit end) so hidden panels cannot be clicked or tabbed into (`pointer-events: none` alone leaves them in tab order).
- **Reduced motion & hover gating:**
  ```css
  @media (hover: hover) and (pointer: fine) {
    .btn:hover { transform: translateY(-1px); }
  }
  @media (prefers-reduced-motion: reduce) {
    .popover { transition: opacity 150ms ease; transform: none; }
    .ambient-loop { animation: none; }
  }
  ```

---

## Never Ship (Final Self-Check)

| Never | Instead | Mechanical Check |
|---|---|---|
| `transition: all` or propertyless `transition: 200ms ease` | Name exact properties (`transform`, `opacity`) | `audit.py` **E58** |
| `transform: scale(0)` entrance | `scale(0.95)` + `opacity: 0` | `audit.py` **E59** |
| `ease-in` on a UI element | `var(--ease-out)` | `audit.py` **E60** |
| Animation on keyboard shortcut or 100+/day action | Instant state change | Manual gate |
| UI duration > 300ms without documented morph/sheet reason | `150–250 ms` | `audit.py` **E48** |
| `transform-origin: center` on trigger-anchored popover | Anchor origin to trigger side/corner (modals exempt) | Manual |
| `@keyframes` on toasts, toggles, or rapidly-triggered UI | CSS `transition` (retargets mid-flight) | Manual |
| Animating `width`/`height`/`top`/`left`/`margin`/`padding` | `transform` / `opacity` (accordion height exempt) | Manual |
| Ungated `:hover` transform/motion | `@media (hover: hover) and (pointer: fine)` | `audit.py` **E61** |
| Missing `prefers-reduced-motion` | Short opacity fallback; stop infinite decorative loops | Manual |
| Pressable button with no `:active` feedback | `scale(0.97)` at `100–160ms` | Manual |
| Uniform stagger (`i * 100ms`) or staggering menu rows | Non-uniform shrinking stagger (30–80ms) or no stagger | Manual |

---

## Motion Review Subcommands (Existing Code)

Always declare which mode is running and strictly obey the **Edits code?** column. Full-app cleanup order: `remove` → `audit` → `find` → `interrupt` → `performance`.

| Mode | Question answered | Edits code? | Output / Action |
|---|---|---|---|
| `motion review` | Is the motion in this diff/component shippable? | **No** | Table (`Before | After | Why`) + `Approve` or `Block` |
| `motion audit` | Across the app, which motion defects matter most? | **No (plan only)** | Prioritized plan grouped by root cause & tokens |
| `motion find` | What genuinely needs motion and lacks it? | **No** | Ranked list passing Frequency + Purpose gates |
| `motion remove` | What animates and should stop? | **Yes (subtract only)** | Remove motion failing gates; never add or retune |
| `motion interrupt` | What jumps, restarts, or ignores clicks mid-flight? | **Yes** | Replace keyframes with transitions/retargetable state, cancel stale timers |
| `motion performance` | Why does motion stutter or drop frames? | **Only if asked** | Diagnose layout/paint/parent-var/blur causes |

---

## One-Screen Performance Cheatsheet

| Problem | Solution |
|---|---|
| Animation stutters / drops frames | Animate `transform`/`opacity` only, not `width`/`top`/`left` |
| Long list scrolls slowly | Virtualize or paginate — render only visible rows |
| Blur causes jank | Keep animated `filter: blur()` under `20px` and off large scrollable areas |
| Random unintended properties animate | Replace `transition: all` with explicit property list |
| JS drag/scroll janks every frame | Write `el.style.transform` directly — never reactive framework state or parent CSS vars |
| 1px shift right as animation begins | Add `will-change: transform` *only* on the specific element exhibiting the shift |
