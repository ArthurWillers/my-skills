# Technical & On-Page SEO

## Crawlability
- `robots.txt` at site root: valid syntax, never blocks CSS/JS/images needed to render the page, declares `Sitemap:`.
- Important pages reachable within ≤ 3 clicks from home; core content present in initial HTML (not gated behind JS).
- Ignore crawl budget on small/personal sites (matters only at tens of thousands of URLs). Google ignores `Crawl-delay`.
- If auditing triggers `403`/`503`, stop, pause, and retry slowly once — never evade blocks; discard metrics from challenge pages and report partial coverage.

## Indexability & URLs
- `noindex` only where intentional (internal search, drafts, admin) — accidental `noindex` on key pages is defect #1.
- Self-referencing absolute canonical URL on every indexable page, matching sitemap and internal links.
- `sitemap.xml`: only canonical, indexable `200` URLs; real `lastmod` (identical or future dates destroy trust); cap 50,000 URLs / 50 MB per file.
- Redirects: single hop HTTP→HTTPS, final destination `200`, zero loops. Permanently removed pages return honest `410` or `404` (never soft-404 redirect to home).
- Clean lowercase hyphenated URLs (`/projects/confeita/`), consistent trailing slash, no query-param content duplicates.

## Rendering, HTTPS, Mobile & On-Page
- Full HTTPS, zero mixed content, `X-Content-Type-Options: nosniff` (basic hygiene, not a "ranking boost").
- Title, meta, canonical, JSON-LD, and core copy in served HTML; avoid huge inline base64 images bloating HTML.
- Mobile-first indexing: responsive viewport, readable font without zoom, zero horizontal overflow (see `design/references/mobile-web.md`).
- Unique `<title>` (topic first, brand/name at end when helpful), unique faithful meta description, single descriptive `<h1>`, no skipped heading levels, descriptive internal anchor text (never bare "click here"), accurate `<html lang="...">`.
- RSS/Atom advertised in `<head>` via `<link rel="alternate" type="application/rss+xml">`. `llms.txt` optional/experimental only.
