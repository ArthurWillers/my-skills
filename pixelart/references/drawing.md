# Drawing — Canvas Sizes, Proportions & Silhouette-First Order

## Canvas Sizes
Pick the **smallest** canvas that holds the design (invisible detail at 1× hurts readability). Leave a 1px transparent margin when using `outline(where="outside")`:
- `8×8`: bullets, particles, tiny items, NES tiles.
- `16×16`: classic platformer sprite, pixel icon, tile.
- `24×24` / `32×32`: modern indie character & icon standard.
- `48×48` / `64×64`: detailed character, boss, portrait.
- `96–128`: large object, detailed logo, portrait.
- `128×128` – `320×240`: full scene / retro viewport.

## Character Proportions
- **Chibi (`16–32px`):** head = 40–50% of height, short limbs, 1–2px feet.
- **Heroic (`32–48px`):** head = 1/3–1/4 height (action-RPG standard).
- **Tall tactical (`48–64px`):** 4–5 heads tall, clear waist, long legs, slightly oversized hands/boots for readability in motion.

## Build Order (Silhouette First, Always)
1. **Solid flat silhouette** in one color (`s.save_silhouette`). If it does not read in solid black at 1×, color will not save it.
2. **Flat local color masses** (clothing, skin, hair) with zero shading.
3. **Shading via shifted-shape recipe** (`techniques.md`).
4. **Selective outline (`selout`)** last, not first.
5. **Internal detail & highlights** only where readability asks for them.

## Readability, Pixel Icons, Tiles & Scenes
- Value contrast separates depth planes; hue alone does not.
- Internal structure (veins, seams, folds) = clean 1-color pixel-perfect lines, one ramp step from surroundings. Remove tone blotches lacking real structure.
- Organic subjects must not collapse into stiff crosses, grids, or pinwheels; use `mirror_x` for logos/front-facing icons, then break symmetry where light or character asks.
- **Pixel icons & logos (`16–64px`):** single concept, 4–6 colors, transparent background, even margin; if vector SVG is requested, export crisp integer `<rect>` runs (`shape-rendering="crispEdges"`).
- **Tiles:** always inspect tiled `3×3` (edge seams appear only in repetition); add 2–3 seeded ground variants; share one locked biome palette (8–16 colors).
- **Scenes:** separate depth layers by value & saturation (background lower contrast/detail than foreground); enforce one consistent light direction.
