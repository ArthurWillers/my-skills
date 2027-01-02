# Mobile Web & PWA

Shared baseline for mobile web and PWAs (iOS & Android). Pair with [mobile-web-ios.md](mobile-web-ios.md) and/or [mobile-web-android.md](mobile-web-android.md) as needed.

## Compact Spacing (4/8px Base)

Mobile padding and margins are always tighter than desktop so narrow screens stay breathable:

| Role | Typical value | Use |
|---|---|---|
| Micro | `4–8px` | Icon + label, title + subtitle |
| Between cards / sibling items | `10–12px` | Vertical gap between cards or list items |
| Inside card | `12–16px` | Inner padding without nested wrappers |
| Screen side margin | `16px` | Standard phone margin (`20px` on larger screens/tablets) |
| Between sections | `24–32px` | Clear separation between distinct groups |

- Avoid stacked horizontal padding (page + wrapper + card). Go full-bleed for dividers/lists/media while keeping inner copy inset `16px`.

## Touch & Ergonomics

- **Minimum targets:** `44×44px` (iOS) / `48×48px` (Android) with `≥8px` gap between adjacent targets.
- **Thumb zone:** place frequent actions and primary navigation in the lower half (bottom bar, bottom sheet, reachable CTAs).
- **Instant tap response:** `touch-action: manipulation` on buttons/links eliminates double-tap delay without disabling zoom.
- **Hover is enhancement only:** gate behind `@media (hover: hover) and (pointer: fine)`.

## Typography, Forms & Viewport

- **Inputs `≥16px`:** prevents Safari auto-zoom on focus (never disable zoom via `user-scalable=no`). Body `16px`, metadata `14px` (avoid functional text `<12px`).
- **Viewport meta:** `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">` plus `<meta name="theme-color" ... media="(prefers-color-scheme: light|dark)">`.
- **Dynamic height:** prefer `100dvh` / `100svh` over `100vh`; set `overscroll-behavior: contain` on drawers/modals/sheets so scrolling doesn't pull-to-refresh or bounce the page behind.
- **Mobile hardware fluidity:** avoid heavy `backdrop-filter: blur()` and large shadows inside scrolling lists; lazy-load below-the-fold images; give visual tap feedback `≤100ms`.
