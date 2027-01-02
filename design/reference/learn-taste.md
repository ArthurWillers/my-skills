# Learn Taste — Turning Session Corrections Into Project Rules

Adapted from Emil Kowalski's `learn-taste` skill (MIT). Invoke explicitly when the user asks to save taste/style lessons from a session. **Never edits component code — only proposes rules for `DESIGN.md` or lint checks, then stops for approval.**

## Hard Rules

1. **Only the user's taste.** Every proposed rule must trace to something the user actually said, edited, reverted, or confirmed in the session — never add generic advice.
2. **Never invent a `Why`.** Use the user's reason verbatim when given; if missing, propose a candidate marked `*inferred*` for confirmation.
3. **Propose, then stop.** Write nothing until the user explicitly replies `write all` or `write 1, 3`.
4. **A mechanical check beats a prose sentence.** If a violation is statically detectable (banned CSS value, raw hex instead of token, forbidden property), propose a lint/audit check *plus* a 1-line rule explaining why.
5. **Write for a future agent with zero session context.** Name the component class, exact token/value, and file — never "like we discussed earlier."

## Workflow

1. **Collect corrections** from the session across five signals: explicit correction, silent user edit, repeated nudges (record final landing value), revert/rejection, or confirmed non-obvious choice. Skip functional bugs and one-off screen copy.
2. **Filter:** ask *"Would a fresh agent building a different component in this repo make the same mistake?"*
   - No → skip.
   - Covered by existing `DESIGN.md` rule → tighten existing rule (concrete number/token/"never") instead of duplicating; if contradictory, surface the conflict.
   - Statically matchable → mark as lint/check candidate.
3. **Generalize to the component class** (not a single card instance, not an over-broad universal ban) with strict wording (`always` / `never` + exact token/value). Self-test: reading *only* the rule and its `Why`, would a fresh agent produce what the user wanted?
4. **Target file:** project root `DESIGN.md` under matching section (`Surfaces · Color · Typography · Spacing & layout · Motion · Interaction · Copy`). Format:
   ```md
   - **Raised surfaces (cards, popovers, menus) use `shadow-raised`, never a solid border.**
     Why: solid borders look flat and heavy; semi-transparent shadows adapt cleanly to both themes.
     <!-- YYYY-MM-DD: "<exact user quote or edit>" -->
   ```
5. **Present proposal and stop:**
   - Table: `# | You said | Rule | Why | Where`
   - Questions (each `*inferred*` why or scope ambiguity)
   - Conflicts / Check candidates / Skipped list
   - Close with: *"Say `write all` or `write 1, 3`, and confirm any inferred whys."*
