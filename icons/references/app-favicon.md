# App Icons & Favicons

Adapted from `Paldom/icon-designer-skills` (MIT). Use for app launcher icons, favicons, PWA icons, and store assets.

## Process

1. **One unmistakable concept:** name one concrete object or brand mark — never cram a scene, UI screenshot, or tiny unreadable text into an app icon.
2. **Silhouette & mass test:** fill the canvas deliberately with balanced visual mass (respect safe inset for iOS/macOS squircle and Android adaptive maskable safe zone — center 66% circle).
3. **Distinctiveness check:** verify it doesn't collapse into a generic SaaS cliché or look identical to a system UI glyph.
4. **Render critique down to 16px:**
   ```bash
   python3 <skill>/scripts/render_icon.py master.svg --out ./preview
   ```
   Inspect **512px, 64px, 32px, and 16px** on both light and dark OS/browser chrome. If the 16px favicon turns muddy, create a simplified 16px favicon variant with bolder silhouette rather than shipping a blurred downscale of the 512px art.
5. **Export full bundle from approved master:**
   ```bash
   python3 <skill>/scripts/export_app_icon.py master.svg --out ./public/icons
   ```
   Generates `favicon.ico`, `favicon.svg`, `apple-touch-icon.png` (180×180), PWA `192×192` & `512×512` (standard + maskable), and HTML `<link>` tags.
