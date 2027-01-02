# Craft Floor

Load immediately before any UI edit; build without announcing it. A pinned project `DESIGN.md`, token system, or brief overrides defaults here except explicit bans.

## Verify

Check these together in each batched verification pass (`references/browser-verification.md` or `scripts/design shot <page>`):

- **Contrast:** body/placeholder ≥4.5:1, large text & UI controls ≥3:1. On colored surfaces, tint secondary text from that hue or foreground; never flat gray.
- **Depth & elevation:** shadows carry offset and soft blur; zero-offset colored halos are decoration. Declare elevation once (border *or* shadow, not both heavy).
- **Spacing & radii:** tight groups, generous separation, more space above a heading than below it. **Symmetric padding** on cards/panels/buttons (no mismatched vertical/horizontal padding by accident) and **concentric corners** (`inner radius = outer radius − padding`) wherever a rounded element sits inside another.
- **Optical label alignment:** when a label sits above a rounded input/card, indent it slightly (`≈ radius / 3`) so the text left edge aligns optically with the inner visual start of the curve.
- **Type:** body measure 45–75ch, display max 6rem, tracking floor `-0.04em`, balanced headings (`text-wrap: balance`), `text-wrap: pretty` on body, clear scale/weight steps, `tabular-nums` on dynamic/aligned figures. Test real copy at every breakpoint and fix overflow (`min-width: 0`, `overflow-wrap: anywhere` where needed).
- **Forms:** use CSS **`:user-invalid` / `:user-valid`** so validation feedback appears only after the user interacts with a field, never on initial page load. Pair with accessible labels and `aria-describedby` (`references/accessibility.md`).
- **Motion:** obey the Frequency & Purpose Gates first (`references/motion-rules.md`: 100+/day & keyboard actions never animate). For tracked state/layout changes, morph is the default (`references/morph.md`); exact values only, never approximate curves; reduced-motion and `@media (hover: hover) and (pointer: fine)` ship with every animation.
- **Perceived performance:**
  - **Show the work:** surface real steps or arriving items instead of a silent frozen spinner — never fake progress or hold back ready results.
  - **Determinate progress:** whenever estimable, show real progress (percentage, items remaining, honest ETA); if not estimable, show what has already completed.
  - **Background tasks & blurred image sharpening:** long uploads/jobs keep the page usable with a persistent progress/cancel indicator; media loads from a blurred placeholder in reserved dimensions with zero layout shift.
- **Live consequence before confirm:** screens that configure, filter, grant permissions, or set limits preview the effect *while* choices are made (matching record count, monthly projection vs limit, affected users). Enable the submit button only when valid, with the disabled reason visible.
- **Icons:** follow the project's `DESIGN.md` or defer to `icons`. Default house style when none is pinned: **filled** (`bulk` for nav/buttons ≥18px, `duotone rounded` below ~18px where bulk clogs — thin outline is a tell unless pinned by brief). Never mix filled and outline on the same screen; glyph ≥18px in lists, ≥22px in nav; touch target ≥44×44px; active = filled + accent color, inactive = filled neutral.
- **States:** idle, focus (`:focus-visible`), hover, pressed (`:active`), changing, settled, cancelled, disabled, loading, error, empty (only those used), plus clean panel close returning focus to the trigger.
- **Browser surfaces:** theme text selection, caret, scrollbars, focus rings, underline offset, and tabular numerals from the palette.
- **Copy:** product's own language (see `humanizer-pt` / `humanizer` for voice); controls name their action; errors state problem and recovery. Ask before changing factual copy.

## Refuse

Category defaults to rewrite unless explicitly earned by the brief (items marked **ban** are never earned):

- Identical icon+heading+text card grids as page structure; nested cards.
- Hero-metric template (giant number + small label + sparkline + accent).
- Kicker or eyebrow above every heading (**ban**).
- Decorative section numbers (`01 / 02 / 03`) when sequence carries no information.
- Modals for tasks needing neither interruption nor protected focus.
- Gradient text (use weight or scale instead).
- **Liquid Glass on the web (ban):** never ship heavy refractive glassmorphism on web UI; only subtle, functional translucent scrims when the visual world earns it.
- One-sided colored stripe bars on rounded cards (use a full border, tint, or leading icon).
- Hard offset shadows (`4px 4px 0`) outside an explicitly neobrutalist visual world.
- Sparklines, progress rings, or decorative status dots standing in for real content.
- Monospace used as a "technical" costume rather than for code, data, or measurements.
- Unicode glyphs or emoji standing in for functional icons (use `icons`).
- Geometric masks cutting out organic photos without a real alpha matte.
- Loaded/hate/militarist symbols as ornament (**ban**).
- Unverified metrics, invented testimonials, or fake logos (**ban**).
- `transition: all`, `scale(0)` entrances, `ease-in` on UI, ungated `:hover` motion, or missing `prefers-reduced-motion` (**ban** — see `references/motion-rules.md`).

The floor holds mechanics, not direction. Project `DESIGN.md` and tokens always win on visual identity.
