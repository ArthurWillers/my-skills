# Techniques — Hue-Shifted Ramps, Shading, Dithering & Outlines

## Hue-Shifted Color Ramps (Foundation)
- Never shade merely by darkening lightness (produces muddy dead grays). **Hue-shift every ramp:** shadows shift cool (toward blue/purple), highlights shift warm (toward yellow).
- `ramp("#38b764", 5)` builds a 5-step hue-shifted ramp automatically (3 steps for simple objects, 4–5 for characters).
- **Share the darkest tone across materials** — biggest palette saver, and doubles as your selective outline (`selout`) base.
- Merge near-duplicate colors (RGB distance `< 12`); inspect `s.stats()` every pass.

## Shifted-Shape Shading (Clean Cel Shading)
1. Draw the full shape in the ramp's darkest tone.
2. Draw the same shape shifted `1–2px` toward the light source in the midtone using `only="opaque"` to mask inside the silhouette.
3. Repeat shifted further in the highlight tone.

**Refuse:** pillow-shading (shading hugging every edge inward), banding (parallel staircase steps hugging curves), undefined light direction, and smooth blurred gradients pretending to be pixel art.

## Dithering, Manual AA & Outlines
- **Dither:** Bayer ordered for regular gradients (sky, metal); seeded noise for organic surfaces (stone, dirt). Use as seasoning at transitions — flat color reads cleaner on small sprites.
- **Manual anti-aliasing:** 1px intermediate tone only on high-contrast jagged curves against a **solid** background. Never AA against transparency (causes dirty halos when composited).
- **Outlines:** default to **selout** (selective outline in each material's dark ramp tone, lighter on the lit edge, darker on the shadow edge). Reserve pure black outlines for declared cartoon/logo styles. Keep 1px width unless the identity sheet calls for 2px. Add 1-step brighter rim light on the lit edge when depth needs pop.
- **Materials:** wood (long 1-step grain lines, rare knots), stone (irregular 2–3 tone clusters, lit tops), metal (high contrast, thin specular band, ground reflection below), glass/water (mostly background + sharp highlight edge).
- **Sub-pixel implication:** on small canvases, suggest rather than draw (1 dark px = eye, 2px = buckle).
