# Animated Icon Motion Rules

All global motion rules live in `design` (`../design/references/motion-rules.md` and `../design/references/animation-vocabulary.md`). This reference covers icon-specific motion mechanics and the animated engine.

## Semantic Motion Law (Before Choosing Any Action)

- **Act out what the object actually does in real life:** a bell swings its clapper, a folder lifts its front flap, a trash lid tilts open, a lock shackle snaps, a checkmark draws itself, a download arrow drops and settles. Never slap generic `pulse` or `spin` onto unrelated icons.
- **Hover never previews a two-state toggle's click outcome:** hovering a muted speaker or eye-off icon must NOT draw or erase the slash; reserve state transitions for explicit clicks (`window.setIconState(svg, on)`).
- **Recognizable in motion and at rest:** both the rest pose and held hover pose must read unmistakably at 20–24px with zero awkward occlusion.
- **Avoid `scaleX` stroke thinning on flips/turns:** when flipping pages or rotating 3D-like meridians, rewrite path coordinates directly or swap layered front/back pieces across the zero-crossing so stroke thickness stays visually constant.

## Physics & Timing

- **Base duration:** `360–480ms` for expressive one-shot hover cues; `200–300ms` for crisp interruptible transitions (`open`).
- **Curves:**
  - Interruptible hold/return (`open`, release): `cubic-bezier(0.22, 1, 0.36, 1)` (ease-out, zero overshoot on leave).
  - Spring impulse (`bounce`, `shake`): damped physical spring `exp(-z * w * t) * sin(wd * t)` (`hz ≈ 1.8`, `z ≈ 0.42` for vertical bounce; `hz ≈ 2.4`, `z ≈ 0.35` for horizontal shake).
  - Damped oscillation (`swing`, `wiggle`): `A * (1 - p) * sin(k * pi * p)` (`k = 2.5–3.0`) so both start and end settle cleanly upright.
  - Self-draw (`draw`): normalize stroke length with `pathLength="1"` and animate `stroke-dashoffset: 1 → 0`.
- **Mid-flight interruption:** always retarget from the element's live computed transform (`fromT`) so leaving halfway through hover glides back to rest with zero snap or jump.
- **Smaller element = slightly livelier bounce** (clapper moves further than bell body; badge pops sharper than container).
- **Synchronized accent:** secondary sparkles/dots animate in the **last ~20%** of the primary timeline (optional `delay`), never competing at `t = 0`.
- **Attention loop (rare, opt-in via `data-icon-attention`):** wait **~2.5s** initially, repeat every **~6s**, and **stop permanently** on the first user interaction (hover, focus, or click). Only for primary unread/critical cues — never decorate a navbar with looping icons.

## Supported Engine Actions (`hover.py` & `icon-motion-runtime.js`)

| Action | Motion Behavior | Typical Use |
| --- | --- | --- |
| `open` | Interruptible hold to target `angle`, glides back on leave | Folder flap, trash lid, chevron, mail envelope |
| `swing` | Damped sine oscillation (`k = 2.5`) returning upright | Bell, hanging tag, pendulum |
| `wiggle` | Faster damped oscillation (`k = 3.0`) | Alert, phone, wiggle cue |
| `bounce` | Damped vertical spring impulse (`y`, default `-2`) | Download/upload arrow, pin drop, cart item |
| `shake` | Damped horizontal spring impulse (`x`, default `1.8`) | Locked padlock, error/denied state |
| `slide` | Spring vector nudge (`x`, `y`) returning to rest | Arrow forward, clapper shift, paper plane |
| `draw` | Stroke self-draw (`pathLength="1"`) | Checkmark, spark line, signature stroke |
| `pulse` | Subtle scale beat (`<= 1.18`) | Heart, live radar core |
| `spin` | Smooth 360° rotation (`ease-in-out`) | Sync, refresh, settings gear |
| `accent` | Late-timeline burst (last ~20% of duration) | Sparkles, notification dot, badge pop |

## Memory Cost & Mandatory User Disclosure

Animated icons are **not free**. Before generating or enabling animated icons on a page, **always state this trade-off explicitly to the user** so they can decide where motion is worth the footprint:

| Cost Layer | Static Sprite (`<use href="#...">`) | Animated Icon (Inline SVG + Runtime) |
| --- | --- | --- |
| **DOM nodes per instance** | 2 nodes (`<svg>` + `<use>`) | Inline `<svg>` + every `<g data-part>` + every shape + `data-icon-motion` JSON attribute |
| **JS & memory footprint** | 0 B JS, 0 listeners, 0 WAAPI objects | ~3 KB shared runtime (loaded once) + 4 document listeners + WAAPI `Animation` instances + `WeakSet` tracking per active icon |
| **GPU / compositor layers** | None | Each animating `<g data-part>` promotes/updates a compositor transform layer (especially costly if `data-icon-attention` loops or if many icons animate together) |
| **HTML payload (Livewire/SSR)** | Tiny reference per row | Full SVG markup repeated in every row/card, bloating HTML & Livewire morph diffs |

**Practical budget rule:**
- **Reserve animated icons for high-signal focal spots** (primary sidebar/nav, topbar actions, main CTAs, empty states — typically **≤ 15–20 animated instances per page**).
- **Never animate icons inside repeated table rows, long lists, or dense grids** (50–500 rows): use static `<use>` sprite references there (or `trigger="none"` static SVG) so DOM size, Livewire payload, and RAM/GPU stay flat.
- **Keep `data-icon-attention` loops to at most 1 per screen** (stops permanently on first interaction).

## Build-Time & Runtime Safeguards (Non-Negotiable)

- **Rest pose executes zero JS:** every icon ships pre-rendered in its crisp resting pose; JS only runs on pointer/focus events (or rare opt-in `data-icon-attention`).
- **Hover gating:** wrap hover triggers in `@media (hover: hover) and (pointer: fine)` (and mirror in JS) so touch taps never leave stuck hover states.
- **Reduced motion:** `@media (prefers-reduced-motion: reduce)` disables hover/loop motion and snaps two-state toggles immediately.
- **Small-size amplitude caps (16–24px):**
  - Moving parts per icon: **1–2 max** (keep the main anchor body stable).
  - `swing` / `wiggle` angle: **`<= 18°`**.
  - `slide` / `bounce` / `shake` displacement: **`<= 11%` of grid** (`<= 2.6` units on a 24-grid; `<= 1.7` on a 16-grid).
  - `pulse` scale: **`<= 1.18`**.
  - Never let animated parts clip outside the `viewBox` padding (`>= 1` unit margin on 16-grid, `>= 2` on 24-grid).
