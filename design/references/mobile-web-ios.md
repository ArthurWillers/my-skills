# Mobile Web & PWA on iOS (iPhone / Safari)

Complements [mobile-web.md](mobile-web.md) with Apple HIG & Safari/WebKit PWA realities. For native iOS apps use [ios.md](ios.md).

## Safe Areas (Dynamic Island, Notch, Home Indicator & Corners)

Enable `viewport-fit=cover` and apply `env(safe-area-inset-*)` to **structural containers** — **never** as blanket padding on `<body>` (breaks full-bleed backgrounds and causes a white "chin gap" in standalone PWAs):

- **Top:** extend sticky/fixed header background to `top: 0` and inset inner content (`padding-top: max(12px, env(safe-area-inset-top))`; `html { scroll-padding-top: env(safe-area-inset-top); }`).
- **Bottom (Home Indicator ~34px):** extend bottom bars/sheets to the edge and push controls up (`padding-bottom: max(12px, env(safe-area-inset-bottom))`).
- **Sides (Landscape + rounded screen corners):** protect main shells (`padding-left/right: max(16px, env(safe-area-inset-left/right))`); use concentric radii on corner-adjacent sheets/cards.

## Safari & Standalone PWA Traps

- **Manifest sync:** in `display: standalone`, match `"background_color"` to the page surface to prevent white flashes in safe areas.
- **`100dvh` oscillation:** WebKit can fluctuate when opening the keyboard or rotating in standalone mode; validate full-screen shells with `min-height: calc(100dvh + env(safe-area-inset-bottom))` or `100svh` + inner scroll container.
- **Form auto-zoom:** any `<input>`/`<select>`/`<textarea>` under `16px` triggers sticky Safari zoom on focus.
- **Left-edge swipe-back conflict:** avoid draggable carousels/sliders within the first `16–20px` of the left screen edge.
- **Tap highlight:** only set `-webkit-tap-highlight-color: transparent` when an immediate custom `:active` state exists.
