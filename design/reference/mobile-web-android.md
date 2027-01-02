# Mobile Web & PWA on Android (Chrome / One UI)

Complements [mobile-web.md](mobile-web.md) with Material 3 and Android 15+ edge-to-edge Chrome/Samsung One UI behavior. For native Android apps use [android.md](android.md).

## Edge-to-Edge, Cutouts & System Bars

- **Top (punch-hole / camera cutout):** inset fixed headers with `padding-top: max(12px, env(safe-area-inset-top))` — cutout size/position varies across Samsung, Pixel, and Xiaomi.
- **Bottom (gesture bar or 3-button nav):** always apply `padding-bottom: max(12px, env(safe-area-inset-bottom))` on bottom-anchored bars and CTAs (many devices still run the taller 3-button bar).
- **Sides (landscape & curved displays):** apply `max(16px, env(safe-area-inset-left/right))` to avoid side cutouts and accidental edge touches.

## Ergonomics, Predictive Back & Virtual Keyboard

- **Width margins:** `16px` on compact phones (`< 600px`), `24px` on tablets/foldables (`≥ 600px`). Touch targets `≥ 48×48px` with `≥ 8px` gap.
- **Predictive Back on BOTH edges:** Android back-swipe triggers from **both left and right edges** — keep draggable widgets and critical buttons inset from both lateral borders.
- **Virtual keyboard resize:** add `interactive-widget=resizes-content` to the viewport meta when bottom toolbars/inputs must rise smoothly with the keyboard on Chrome Android (Safari ignores safely).
- **Dynamic height:** use `100dvh` so full-height layouts track the retracting browser bar cleanly.
