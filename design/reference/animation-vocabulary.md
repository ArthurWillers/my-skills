# Animation Vocabulary (Reverse-Lookup Glossary)

Single authoritative motion glossary for the skill community (shared by `design` and referenced by `icons`). Adapted from Emil Kowalski's `animation-vocabulary` skill (MIT). Use when translating a vague motion sensation into the exact technical term or disambiguating close terms (*Clip-path* vs *Mask*, *Morph* vs *Crossfade* vs *Shared element transition*, *Number ticker* vs *Count-up*).

## Entrances & Exits
- **Fade in / Fade out** — Element appears or disappears by changing opacity.
- **Slide in** — Element enters by sliding in from off-screen (left, right, top, or bottom).
- **Scale in** — Element grows from smaller (`0.9–0.97`) to full size as it appears, often paired with a fade.
- **Pop in** — Element appears with a slight overshoot, like it bounces into place.
- **Reveal** — Content is uncovered gradually, often by animating a clip-path or mask.
- **Enter / Exit** — The animation an element plays when it's added to or removed from the screen.

## Sequencing & Timing
- **Keyframes** — Defined points in an animation (0%, 50%, 100%) that the browser fills the gaps between.
- **Interpolation / Tween** — Generating all the in-between frames between a start and end value, so motion is continuous.
- **Stagger** — Animate several items one after another with a small delay between each, creating a cascade.
- **Orchestration / Choreography** — Deliberately timing multiple animations so they feel like one coordinated motion.
- **Delay / Duration** — Time before an animation starts / how long it takes.
- **Fill mode** — Whether an element keeps its first or last frame's styles before start or after end (`forwards`, `backwards`, `both`).
- **Stepped animation** — An animation divided into discrete steps, like a countdown or frame-based sprite.

## Movement & Transforms
- **Translate / Scale / Rotate / Skew** — Move along X/Y, resize, spin around an anchor, or shear along an axis.
- **3D tilt / Flip / Perspective** — Rotate in 3D space (`rotateX` / `rotateY`); lower perspective exaggerates depth.
- **Transform origin** — The anchor point a scale or rotation grows or spins from.
- **Origin-aware animation** — An element animates out of its trigger (e.g., popover growing from the button that opened it rather than center).

## Transitions Between States
- **Crossfade** — One element fades out as another fades in, in the same spot.
- **Continuity transition** — Keeps the user oriented by visually connecting before and after (e.g., resizing the same surface).
- **Morph** — One shape smoothly turns into another shape (e.g., Dynamic Island).
- **Shared element transition** — An element travels and transforms from one position into another (thumbnail → full card).
- **Layout animation** — When an element's size or position changes, it animates smoothly to the new spot (FLIP / View Transitions).
- **Sliding tab indicator** — One highlight pill glides from the old tab to the new tab instead of disappearing and reappearing.
- **Accordion / Collapse** — A section smoothly expands and collapses its height to show or hide content.
- **Direction-aware transition** — Content slides one way going forward and the opposite way going back.

## Scroll & Navigation
- **Scroll reveal** — Elements fade or slide into place as they enter the viewport.
- **Scroll-driven animation** — Progress tied directly to scroll position (`animation-timeline: scroll()` / `view()`).
- **Parallax** — Background and foreground move at different speeds while scrolling.
- **Page / View transition** — Browser morphs between routes or DOM states, connecting shared elements (`startViewTransition`).

## Feedback & Interaction
- **Hover effect** — Visual change when a fine pointer moves over an element.
- **Press / Tap feedback** — Subtle scale-down (`0.97`) on `:active` so controls feel physical.
- **Hold to confirm** — Linear progress fill while holding a button; cancels fast on early release.
- **Drag / Drag to reorder** — Direct 1:1 pointer manipulation, often with release momentum or sibling reflow.
- **Swipe to dismiss** — Dragging an element off-screen along its entry axis to close it.
- **Rubber-banding** — Resistance and snap-back when dragging past a boundary.
- **Shake / Wiggle** — Quick side-to-side jitter signaling an error or rejected input.
- **Ripple** — Expanding circle from the tap point confirming contact.

## Easing & Springs
- **Easing** — Rate at which speed changes over an animation (`ease-out`: fast start, slow end — default for UI; `ease-in`: slow start — avoid on UI; `ease-in-out`: slow-fast-slow for on-screen moves; `linear`: constant speed for progress/holds/marquees).
- **Cubic-bezier / Asymmetric easing** — Custom timing curve; asymmetric acceleration/deceleration feels more alive.
- **Spring** — Physics-driven motion (`stiffness`/tension, `damping`/settling, `mass`/weight, `bounce`/overshoot).
- **Perceptual duration** — How long a spring looks finished even while micro-settling.
- **Momentum / Velocity** — Speed and direction carried across drag release or mid-flight interruption.
- **Interruptible animation** — Motion smoothly redirected mid-flight from its current visible position without jumping or restarting.

## Looping & Ambient Motion
- **Marquee / Loop / Alternate (yoyo) / Orbit / Pulse / Float / Idle animation** — Self-running repeating motion (must pause on interaction and stop under `prefers-reduced-motion: reduce`).

## Polish, Effects & Performance
- **Blur / Clip-path / Mask** — Softening/crossfade masking, hard geometric clipping, or soft gradient-edged revealing.
- **Line drawing** — SVG `stroke-dashoffset` tracing a path like an invisible pen.
- **Skeleton / Shimmer** — Content-matched placeholder with moving sheen while loading.
- **Number ticker vs Count-up** — Digits rolling vertically like an odometer vs digits incrementing in place (both require **tabular numbers** `tabular-nums` so widths never jitter).
- **Frame rate / Jank / Dropped frame / Compositing / `will-change` / Layout thrashing** — GPU-composited `transform`/`opacity` stay at 60–120fps; interleaving DOM layout reads (`getBoundingClientRect`) and style writes causes synchronous layout thrashing.
- **Principles:** *Purposeful animation*, *Anticipation*, *Follow-through*, *Squash & stretch*, *Perceived performance*, *Frequency of use*, *Spatial consistency*, *Hardware acceleration*, *Reduced motion*.
