# Structured Data (JSON-LD)

Describe only visible, truthful page content. Invented types to chase rich results risk manual actions; valid syntax never guarantees rich display (search engines decide eligibility — state that plainly).

## Core Types (Simple Mode)
- **Home:** `Person` + `WebSite` (with accurate `url` and `sameAs` links to GitHub/profiles).
- **Article:** `BlogPosting` (`headline`, `datePublished`, honest `dateModified`, `author` Person, `mainEntityOfPage`, absolute `image` if present).
- **Project:** `SoftwareSourceCode` or `CreativeWork` / `SoftwareApplication`.

## Validation & Pitfalls
- Every block carries `@context: "https://schema.org"` and `@type` (or `@graph` entries inheriting `@context`), absolute URLs, ISO 8601 dates, correct value types (numbers as numbers), and zero placeholder text.
- **Active useful types:** `Person`, `WebSite`, `WebPage`, `ProfilePage`, `BlogPosting`, `Article`, `BreadcrumbList`, `SoftwareApplication`, `SoftwareSourceCode`, `ImageObject`, `VideoObject`, `Event`, `Course`. Do not pitch `FAQ` or `HowTo` expecting rich results on ordinary sites.
- **Avoid:** ratings/reviews with no real visible reviews; `Product`/`Offer` on non-selling pages; duplicating home schema on every inner page; faking `dateModified` without real edits.
- Remember `curl` cannot see JS-injected JSON-LD — verify rendered DOM or Rich Results Test when applicable.
