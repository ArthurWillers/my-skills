---
name: prototyping
description: "Disposable prototypes to answer a specific product, workflow, or UI question before building cleanly. Two modes: Feature Prototype (local uncommitted branch suspending design/security polish to test real usage fast) and Design Prototype (backend-free visual mock using design). Heavy — invoke only when explicitly asked to prototype, spike, test an idea, or compare UI directions. Never use for routine features or production code."
---

# Prototyping

Answer an uncertain product/UX question cheaply before production engineering. **A prototype is a question with code attached — never draft #1 of production.**

## Neighbors
- **Clean rewrite after validation:** `lean` (+ `database`, `security`, `design`). The production builder may read prototype code for lessons, then deletes it completely.
- **Design prototypes:** load `design` + project `DESIGN.md`.

## When NOT to Prototype
Build cleanly (`lean`) directly when the doubt is a small detail, the feature is small/known, or the output is expected to be merged/shipped as-is.

## Common Playbook (Before Writing Any Code)
1. **Written question first:** one crisp question (*"Does inline editing beat a drawer for categorizing 50 transactions in <2 min?"*). No question = sloppy code, not a prototype.
2. **Smallest slice:** cut auth, settings, pagination, edge cases, and polish that don't affect the answer.
3. **Recon real project:** inspect real schema/types/routes/tokens so the test reflects reality.
4. **Expiry & kill criteria up front:** declare lifespan (e.g., end of session / 48h) and what outcome kills vs promotes a clean rebuild.
5. **Review = user using it**, not code review. It only needs to run honestly.
6. **Deliver & STOP:** give run instructions, list what was faked/suspended, show an honest decision table (`Keep & rebuild cleanly | Pivot | Discard`), and wait.
7. **3–5 line learning log BEFORE deleting:** question, what worked, what surprised/broke, decision — then delete the branch/files completely.

## Mode 1 — Feature Prototype (Local Uncommitted Branch)
For questions needing **real app workflow or realistic data volume**:
- Local branch (`git checkout -b proto/<slug>`), realistic dummy/seeded data, fast & cheap.
- Declare suspensions in line 1 (`design`, `security`, `lean` tests/DRY, `database` migration rules).
- Keep 100% local and uncommitted/unpushed; when validated, rebuild on a fresh branch, log learnings, and delete `proto/<slug>`.

## Mode 2 — Design Prototype (Backend-Free Mock)
For **layout, hierarchy, density, or interaction feel** before backend/DB work:
- Single HTML file (CSS + Alpine/JS) or isolated local route (`/prototypes/<slug>`), zero backend/DB writes, realistic copy (never lorem ipsum), honoring `design` + `DESIGN.md`.
- **Default: 1 focused mock.**
- **Optional Variant Mode (~3× token cost — confirm first):** for comparing distinct directions on named axes behind a switcher, load [references/design-variants.md](references/design-variants.md).

## Suspensions & Hard Floor

| Rule | Feature Prototype | Design Prototype |
|---|---|---|
| Visual polish (`design`) | Suspended | Active |
| Security hardening (`security`) | Suspended | N/A (local static) |
| DRY / tests (`lean`) | Suspended | Suspended |
| **Real third-party / prod PII** | **NEVER SUSPENDED (forbidden)** | **NEVER SUSPENDED (forbidden)** |
| **Commit / push / publish / deploy / merge** | **NEVER SUSPENDED (forbidden)** | **NEVER SUSPENDED (forbidden)** |
| **Written question + 3–5 line log before delete** | **NEVER SUSPENDED** | **NEVER SUSPENDED** |
