# Design Prototype — Optional Variant Picker Mode (~3× Token Cost)

Load **only** when the user explicitly asks to compare multiple distinct UI directions side by side (warn upfront that building 3 full variants uses ~3× the tokens of a single mock). Adapted from Emil Kowalski's `prototype` skill (MIT).

## Rules

1. **Diverge on a named axis:** layout, density, interaction model, or motion story — never 3 accent-color tints of the same layout. Name each direction (*Quiet*, *Dense*, *Editorial*), never *Option A/B/C*.
2. **Default 2–3 variants** (never more than 3 on a tight token budget unless requested). If two variants converge during build, cut one and say why.
3. **Full-size, one at a time, in realistic context:** never judge postage-stamp thumbnails side by side. Render one variant at a time inside a minimal neutral floating switcher bar (instant swap, zero transition on the swap itself, keyboard `1`–`3` shortcuts).
4. **Every variant works:** real interactive states, realistic copy/numbers, project `DESIGN.md` tokens, zero console errors.
5. **Deliver an honest comparison table and STOP:**

| # | Variant | Axis | When it wins | What it costs |
|---|---|---|---|---|
| 1 | Quiet | Minimal chrome, borders over shadows | High-frequency daily tool | Least expressive |
| 2 | Dense | Compact rows, inline controls | Power-user scanning | Tighter touch targets |

Wait for the user to flip through and choose (`keep <name>` or `riff <name>`). Record the 3–5 line learning log, integrate the winner cleanly into production (`design` + `lean`), and delete the prototype harness.
