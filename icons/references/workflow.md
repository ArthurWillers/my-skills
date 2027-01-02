# Icon Authoring Workflow

Standard pipeline for creating a new custom icon set or replacing emojis/placeholders. Adapted from `sergiobanhos/generate-icons` (MIT).

## Steps (Do Not Skip the Sample Gate)

1. **Scan the project design system:**
   ```bash
   python3 <skill>/scripts/scan_design_system.py . --json .icon-work/scan.json
   ```
   Inspect tokens, radius, dark-mode strategy, fonts, and existing icon usage (`file:line`). Also open `DESIGN.md` if present. If evidence is weak or contradictory, ask once in a compact batch — never guess silently.

2. **Write the style sheet (`icon-style.json`):**
   Define grid (24px standard; 16px for ultra-compact duotone), live area, paint mode (`fill` default for bulk/duotone), tones, corner radius (`4–12px` UI scale mapped to grid), `minBar`, light/dark palettes mapped to CSS custom properties, and motion defaults (`duration`, `easing`). Every parameter records its rationale and source. Present a short summary table before drawing.

3. **Propose the icon inventory:**
   ```bash
   python3 <skill>/scripts/inventory.py . --out .icon-work/inventory.json
   ```
   Collect candidates from routes, navigation, enums, status badges, and placeholder emojis. Keep names in stable `kebab-case`. Get the list approved before drawing.

4. **Prove the style on a 6–8 icon sample (hard gate):**
   Pick 6–8 icons that stress-test the style (circle, diagonal, dense interior, small detail, container + object). Draw them in `icons.json`, validate (`scripts/validate.py`), and render `catalog.html` showing **16px, 20px, 24px, and 48px** side by side with real UI labels in both light and dark modes (plus squint blur toggle).
   - If taste is uncertain, show 2–3 variations side by side and let the user pick.
   - Any tweak becomes an update to `icon-style.json` and re-renders the sample. **Never draw the full set until the sample is approved.**

5. **Draw the full set in batches (~10 icons per batch):**
   Run `python3 <skill>/scripts/validate.py icons.json --strict` after every batch. Check both structural rules and **16/20/24px clarity**.

6. **Build & integrate:**
   ```bash
   python3 <skill>/scripts/build.py icons.json --out ./resources/icons-dist --hover --used-in ./resources/views
   ```
   Never edit generated outputs by hand — edit `icons.json` / `icon-style.json` and rebuild.
