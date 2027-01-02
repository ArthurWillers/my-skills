# Procedural Effects (Fire, Water, Smoke, Lightning, Explosion)

Engine: `scripts/effects.py` (`Buf.field(fn, palette)` mapping scalar fields into hue-shifted ramps with dither) or `pixelstudio.py` with seeded noise. Good effects are **shape + ramp + lifecycle timing** — random scattered pixels are noise.

## Principles
- **Dedicated value-first ramp:** bright hot core → midtone → dark/transparent outer edge (fire: off-white → yellow → orange → dark red → smoke).
- **Birth, life, death:** every element spawns small/bright, expands, cools, and dissolves; loops without death read as static wallpaper.
- **Scale-matched speed:** large effects move slower in `px/frame` than small ones.

## Recipes
- **Fire:** scrolling upward noise field mapped to ramp; bright core only at base, dark red tapering tips; rising 1px embers are intentional (protect from despeckle).
- **Water:** sine-wave bright surface ribbon, 2–3 depth steps, crisp specular dashes; waterfalls use multi-speed vertical streaks + base foam + arc splash.
- **Smoke / Clouds:** dense spawning puffs that expand, lose contrast, and dissolve at edges with dither (never pop out); lit top, shadowed bottom.
- **Lightning / Beam:** 1–2px white core, colored halo, rare short branches; anticipate with origin glow, appear in 1 frame, hold 2–3 frames with intensity flicker, vanish.
- **Explosion:** hit-stop → 1-frame near-white flash (larger than fireball) → expanding cooling fireball → slower dissipating smoke/debris.
