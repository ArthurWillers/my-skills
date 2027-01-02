# External Data Import, Cleaning & Deduplication

Absorbs the former `dados` skill. Use whenever importing CSV, OFX, spreadsheets (XLSX/ODS), JSON, or external feeds, migrating legacy data, or cleaning/deduplicating an existing database. Coordinate raw extraction with `scraping` and PII/access hygiene with `security`.

## 1. Golden Rules

1. **Original untouched:** never edit or overwrite the source file or live tables directly. Work on a copy/staging table; live tables only receive validated, reconciled data.
2. **Profile before importing:** inspect row count, columns, encoding, delimiter, quote rules, date/number formats, nulls, duplicates, and outliers **before** writing parser code. Detect — never assume.
3. **Brazilian file traps (always check explicitly):**
   - Delimiter `;` instead of `,` (Excel pt-BR default CSV).
   - Decimal comma + thousands dot (`1.234,56`) — stripping dots before swapping comma→dot avoids mangling amounts.
   - Day-first dates (`DD/MM/YYYY`, `DD/MM/YY`) easily misparsed as `MM/DD/YYYY`.
   - Lying encodings: files claiming UTF-8 that are actually `Windows-1252` / `ISO-8859-1`, or UTF-8 with BOM (`\ufeff`) polluting the first column header.
   - OFX quirks: SGML (unclosed tags) vs XML v2, `<FITID>` reuse across banks, locale decimal commas, timezone offsets like `[-3:BRT]`.
4. **Normalize to compare, preserve to display:** strip whitespace, unify case/accents, canonicalize phones (E.164), documents (CPF/CNPJ digits only + checksum validation), and currency amounts into canonical comparison fields while keeping the clean display form intact.
5. **Quarantine invalid rows, never silently drop or crash the batch:** every rejected row goes to a quarantine table/file with the raw payload, row number, and exact failure reason(s).
6. **Idempotent re-imports:** importing the exact same file twice must produce the exact same database state. Compute a stable per-record deduplication signature (e.g., bank account + `FITID`, or canonical hash of `(date, amount_cents, normalized_description, source_seq)`).
7. **Batch, never row-by-row:** commit in bounded batches with checkpoints/resume points on large files.
8. **No destructive in-place cleanup:** transform into a staging column/table, verify, then swap. `DELETE` without backing up the exact targeted rows is forbidden.

## 2. Standard Pipeline (Staging → Validate → Dedup → Load → Reconcile)

```
Raw file (read-only archive + SHA-256)
  │
  ▼ 1. Profile (encoding, delimiter, headers, types, nulls, sample anomalies)
  ▼ 2. Mapping (system standard imports directly; foreign format saves explicit column→field map + preview)
  ▼ 3. Stage (raw row + line number + import_batch_id)
  ▼ 4. Normalize & Validate
         ├─ Valid   ──► 5. Deduplicate (layered)
         └─ Invalid ──► Quarantine (row + exact reason)
  ▼ 6. Load to target (batched transactions, upsert/insert with batch_id)
  ▼ 7. Closing Reconciliation (counts, sums, date bounds vs source)
```

## 3. Layered Deduplication

Apply deduplication in strict order of certainty — **never silently discard probable duplicates**:

1. **Layer 1 — Exact strong identifier:** identical external ID (`FITID`, invoice key/NFe, CPF/CNPJ, canonical email) → definite duplicate. Skip (or idempotent upsert if update semantics are declared) and increment `skipped_duplicate`.
2. **Layer 2 — Canonical semantic match:** exact match on normalized composite signature (e.g., normalized name + phone + birth date, or date + exact amount + account). Flag or merge only under an explicit, documented rule.
3. **Layer 3 — Fuzzy match (trigram/Levenshtein/token similarity):** only with an explicit threshold **and human review queue**. Present candidate pairs side by side; never auto-merge fuzzy matches silently.

## 4. Closing Report & Reconciliation

Before declaring any import done, verify and report:
- **Reconciliation:** `rows_in_source == inserted + updated + skipped_duplicate + quarantined`. For financial/numeric imports, verify **total sum** and **date range (min/max)** match the source file (accounting for quarantined rows).
- **Privacy hygiene (see `security`):** import logs and summary reports contain **counts, batch IDs, row numbers, and error codes** — never dump raw PII, CPF/CNPJ, emails, or financial lines into application logs.
- **Undo / Rollback:** tag every imported record with `import_batch_id` so a mistaken import can be cleanly audited or reversed before downstream records depend on it.

## 5. Complete Mode Additions

For large files, new external sources, financial data, or high-consequence merges, also include:
- Per-field data-quality metrics (completeness, format validity, outlier bounds) from the profile pass.
- Versioned column-mapping definitions reusable across future files from the same source.
- Reviewed sample of fuzzy-match decisions before running full merge.
- Tested batch-rollback plan before loading into production.
