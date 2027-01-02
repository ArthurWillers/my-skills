# Attribution (pixelart)

Pixel art workflow in Python/Pillow and Aseprite MCP, with an original ban on AI image generators (even for rough drafts). Adapts four MIT-licensed sources:

- **Gamezxz `pixel-art-studio`** (MIT License, Copyright (c) 2026 Gamezxz), https://github.com/Gamezxz/pixel-art-studio
  Deterministic core (`scripts/pixelstudio.py`, `pixelpipe.py`, `study.py`), the see/critique/fix loop, hue-shifted ramps, palette budgets, and validation checks.
- **mankidev `codixel`** (MIT License, Copyright (c) 2026 mankidev)
  Reference-driven workflows, rigging ideas, and whole-image operations re-implemented in Python in `scripts/effects.py`.
- **2MeterScale `pixel-motion`** (MIT License, Copyright (c) 2026 2MeterScale)
  Animation fundamentals: uneven timing, attack millisecond budgets, key poses, weight, smear frames, hit-stop, and secondary motion.
- **Brandon Williams `pixel-plugin`** (MIT License, Copyright (c) 2025 Brandon Williams)
  Aseprite MCP workflow without shipped binaries.
- **House rules** (Arthur Willers)
  Hard ban on AI image generators, locked character identity sheets, single contact sheet, and per-frame audits.
