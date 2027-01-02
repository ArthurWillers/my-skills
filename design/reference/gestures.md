# Gesture-Driven UI (Pointer Events, Alpine & CSS)

Adapted from Emil Kowalski's `gestures` skill (MIT) for web Pointer Events, Alpine.js, Livewire, and pure CSS. A gesture is direct manipulation: while the pointer is down, the UI **is** the finger; the moment it lifts, physics finishes the motion.

## The Two Phases (Never Mix Them)

```
Pointer currently down?
├── Yes → TRACK phase: position maps 1:1 to pointer delta.
│         No easing, no duration, no CSS transition, no spring.
└── No  → RELEASE phase: smooth settle or dismiss.
          CSS transition (or velocity-seeded spring). Never @keyframes.
```

### Track Phase Rules
1. **1:1 means 1:1:** disable transitions while dragging (`[data-dragging] { transition: none; }`). Leaving a transition active during drag makes the element trail through syrup.
2. **Write `el.style.transform` directly on the dragged element** inside `pointermove`. Never write a CSS custom property on a parent container (inheritable variables force style recalc across every child — causes severe drag lag past ~20 items). Never trigger Livewire round-trips or reactive framework re-renders per `pointermove`.
3. **Pointer capture:** call `el.setPointerCapture(e.pointerId)` on `pointerdown` so fast pointer movement outside the box doesn't drop the drag.
4. **Rubber-banding at bounds:** dragging past a limit moves a fraction of pointer travel (`delta * 0.2` or damped resistance `max * Math.tanh(delta / max)`), never a hard wall stop.
5. **Prevent scroll conflict:** set `touch-action: pan-x` for vertical drags (bottom sheet) or `touch-action: pan-y` for horizontal swipes (toast/card dismiss). Mark interactive/scrollable children (`data-drag-ignore`) so buttons and horizontal scrollers inside a drawer don't hijack dragging.

### Release Phase Rules
1. **Dismiss on distance OR flick velocity:**
   - Distance threshold: `~40–50%` of travel.
   - Velocity threshold: fast flick (`> 500 px/s`) over a short distance **in the dismiss direction** (`Math.sign(velocity) === Math.sign(offset)`).
   - **Flick back wins over distance:** if the user dragged past 50% and flicked back toward home (`velocity < -200 px/s`), cancel and snap back.
   - **Resting finger = zero velocity:** compute velocity from the last non-zero `pointermove` delta; if more than `~50ms` elapsed since the last move before `pointerup`, treat velocity as `0` (don't average over a long window that hides reversals).
2. **`pointercancel` is NEVER a dismiss:** the browser fires `pointercancel` when it takes over (e.g., scrolling or OS gesture). Always snap cleanly back to rest and skip dismiss checks.
3. **Bounce belongs only on drag release:** throwing a sheet carries physical momentum (`bounce: 0.1–0.25`, inversely scaled with size); closing the exact same sheet via a close button gets **zero bounce**.
4. **Leave the viewport, not just the box:** dismissed cards/sheets must travel completely past the viewport edge so they never pop out mid-screen on wide displays.
5. **Fast snap-back:** rejected drags return briskly (`~200–250ms` `--ease-out` or crisp spring).

## Linked Values (Single Source of Truth)

Derive backdrop opacity and background scale directly from current drag progress (`progress = clamp(offset / travel, 0, 1)`) inside the same `pointermove` handler (`backdrop.style.opacity = String(1 - progress)`). Never run a separate timer/animation for the overlay — they will drift apart the instant a drag reverses.

## Interruptibility

- **Never use `@keyframes` on anything a gesture can touch.**
- When catching an element mid-transition on `pointerdown`, read its live visual position from `new DOMMatrix(getComputedStyle(el).transform).m42` (or `.m41`), freeze `transform` at that exact pixel, remove the transition, and continue dragging seamlessly from there.

## Sheets & Drawers Without JS Physics

- **Full-width edge sheet:** `transition: transform 500ms cubic-bezier(0.32, 0.72, 0, 1)` (steep start feels snappy, gentle spring-like settle).
- **Small floating drawer:** override to `200ms cubic-bezier(0.165, 0.84, 0.44, 1)` — 500ms feels sluggish on a floating box.
- Keep drawer open, height changes, and backdrop in the **same easing family** so it reads as one object.
- **Spatial consistency:** dismiss along the exact axis the element entered (slides up from bottom → swipes down to dismiss).

## Hold-to-Confirm (Asymmetric Timing)

- **Hold phase:** `linear` progress fill (e.g., `1.5–2s linear`) — time passes linearly; easing lies about remaining time.
- **Early release / cancel:** snappy `200ms var(--ease-out)` drain back to zero.
- **Timer, not `transitionend`:** fire the destructive action from a JS `setTimeout` started on `pointerdown` (not `transitionend`, which fires early if re-pressed while draining). Always reset fill from zero on press.
- **Slide-off cancels on touch:** because touch captures the pointer, `pointerleave` won't fire — check on `pointermove` that `(e.clientX, e.clientY)` stays within `el.getBoundingClientRect()`.

## Touch, Keyboard & Reduced Motion

- Every drag/swipe action **must have a button/keyboard equivalent** (WCAG 2.2 2.5.7 — see `accessibility.md`).
- Touch targets `≥ 44×44px` (expand via invisible `::before` hitbox if the visual handle is smaller).
- Under `prefers-reduced-motion: reduce`, keep 1:1 tracking (user-driven direct manipulation), remove bounce/momentum flings, and settle with a short opacity/position transition.
- **Verify on a real phone** over local IP — trackpads lie about touch, and 60Hz desktops hide roughness visible on 120Hz phones.
