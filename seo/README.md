# seo

Honest technical and on-page SEO for personal sites, blogs, and project pages, focused on indexing, snippets, structured data, and AI crawler policies without hype or ranking promises. Simple Mode (default) checks the signals that actually affect indexing and search snippets; Complete Mode runs a 9-category audit with an explicit heuristic 0-100 score. It does not cover frontend performance/CWV engineering (`design`) or prose voice editing (`humanizer` / `humanizer-pt`).

## Contents

| File | Description |
| --- | --- |
| [SKILL.md](SKILL.md) | House rules plus Simple Mode and Complete Mode workflows |
| [ATTRIBUTION.md](ATTRIBUTION.md) | Sources and credits |
| [references/technical.md](references/technical.md) | Crawlability, `robots.txt`, sitemaps, canonicals, redirects, and on-page hygiene |
| [references/schema.md](references/schema.md) | JSON-LD templates (`Person`, `WebSite`, `BlogPosting`, `SoftwareSourceCode`) |
| [references/content-eeat.md](references/content-eeat.md) | Content quality and E-E-A-T checks (Who / How / Why) |
| [references/geo-ai-search.md](references/geo-ai-search.md) | AI search/GEO guidance and per-product AI crawler policies |
| [references/images-performance.md](references/images-performance.md) | Images, OG previews, and lab vs field Core Web Vitals |
| [references/report-scoring.md](references/report-scoring.md) | Complete Mode 0-100 heuristic score, report format, and baseline drift |
| [scripts/seo_scan.py](scripts/seo_scan.py) | Stdlib-only scanner fetching page HTML, `robots.txt`, and `sitemap.xml` |

## Usage

Runs with the Python standard library only (no extra packages needed):

```bash
python3 seo/scripts/seo_scan.py https://example.com https://example.com/blog
python3 seo/scripts/seo_scan.py https://example.com --json
```

## Related Skills

- [design](../design/README.md) for frontend performance, Core Web Vitals fixes, and layout stability
- [humanizer](../humanizer/README.md) and [humanizer-pt](../humanizer-pt/README.md) for natural English and pt-BR copy
- [security](../security/README.md) for treating fetched HTML/meta tags as untrusted data
