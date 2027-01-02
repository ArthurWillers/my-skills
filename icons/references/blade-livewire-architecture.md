# Laravel / Blade / Livewire Icon Architecture

Clean-room high-performance delivery architecture (one source definition per icon, tree-shaken build, zero-cost rest pose, single shared cached motion runtime, `currentColor`, trigger modes) tailored for Laravel + Blade + Livewire + Alpine.

## Repository Layout Inside a Laravel Project

```text
resources/
  icons/
    icon-style.json            # Single source of truth for grid, tones, radii, motion defaults
    icons.json                 # Authoring source for all project icons
  views/
    components/
      icon.blade.php           # Generated dispatcher (<x-icon name="bell" />)
      icons/
        bell.blade.php         # Generated ONLY for icons actually referenced in views!
  css/
    icons.css                  # Generated tone variables (light/dark/active/disabled)
  js/
    icon-motion-runtime.js     # Single shared cached runtime (loaded once via Vite)
public/
  icons/
    sprite.svg                 # Optional tree-shaken symbol sprite for high-repetition icons
```

## Tree-Shaken Build (Only Used Icons Ship)

Pass `--used-in <views-dir>` to `scripts/build.py`. The builder scans Blade/PHP/HTML/JS templates for `<x-icon name="...">`, `<x-icons.*>`, and `#<prefix>-<name>` references and emits **only** the referenced icons into `blade/`, `sprite.svg`, and `manifest.json`:

```bash
python3 <skill>/scripts/build.py resources/icons/icons.json \
  --out resources/icons-build \
  --hover \
  --used-in resources/views
```

Unused icons remain cleanly in `resources/icons/icons.json` for future use without bloating production views, sprites, or bundle size.

## Trigger Modes & Blade Usage

Every generated Blade component renders the **pre-rendered static rest pose** directly in HTML — icons at rest run **zero JavaScript**. Color flows through `currentColor` + CSS custom properties (`--ic-primary`, `--ic-secondary`), so Tailwind `text-*` utilities recolor icons naturally:

```blade
{{-- Default: trigger="auto" (animates when parent button/link is hovered or focused) --}}
<button class="inline-flex items-center gap-2 text-slate-700 hover:text-orange-600">
    <x-icon name="bell" class="size-5" />
    <span>Notifications</span>
</button>

{{-- Static-only (dense tables, mobile lists, decorative inline) --}}
<x-icon name="bell" class="size-4" trigger="none" />

{{-- Trigger only when hovering the icon itself --}}
<x-icon name="settings" class="size-5" trigger="hover" />

{{-- Explicit parent group wrapper --}}
<div data-icon-group>
    <x-icon name="folder" class="size-5" trigger="parent" />
</div>

{{-- Informative standalone icon (accessible name) --}}
<x-icon name="alert" class="size-5 text-red-600" title="Payment overdue" />
```

- **Livewire safety:** icons are stateless Blade components (no `wire:` state). `icon-motion-runtime.js` uses document-level event delegation (`pointerenter`/`pointerleave`/`focusin`/`focusout`), so icons inserted or morphed by Livewire/Alpine work immediately with zero re-initialization overhead.
- **Memory & Livewire morph budget (tell the user):** animated icons must be rendered as inline SVG (never `<use>`), so repeating `<x-icon>` with motion across 50+ table/list rows multiplies DOM nodes, inflates HTML/Livewire morph diffs, and adds compositor memory when triggered. Reserve animated `<x-icon>` for focal chrome (sidebar, header, primary CTAs, empty states) and use `sprite.svg` (`<svg class="ic-icon size-4" aria-hidden="true"><use href="#ic-check"/></svg>`) for high-repetition lists and tables.

## Composer MIT Package Readiness

When a set matures (~30–40 original icons reusable across projects):
- Keep stable `kebab-case` names (renaming is a semver major break), clean original paths (zero copied third-party geometry), CSS-variable tones with `currentColor` fallbacks, reproducible stdlib Python build, and a thin Laravel ServiceProvider registering `<x-icon>`.
