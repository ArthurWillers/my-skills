# pixelart

Deterministic pixel art workflow for creating, cleaning, animating, and exporting sprites, characters, mascots, tilesets, effects, spritesheets, and GIFs using Python/Pillow or Aseprite MCP. It requires a visual critique loop (1x master, silhouette, integer-upscaled preview) before delivery. It never uses AI image generators, not even for drafts; vector SVG UI icons and favicons belong to `icons`.

## Contents

| File | Description |
| --- | --- |
| [SKILL.md](SKILL.md) | Workflow, See -> Critique -> Fix loop, house rules, and quick API |
| [ATTRIBUTION.md](ATTRIBUTION.md) | Sources and credits |
| [references/drawing.md](references/drawing.md) | Drawing sprites, characters, tiles, and scenes from scratch |
| [references/techniques.md](references/techniques.md) | Outlines, shading, dithering, and pixel-level craft |
| [references/palettes.md](references/palettes.md) | Palette budgets, ramps, and hue shifting |
| [references/cleanup.md](references/cleanup.md) | Cleaning user-supplied messy PNGs and studying style references |
| [references/animation.md](references/animation.md) | Frame timing, contact sheets, and loop consistency |
| [references/effects.md](references/effects.md) | Procedural fire, water, smoke, lightning, and explosion effects |
| [references/aseprite.md](references/aseprite.md) | Editable `.aseprite` workflows via Aseprite MCP |
| [references/validation.md](references/validation.md) | Critique checklist used before showing or shipping |
| [scripts/pixelstudio.py](scripts/pixelstudio.py) | Core sprite canvas, palette, animation, preview, and export library |
| [scripts/effects.py](scripts/effects.py) | Procedural buffer and effect helpers |
| [scripts/pixelpipe.py](scripts/pixelpipe.py) | Grid recovery, background strip, alpha harden, despeckle, and palette lock CLI |
| [scripts/study.py](scripts/study.py) | Palette, zoom, silhouette, and metrics analyzer CLI |

## Usage

Requires Python with Pillow. Use `uv run --with pillow` if Pillow is not installed globally:

```bash
uv run --with pillow python3 pixelart/scripts/pixelpipe.py input.png --strip-checker --max-colors 24
uv run --with pillow python3 pixelart/scripts/study.py sprite.png --save-palette my-palette
```

## Related Skills

- [icons](../icons/README.md) for vector SVG UI icons, favicons, and app icons
- [design](../design/README.md) for color theory, hierarchy, and composition
- [lean](../lean/README.md) for shared engineering rules
