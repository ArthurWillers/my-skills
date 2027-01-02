# Style System & Drawing Craft

## Open Style Resolution

Resolve icon style in strict priority order:
1. **Project `DESIGN.md` / scanned tokens:** follow exact weight, radius, tone count, and palette already pinned by the project.
2. **User's brief:** follow explicit style, stroke/fill, and mood requested on the spot.
3. **House default (when neither is pinned):**
   - **Bulk two-tone (≥ 18px — navigation, buttons, cards):** solid two-tone filled shapes on a `24×24` or `16×16` grid with crisp internal accents, soft rounded corners, and zero thin outlines.
   - **Duotone rounded (< 18px — dense tables, inline badges):** simpler solid two-tone shapes on a `16×16` grid where internal bulk detail would close up and turn muddy.
   - **Line (only when requested or pinned by `DESIGN.md`):** `24×24` grid with stroke matched to text weight, producing up to 4 coherent variants (`outline`, `line-duo`, `fill`, `solid-tint`) from one geometry source.
   - **Layered rich (24–96px marketing/hero surfaces):** back piece + white content + front piece, outside-only masked outline, derived accent gradients, subtle drop shadow + top inner glow.

## Multi-Style Grid, Keyline & Formula Matrix

### 1. Two-Tone Solid (16×16 or 24×24 UI default)
- **16×16 grid** (active `1..15`, center `8, 8`):
  - Keylines: circle `Ø14`, square `13×13`, landscape `14×12`, wide `14×11`, portrait `12×14`, tall `10×14`, flat `14×8`.
  - Stroke/bar constants: primary stroke `1.5`, fine detail `1.25`, inter-part gap mask `W = 1.0`.
- **24×24 grid** (active `2..22`, live `20×20`, center `12, 12`):
  - Keylines: circle `Ø20`, square `18×18`, landscape `20×16`, portrait `16×20`.
- **Two-tone hierarchy:**
  - **Secondary tone (body / container):** softer fill (`currentColor` at ~35–42% opacity or 40% tint of primary — never flat grey).
  - **Primary tone (semantic core / accent):** high contrast (`currentColor`), **≤ 60% of total ink area**. **Test:** hide the secondary tone — the primary tone alone must still identify the icon at 16px.
- **Outer corner radius:** `≈ 0.24 × shortSide` (clamped cleanly to quarter-grid steps).
- **Overlapping separate parts:** cut a crisp `1.0`-unit mask gap (`gap`) out of the underlying layer rather than letting tones bleed together.

### 2. Line System (24×24 grid, 4 variants from 1 source)
- **Active area:** `1..23`, center `12, 12`. Keylines: circle `Ø22`, square `20×20` (`r = 5`), landscape `22×18`, portrait `18×22`.
- **Stroke-to-text-weight mapping:**
  - Light (`300`) → `1.5` (renders cleanly at 1px on 16px displays)
  - Regular (`400`) → `2.0` (both stroke edges land on whole pixels at 24px)
  - Medium (`500`) → `2.25`
  - Bold (`600+`) → `2.5` (ceiling before internal counters close)
- **Parametric spacing formulas** (as a function of stroke `s`):
  - Clear band / notch gap: `gap(s) = 0.5 * s + 0.75` (`0.25 * s + 0.75` in crisp/sharp styles)
  - Separation between independent parts: `clear(s) = 1.5` when `s <= 2.0`, else `1.25`
  - Inner detail clearance inside host shell: `counter(s) = clear(s) + 0.5`
  - Solid dot radius: `dot(s) = 0.8 * s`
- **4 coherent variants from one drawing:**
  1. `outline`: single `currentColor` stroke.
  2. `line-duo`: secondary/inner parts at `~42%` tint rendered behind dark strokes, masking far-half stroke overlap so anti-aliasing never bleeds.
  3. `fill`: closed shells filled solid; inner detail knocks out cleanly via `<mask>` (open knockouts preserve at least `1.5 * s` depth / `1 * s` rim).
  4. `solid-tint`: dark strokes over a `~20%` tinted solid underlayer.
- **Corner smoothing & style axis (`round → neutral → crisp → sharp`):**
  - Smooth rounded corners with G2-style cubic transitions (no abrupt tangent kink into straight segments).
  - At `s = 2`, align horizontal and vertical straight segments to whole-pixel edges (`|edge - round(edge)| < 0.02`).

### 3. Layered Rich Icons (31×29 canvas, 24–96px hero/marketing)
- **Grid & keylines:** `viewBox="0 -2 31 29"`, center `(15.5, 12.5)`. Circle `Ø23`, square `20.6×20.6`, landscape `23×18.4`, portrait `18.4×23`.
- **Outside-only outline via `<mask>`:** stroke path at `stroke-width="2"`, mask out the interior with an exact black copy of the path so only the outer `1` unit paints cleanly without shrinking inner radii.
- **Single-accent color derivation:** derive back gradient, front gradient, outline, deep mark, and shadow tint mathematically from one base accent by preserving relative luminance offsets (never hand-pick clashing hues).
- **Bottom thickness band (`1.2` units):** apply only to flat-bottomed containers with `height >= 8` and `>= 3` units of empty breathing space above the bottom edge.
- **Filters:** subtle tinted drop shadow (`stdDeviation="2"`, `dy="2"`, `~0.21` alpha) and subtle top inner glow (`dy="0.7"`, `stdDeviation="0.35"`, white overlay `0.5`) — never apply top glow beside white content.

## Badges, Slashes & Universal Rules

- **Badges (`plus`, `minus`, `check`, `x`, `sparkle`, `off`):** fixed corner marks cutting a clean circular notch (`4` units on 16-grid; `4.4 + gap(s)` on 24-grid) from the host icon.
- **45° slashes (`off` states):** extend clearly past the silhouette (`1.2` units on 16-grid, `2.5` on 24-grid) with a one-sided mask cutout so the slash never touches the severed body.
- **No raw colors in shapes:** every shape references a declared tone from `icon-style.json`, never a literal hex code.
- **No `<text>` elements:** draw letterforms or numerals as crisp paths so metrics never vary by OS font.
- **Single-icon matching:** measure 3–4 neighbors first (grid, live bounds, corner radius, stroke/bar thickness, tone ratio) and inspect the new icon flanked by those exact neighbors at 16/20/24px.
- **Third-party brand marks:** use official SVGs (payment networks, social platforms) — never redraw trademarks from scratch.
