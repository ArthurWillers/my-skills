# Cleanup & Style Study (User-Supplied Art Only)

**Hard rule:** never generate images with AI models. This pipeline runs **only** on messy/AI/screenshot PNGs supplied by the user, turning them into clean, grid-aligned, palette-locked, editable code:

```bash
python3 <skill>/scripts/pixelpipe.py <image.png> --strip-checker --max-colors 24 --display 6
python3 <skill>/scripts/pixelpipe.py <image.png> --palette <name>       # lock to project palette
python3 <skill>/scripts/pixelpipe.py <image.png> --strip-checker --study <slug>
```

Emits `clean.png` on the true integer grid + regenerable `build.py`. **Cleaning is only step 1** — always inspect zoomed output and hand-fix silhouette, outline, clusters, and eyes in `build.py` until `validation.md` passes.

## Pipeline Stages
- **Grid recovery:** detects true pixel block size from sloppy upscales (verify grid first — wrong grid ruins every stage after).
- **Background strip:** `--strip-checker` removes baked transparency grids; border flood removes solid backgrounds (+ 1–2px edge erosion against soft halos).
- **Hard alpha (`harden_alpha`):** eliminates semi-transparent fringes (pixel art uses hard 0/255 alpha unless declared).
- **Despeckle & dedupe:** removes tiny noise clusters while preserving high-contrast eyes/highlights (keep low tolerance `≤ 20` after dithering so dither isn't erased).
- **Dehalo & palette lock:** strips background color fringes and quantizes to the project palette budget.
- **Honest limits:** cleanup fixes grid, alpha, and colors — never broken proportions or anatomy (fix those directly in `build.py`).

## Studying User-Provided Pixel Art
```bash
python3 <skill>/scripts/study.py <file.png> [--save-palette <name>]
```
Outputs `zoom.png`, `swatch.png`, `silhouette.png`, and `report.json`. Inspect `zoom.png` and `swatch.png` with your own eyes to extract cluster shapes, AA placement, dither usage, ramp mapping, and outline lightness; `--save-palette` stores the palette for reuse in `Sprite(palette="<name>")`.
