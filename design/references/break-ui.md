# Break UI — Adversarial Worst-Case Hardening

Adapted from Emil Kowalski's `break-ui` skill (MIT). Use during `harden` or whenever stress-testing a component/screen against real production data instead of flattering demo data.

## Core Rules

1. **Plausible or schema-backed data, never gibberish.** Use realistic names (`Aleksandra Wiśniewska-Kowalczyk`, `Jo`), long real-shape emails (`bartholomew.fitzgerald@northwind-industries-holdings.example.com`), or exact backend/DB max lengths — never `"aaaaaaa..."` (easy to dismiss). If no max length exists in backend/DB/validation, report **"no limit found"** as a finding.
2. **Swap data at the boundary, never hand-edit markup/CSS to trigger a break.** Feed the worst-case dataset through the same props/fixture/controller/Livewire state boundary as demo data.
3. **One mixed dataset + boundary states:** spread failures across rows (long name on row 1, unbreakable email on row 2, 1-letter name + missing optional fields on row 3) AND test **Empty (0)**, **One (1 — pluralization)**, and **Huge (1,000+ rows if unpaginated)**.
4. **Dev-only toggle:** expose a plain, instant **Demo / Worst case / Empty / One / Huge** switch gated to local/dev (e.g., `?data=worst`), never shipped to production.
5. **Report before fixing.** Many breaks are design trade-offs (wrap vs truncate, omit optional line vs placeholder). Present the report and wait for `fix all` / `fix 1, 3` unless explicitly invoked with `+ fix`.
6. **Keep the worst-case fixture** afterward as a permanent regression fixture.

## Workflow

1. **Map every rendered field:** list `field | source | type | backend/DB limit | optional?` — include counts, timestamps, badges, tooltips, avatars, and list length.
2. **Assemble worst-case fixture** covering:
   - Long compound names, unbreakable emails/URLs, 1-character names, suffixes (`Jr`, `III`) breaking initials, diacritics/tall scripts/RTL, emoji.
   - Missing optional fields (avatar, role, subtitle), broken image URLs, extreme numbers (`0`, `1`, `-1`, `999,999,999.99`, floats), raw HTML characters (`<script>`, `&amp;`).
   - Empty (`0`), singular (`1`), and huge (`1,000+`) collections.
3. **Inspect across stress conditions:** real container width, `320px`, widest desktop width, **200% zoom**, dark mode, and RTL (if supported).
4. **Diagnose by failure signature:**

| Symptom | Usual Cause | Fix |
|---|---|---|
| Avatar/icon squished to oval | Flex child shrinking | `flex-shrink: 0` |
| Text overflows box instead of wrapping/truncating | Flex/grid child `min-width: auto` | `min-width: 0` (`minmax(0, 1fr)` in grid) |
| Email/URL breaks out of container | No break opportunity | `overflow-wrap: anywhere` (not `word-break: break-all` on headings) |
| Trailing action (`•••`, button) pushed off-screen | Middle column greedily expands | `min-width: 0` on middle + `flex-shrink: 0` on action |
| Badge wraps onto two lines | Badge shrinking | `white-space: nowrap; flex-shrink: 0` |
| Centered avatar looks adrift on 3-line row | `align-items: center` | `align-items: flex-start` once text wraps |
| Orphaned `—` or empty gap on missing optional field | Unconditional placeholder | Omit the element/line cleanly |
| `"1 members"` / `"0 member"` | Hardcoded plural | Proper pluralization rules per count |
| Numbers jitter / columns misalign | Proportional numerals | `font-variant-numeric: tabular-nums` + locale formatting |
| Fixed-width button clips long/translated label | Hard `width` | Content width + `min-width` |
| Broken avatar image icon | Missing fallback | Image error fallback to initials (`Intl.Segmenter`) + `object-fit: cover` |
| Truncated text with no way to read full value | Bare `text-overflow: ellipsis` | Tooltip/`title` or detail view; **middle-truncate** filenames/hashes; **never truncate** numbers, money, or dates |

5. **Output format:**
   - **Part 1 — What broke:** table ranked **Broken → Ugly → Fragile** (`# | Severity | Field | Value | What happens | Fix + file:line`).
   - **Part 2 — Decisions for you:** wrap vs truncate, empty-field policy, paginate vs virtualize (with 1-line recommendation).
   - **Part 3 — What held up:** confirms real coverage and tells the next edit what not to disturb. Stop and wait for approval before fixing.
