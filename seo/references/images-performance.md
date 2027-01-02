# Images & Performance (Core Web Vitals)

Coordinate layout-shift and frontend optimization fixes with `design` ([layout-shift.md](../../design/references/layout-shift.md), [optimize.md](../../design/references/optimize.md)).

## Images
- Descriptive `alt` text for informative images; `alt=""` for decorative images (never keyword-stuff `alt`).
- Descriptive filenames, modern formats (WebP/AVIF with fallback where needed), explicit `width`/`height` or `aspect-ratio` to prevent CLS.
- `loading="lazy"` below the fold; keep the LCP hero image eager (`fetchpriority="high"` when appropriate).
- Dedicated `1200×630` OpenGraph preview image for key pages, legible at thumbnail size.

## Core Web Vitals (Lab vs Field Honesty)
- **Field data** comes from CrUX / Google Search Console; **lab data** comes from Lighthouse / PageSpeed Insights. Always declare which one you measured — never present lab scores as field CWV.
- Common personal-site bottlenecks: blocking webfonts without `font-display`, oversized unresized images, decorative JS, render-blocking CSS. Fix the root cause rather than chasing a synthetic score.
- If no browser/Lighthouse run was performed, note performance verification as pending.
