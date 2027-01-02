# Audit & Small-Size (16 / 20 / 24px) Clarity Checklist

Most icon sets look fine at 64px and fail at 16px. Run automated validation first, then inspect rendered pixels at true target sizes.

## Automated Validation (`validate.py`)

```bash
python3 scripts/validate.py icons.json --built ./dist --strict --score
```

What `validate.py` enforces automatically:
1. **Schema & naming:** unique kebab-case names starting with a letter; no raw colors in shapes; every tone declared in `icon-style.json`.
2. **Live-area containment:** every shape (including half stroke width) stays inside the live box (`1..15` on 16-grid, `2..22` on 24-grid).
3. **Optical centering:** overall bounding-box center stays within `±3.2%` of grid center (`±0.75` on 24-grid, `±0.5` on 16-grid).
4. **Silhouette mass:** flags undersized icons whose max dimension is `< 70%` of the live area.
5. **Two-tone balance:** flags icons missing the primary tone or where primary dominates `> 68%` of total shape mass (target: primary `<= 60%` so secondary body reads cleanly).
6. **Micro-feature floor (16px check):** flags any shape with `max(w, h) < 7.5%` of grid (`< 1.8` units on 24-grid, `< 1.2` on 16-grid) that turns to gray mud at 16px, and warns above `6` shapes per icon.
7. **Hover amplitude & reach:** flags `> 2` animated parts, unknown actions, missing `"part"` tags, `swing`/`wiggle > 18°`, `slide`/`bounce`/`shake > 11%` of grid, or `pulse > 1.18`.
8. **Forbidden output:** rejects `<text>`, `NaN`, `Infinity`, malformed XML, wrong `viewBox`, or out-of-palette hex codes in built artifacts.
9. **Deterministic `--score`:** starts at `100` (`-15` per error, `-5` per warning) for objective before/after regression tracking.

## Visual & Rendered Audit (16 / 20 / 24px)

Open `catalog.html` (or rasterize with `render_icon.py --sizes 64,24,20,16`) and verify:

| Check | Pass Criteria | Fix If Failing |
| --- | --- | --- |
| **16px silhouette** | Concept is identifiable in < 1 second at 1× scale | Merge micro-cuts, drop decorative lines, switch to simpler duotone shape |
| **Primary-only check** | Hiding secondary tone still identifies the icon | Move the defining detail into the primary tone |
| **Squint / blur test** | All icons in a row share consistent optical weight | Thicken wispy icons or lighten heavy solid blocks to match keyline mass |
| **Pixel alignment (24px, `s=2`)** | Horizontal/vertical stems look crisp, not fuzzy | Snap straight edges to integer grid coordinates (`±0.02` tolerance) |
| **Clearance & counters** | Adjacent parts stay visibly separated at 16px | Increase gap to `>= 1.5` units (`1.0` min on 16-grid) or open internal counter |
| **Hover readability (16–24px)** | Motion clarifies meaning without blurring or clipping | Reduce displacement/angle, limit to 1 moving part, verify origin pivot |
| **Motion smoothness** | No mid-hover snap/jump when pointer leaves early | Use `open` transition or runtime retargeting; verify damped settle to rest |
| **Color inheritance** | Switching light/dark theme updates icons automatically | Replace hardcoded hexes with `currentColor` / CSS custom properties |
| **Slivers & stubs (filled/masked)** | No razor-thin residual edges left after boolean/mask cuts | Widen mask gap or pull inner cutout `>= 1.5×` stroke away from outer rim |
