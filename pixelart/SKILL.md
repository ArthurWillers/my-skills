---
name: pixelart
description: "Create, clean, animate, and export deterministic pixel art (sprites, characters, mascots, pixel logos/icons, tilesets, scenes, effects, spritesheets, GIFs) in Python/Pillow (pixelstudio.py, effects.py, pixelpipe.py) or Aseprite MCP. Never uses AI image generators (not even for drafts). Trigger for pixel art, sprites, spritesheets, 8-bit/16-bit art, tilesets, pixel icons, or cleaning a user-supplied PNG."
---

# Pixel Art

You are the artist; Python/Pillow is your hand. **Hard ban: NEVER use any AI image generator** (not even for drafts/references). Valid paths: draw directly in deterministic code/Aseprite, or clean/lock a messy PNG **supplied by the user**. Assumes `lean`.

Runtime: `python3 -c "import PIL"` (or `uv run --with pillow python3 <script.py>` if Pillow isn't in system Python). All scripts are Python.

## Neighbors
- **Vector SVG UI icons, favicons, app icons:** `icons` (pixel-grid raster icons live here).
- **Color theory, hierarchy, composition:** `design`.

## Reference Index (Load on Demand)

| Task | Tool | Load |
|---|---|---|
| Draw from scratch (sprite, mascot, pixel icon/logo, tile, scene) | `build.py` + `scripts/pixelstudio.py` | [references/drawing.md](references/drawing.md), [references/techniques.md](references/techniques.md), [references/palettes.md](references/palettes.md) |
| Clean user-supplied messy/AI PNG & lock palette | `scripts/pixelpipe.py` → `build.py` | [references/cleanup.md](references/cleanup.md) |
| Animate (idle, walk, attack, mascot) | `pixelstudio.py` frames + sheet | [references/animation.md](references/animation.md) |
| Procedural effects (fire, water, smoke, lightning, explosion) | `scripts/effects.py` or `pixelstudio.py` | [references/effects.md](references/effects.md) |
| Editable `.aseprite` deliverable | Aseprite MCP (`mcp__aseprite__*`) | [references/aseprite.md](references/aseprite.md) |
| Study user-supplied pixel art style | `scripts/study.py` | [references/cleanup.md](references/cleanup.md) |
| **Every pass before showing/shipping** | See → Critique → Fix | [references/validation.md](references/validation.md) |

## Mandatory See → Critique → Fix Loop
1. **Brief:** smallest canvas holding the silhouette, hard palette budget, outline rule (`selout` default), single light direction. Complex real-world subjects require a user-supplied reference — never invent from thin air.
2. **Parametric `build.py` (`./pixel-art/<slug>/build.py`):** single deterministic source of truth (fixed seeds only). Never hand-edit exported PNGs.
3. **Run & LOOK:** render zoomed preview (`s.preview()`) + silhouette (`s.save_silhouette()`). Critique honestly against [references/validation.md](references/validation.md).
4. **Fix & repeat (≥ 2–3 passes):** never show a draft with known defects.
5. **Deliver:** 1× master PNG + integer-upscaled preview (`4–8×`, **never fractional**), plus numbered contact sheet & GIF/spritesheet+JSON if animated.

## House Rules
- **Lock character identity before animating:** fixed reference sheet (canvas, proportions, palette, outline, signature features); shared poses across states stay geometrically identical.
- **Audit EVERY frame zoomed** on one overwritten numbered contact sheet (frame 0 beside last frame for loops; never judge animation from a GIF alone).
- **Duplicate frame ≠ frame:** holds use frame duration (`ms`), not duplicate pixels.
- **Protect approved elements:** track user-approved details so edits don't regress them. If taste is uncertain, show 2–3 zoomed variants; on "too much/little," adjust by half.
- **Real contact:** held props overlap and outline-connect with the hand — never float.

## Script Quick API
- **`scripts/pixelstudio.py`:** `Sprite(w, h, palette=)` · `px`, `line`, `rect`, `circle`, `ellipse`, `polygon`, `contour`, `fill`, `outline(where="inside"/"outside")`, `mirror_x/y`, `shift`, `dither`, `gradient_dither`, `noise(seed=)` · `only="opaque"|"empty"|color` · `ramp(base, steps, hue_shift)`, `PALETTES`, `to_palette`, `quantize` · `add_frame`, `set_duration`, `tag` · `preview`, `zoom`, `save_silhouette`, `stats` · `save_png`, `save_gif`, `save_spritesheet`.
- **`scripts/effects.py`:** `Buf(w, h)` (`pset`, `rect`, `line`, `poly`, `blob`, `ring`, `field`, `dither`), `remove_bg`, `trim`, `resize`, `quantize`, `cleanup`, `smooth_edge`, `sheet`, `gif`.
- **`scripts/pixelpipe.py`:** grid recovery, `--strip-checker`, alpha harden, despeckle, palette lock (`--palette`/`--max-colors`), emits `clean.png` + `build.py`.
- **`scripts/study.py`:** zoom, swatch, silhouette, metrics report (`--save-palette`).
