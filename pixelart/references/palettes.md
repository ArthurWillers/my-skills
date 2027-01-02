# Palettes — Budgets, Presets & Ramp Strategy

## Hard Color Budgets
| Subject | Max Colors |
|---|---|
| Small item / pixel icon | 4–6 |
| Character sprite | 8–12 |
| Boss / large sprite | 12–16 |
| Single-biome tileset | 8–16 |
| Full scene | 16–32 |

Blowing a budget almost always means poorly shared ramps, not missing colors. Share the darkest shadow/outline tone across materials and lock one project palette across all assets.

## Built-In `PALETTES` Presets
- `onebit` (2): pure B&W brutal clarity.
- `gameboy` (4): classic DMG green ramp.
- `pico8` (16): warm punchy fantasy-console palette.
- `sweetie16` (16): balanced modern indie standard.
- `c64` (16): restrained retro.
- `endesga32` (32): full-gamut modern indie standard (use a 16-color subset for NES-feel).

## Palette Swaps & Retro Reduction
- Good palette swaps shift **both hue and value**, not hue alone (`s.to_palette(p)` or `replace` per ramp).
- When quantizing to a smaller palette (`s.quantize(n)` / `to_palette(preset, dither=True)`), apply dither only across transitions and **immediately inspect faces/eyes** — blind quantization erases 1px eyes and highlights.
