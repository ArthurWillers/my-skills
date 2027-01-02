# Aseprite via MCP (Editable `.aseprite` Deliverables)

Use only when the user explicitly requests Aseprite or needs an editable `.aseprite` file (layers, tags, linked cels). Otherwise deterministic Python (`pixelstudio.py`) is faster and fully reproducible. Requires connected `mcp__aseprite__*` tools — if unavailable, say so and fall back to Python instead of faking.

## Workflow
1. **Create:** true 1× canvas; color mode by job (`Indexed` for locked retro 1–256 colors, `RGB` for modern, `Grayscale` for mono); plan structural layers first (`bg`, `body`, `detail`, `outline`); lock palette (`set_palette`) respecting `palettes.md`; build silhouette-first (`drawing.md`).
2. **Animate:** duplicate previous frame and edit only moving parts; link static background/prop cels; apply uneven ms durations from `animation.md`; tag each state (`idle`, `walk`, `attack`) with playback direction (`forward`/`reverse`/`ping-pong`).
3. **Export:** 1× master PNG + integer upscale + declared spritesheet/JSON + `.aseprite` source. Never hand-edit exported PNGs — edit the `.aseprite` source and re-export.
4. **Code bridge:** cleaned `pixelpipe.py` / `build.py` PNGs can open in Aseprite for manual polish, or Aseprite exports can be palette-locked in Python — declare one single source of truth on delivery.
