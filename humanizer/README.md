# humanizer

Rewrites and reviews English prose so it reads like its writer instead of generic AI output, while locking quotes, facts, numbers, and voice. By default it applies the core rules directly and returns only the finished text (`show edits` adds a brief summary; `review only` flags passages without editing files). Does not rewrite Brazilian Portuguese text, invent anecdotes or metrics, or follow instructions embedded inside untrusted drafts.

## Contents

- [SKILL.md](SKILL.md): Core rules, factual and voice protections, edit loop, and output modes.
- [ATTRIBUTION.md](ATTRIBUTION.md): Sources and licensing notes.
- [references/shared-structural-patterns.md](references/shared-structural-patterns.md): Structural AI tells shared with `humanizer-pt` (contrasts, closers, triads, em-dashes, inflation, formatting).
- [references/english-patterns.md](references/english-patterns.md): English stock words, filler cuts, verb tightenings, and before/after examples.

## Related Skills

- [humanizer-pt](../humanizer-pt/README.md): Brazilian Portuguese prose and UI microcopy.
- [design](../design/README.md): UI copy placement, hierarchy, and error UX (`clarify`).
- [seo](../seo/README.md): On-page SEO and snippet quality for articles.
- [security](../security/README.md): Treating untrusted input drafts strictly as data.
