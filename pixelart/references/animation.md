# Animation — Timing, Key Poses, Weight & Contact

## Order of Work
1. **Timing sheet first (ms per beat):** uneven holds create character; uniform durations read like a metronome.
2. **Key poses:** each key changes ≥ 40% of the silhouette, declares a clear line of action (windup & contact curve opposite ways), keeps hands/feet clear of the torso silhouette (`≥ 4px`), and stays asymmetric.
3. **Body order (lead → follow → settle):** hips drive, torso/head follow, loose parts (hair, cape, tail, ears) lag 1–2 frames, overshoot slightly, and settle.
4. **Weight & planted feet:** planted feet never slide; fast out of rest, long holds at extremes (jump apex, weapon extension).
5. **Contact & hit-stop:** impact is a crisp, held frame (`80–150ms`), never blurred motion. Never add in-betweens across the strike — smoothing a punch kills it.
6. **Smear:** single stretched frame when a limb crosses `≥ 12px` in `< 83ms`; next contact frame snaps back sharp.
7. **Audit on numbered contact sheet** (every frame zoomed, first frame next to last for loop seams; never judge from GIF alone).

## Baseline Frame Counts & Timing
| Action | Unique Frames | Timing (ms) | Notes |
|---|---|---|---|
| Idle | 2–4 | 200–400 | Subtle 1px breathing / quiet acting; don't bounce metronomically |
| Walk | 4 (6 polished) | 100–150 | Contact (low) → Passing (high, `y-1`) → Mirror Contact → Mirror Passing; head trails 1 frame |
| Run | 6–8 | 60–100 | Exaggerated lean & stride |
| Attack | 3–6 | Windup 100–300 · Strike 33–60 · Hit-stop 80–150 · Recovery 150–400+ | Heavy recovery (≥ 1.5× windup) sells weight |
| Jump | 4–6 | Anticipate 100 · Launch 50 · Rise 80 · Apex 150–200 · Fall 80 · Squash land 100 | Long hold at apex |
| Hurt / Death | 2 / 4–6 | 60–80 / 100–150 | Recoil + flash / impact → collapse → settle |

Use layered puppeting (`s.layer` per body part + stable pivots) and oversized attack cells when weapons extend beyond the idle box. Duplicate frames are forbidden — use frame duration for holds.
