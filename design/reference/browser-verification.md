# Browser Visual Verification (Multi-Width QA)

Absorbs browser visual inspection techniques from `scraping` and multi-width rendering checks from `Hallmark` (MIT). Use to verify real rendered UI — never claim visual polish from source code alone when a browser is available.

## Verification Protocol

Budget verification to avoid token waste: **one batched inspection → one batched fix pass → one confirming pass.**

### 1. Required Viewports
Always inspect at least three real widths (plus narrow mobile reflow when auditing a11y):
- **Mobile:** `390×844` (and `320px` width check for WCAG 1.4.10 reflow — zero horizontal scroll).
- **Tablet / Compact:** `768×1024`.
- **Desktop:** `1280×800` (above-the-fold hero/primary action check) and `1440×900` (container cap & gutter growth).

### 2. What to Capture & Measure
Use Chrome DevTools MCP (`browser_*` / `take_screenshot` / `evaluate_script` / `list_console_messages` / `list_network_requests`) or `scripts/design shot <url>`:

1. **Runtime health:** zero console errors, zero uncaught exceptions, zero failed asset/font/CSS network requests (`4xx`/`5xx`).
2. **Computed geometry checks (via DOM script):**
   - Horizontal overflow: `document.documentElement.scrollWidth <= window.innerWidth` at every width.
   - Touch targets on mobile: interactive controls `≥ 44×44px` (`getBoundingClientRect()`).
   - Above-the-fold clarity: primary heading, key message, and primary action visible at `1280×800`.
   - Font loading: `document.fonts` confirms intended web fonts loaded (no silent fallback to system Arial/Times).
   - Image integrity: every visible `<img>` has `complete && naturalWidth > 0` and non-distorted aspect ratio.
3. **Interactive & mode states:**
   - `:hover` (desktop), `:focus-visible` (Tab walk through controls), `:active`, `:user-invalid` (submit or blur invalid field — never invalid on initial load).
   - Open overlays (modal, drawer, dropdown): verify backdrop, scroll lock, Escape close, and focus return to trigger.
   - **Dark mode** (`prefers-color-scheme: dark` or theme toggle) and **reduced motion** (`prefers-reduced-motion: reduce`).
   - **200% zoom** check (no clipped labels or horizontal overflow).
4. **Visual review of screenshots:** inspect spacing rhythm, symmetric padding, concentric corners, contrast on real backgrounds, text alignment, and icon clarity at shipped size (`16–24px`).

### 3. When No Browser Is Available
State explicitly that visual checks were inferred from source/CSS (never fabricate a visual pass), run `python3 -I scripts/audit.py <target>`, and list the exact checks remaining for manual browser verification.
