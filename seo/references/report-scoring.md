# Complete Mode Scoring & Report Format

## Heuristic 0–100 Weighted Score (Complete Mode Only)
Declare explicitly in every report that this score is a **prioritization checklist heuristic**, not a ranking prediction or cross-site benchmark:

| Category | Weight |
|---|---:|
| Crawlability & indexation | 25 |
| On-page (titles, meta, headings, links) | 20 |
| Content quality & E-E-A-T | 20 |
| Performance & mobile | 15 |
| Structured data (JSON-LD) | 10 |
| GEO / entity clarity / discovery | 10 |

Optional areas (Local SEO, E-commerce, Backlinks) enter **only** when the site actually operates in that domain (redistribute weights explicitly and note it).

## Report Structure
1. **3-line executive summary:** overall health, biggest indexing risk, highest-ROI quick win.
2. **Prioritized findings:** Indexing blockers → Broken snippet presentation → Weak content → Technical polish. Each item states measured evidence, impact, **source fix**, and re-check command.
3. **Per-category score breakdown** naming exact deductions.
4. **Action plan:** Now / Next / Deliberately skip (with honest effort estimates).
5. **Unverified list:** what could not be measured (e.g., Search Console indexing, CrUX field CWV, JS-rendered schema) and why.
6. **Baseline:** save dated `seo_scan.py` JSON output to track drift across future audits.
