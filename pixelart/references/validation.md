# Validation — Critique Checklist & Pitfalls

Run honestly on **every** pass of the See → Critique → Fix loop. Fix every defect found and look again — never show a draft you already know fails below.

## Silhouette & Readability
- [ ] Reads clearly in solid black silhouette and at 1× unzoomed?
- [ ] Every part reads as its true shape (not accidental wedges/blobs)?
- [ ] Proportions consistent across mirrored/paired parts?
- [ ] Organic forms avoid stiff cross/grid/pinwheel layouts?

## Light, Palette & Craft
- [ ] Single consistent light direction across all parts?
- [ ] Hue-shifted ramps (cool shadows, warm highlights) — zero muddy brightness-only grays?
- [ ] Hard color budget respected, zero near-duplicate colors (`s.stats()`)?
- [ ] Pixel-perfect: zero stray pixels, zero unintended double outlines, zero semi-transparent edge halos, zero colors outside palette?
- [ ] Zero pillow-shading, zero banding, zero unnecessary dither where flat color reads cleaner?
- [ ] Compared side-by-side against prior version so no previously approved detail regressed?
- [ ] Built strictly what was asked (no unrequested text, effects, or colors)?

## Animation & Export
- [ ] Timing sheet written first; uneven holds; duplicate frames eliminated (holds = duration)?
- [ ] Every single frame audited zoomed on the numbered contact sheet (not judged from GIF)?
- [ ] Identity matches reference sheet in every state; shared poses geometrically identical; loop seam (first frame beside last) smooth; planted feet never slide?
- [ ] Exported 1× master + integer upscale only (never fractional scale); clean manifest/spritesheet without redundant duplicates?

## Common Pitfalls
- Fractional scaling at any stage destroys the pixel grid.
- Blind quantization wipes out 1px eyes/highlights — inspect faces immediately after.
- Aggressive despeckle after dithering erases dither.
- Anti-aliasing against transparency creates ugly fringes over other backgrounds.
- Smoothing a strike with extra in-between frames destroys impact.
