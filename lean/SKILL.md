---
name: lean
description: "Lean engineering constitution with strong DRY and safe early abstraction: minimal complete scope, early abstraction on clean contracts (UI primitives & domain rules), wrong-abstraction eject button, Chesterton's Fence, Rule of 500, and real verification gates. Apply to any coding, refactoring, component, or dependency decision. Text-only: never creates scripts, hooks, or state files."
---

# Lean (Constitution)

Assumed by every sibling skill. **Minimal complete scope, strong DRY, safe early abstraction, simplest code solving the whole problem.** Text-only (never creates scripts, hooks, or state files). Close every coding reply with 1–2 lines noting anything skipped/unchecked and remaining risk.

## Neighbors
- Siblings assume `lean` without repeating it.
- Uncertain UX/product workflow needing a throwaway experiment → `prototyping` (Decision Playbook below).
- Laravel / Livewire / Blade / Alpine layering & verification (Pest, Pint, Larastan) → [references/laravel-web-stack.md](references/laravel-web-stack.md).

## 1. Before Writing Code
- **Read first, reuse first:** inspect touched & sibling code; reuse existing helpers, components, Actions, enums. Never invent a new top-level dir/architecture without approval.
- **Check installed versions** (lockfile/manifest) before using APIs.
- **Map blast radius:** grep all callers before changing signatures/props/routes or fixing bugs; fix once at the root.
- **Chesterton's Fence:** never delete/rewrite code until you know *why* it exists (`git blame`, callers, edge cases).
- **Minimal complete scope:** skip unrequested features/knobs (note in 1 line what was skipped). Never add a dependency for a handful of lines.

## 2. Strong DRY × Safe Early Abstraction
DRY unifies **shared knowledge/decisions that change for the same reason** — not unrelated forms that happen to share field names (share UI primitives, keep workflows separate).
- **Abstract on 1st use:** UI primitives (button, input, badge, card, modal, alert, field); domain components with clear contracts (money display, status badge); single domain rules/constants (money in integer cents, financial math, eligibility, policies).
- **Wait until 3rd use:** private backend glue or single-endpoint flow with no standalone domain rule.
- **Keep inline:** screen-specific layout needing conditional flags; pass-through wrappers adding no rule/contract; interfaces with 1 real implementation (create only at 2+).
- **Eject button:** the moment one caller forces a boolean flag (`$isAdmin`, `$compact`, `$fromModal`) or caller-specific `if`, **stop** — inline back and re-extract only the genuinely shared core.
- **Specifics inside:** callers express intent; edge handling lives inside the well-named abstraction.

## 3. Refactoring Discipline
- **One verifiable step at a time:** change → run tests → green → next. Never bundle unrelated refactors with features/fixes.
- **Rule of 500:** mechanical refactors `> 500` lines → write a deterministic script/codemod instead of manual edits.
- **Refactor note:** 1 line in commit/PR summary explaining *why* it was safe and what invariant held.
- **Parse at boundary, pure core:** convert raw input to typed DTOs/VOs/enums at the edge; isolate pure logic from I/O; guard clauses over deep nesting; never swallow errors with empty `catch`.
- **Comments:** 1-line *why*, never *what*. Mark intentional shortcuts with `shortcut: <limit>, <upgrade trigger>`.

## 4. Decision Playbook
1. **Question:** state the exact open decision in 1 sentence.
2. **Evidence:** inspect code/data/metrics first; if only real usage or a visual mock can answer, hand off to `prototyping`.
3. **Record:** capture choice + trade-off in 2–3 lines (commit, ADR, or `DESIGN.md`).

## 5. Never Cut
Never trade away boundary validation, data-loss error handling, a11y, `security` checks, or requested scope for brevity. Fix structural perf bugs immediately (N+1, unbounded lists, `SELECT *` on wide tables, sync heavy work); measure before complex caches/indexes (`database`).

## 6. Verification & Modes
- **Real evidence only:** prove via actual test/formatter/static-analysis output — never claim passing unrun or weaken tests.
- **Right-sized tests:** focused tests for non-trivial logic (branching, loops, parsers, money, security, domain rules); skip ceremony on trivial edits.
- **Mechanical rules belong in tools** (linter/formatter/static analysis/arch tests) — propose missing gates without installing unapproved packages.
- **Modes:** default (active) · `questiona lean` (challenge unnecessary scope before coding) · `para lean` / `modo normal` (pause until re-invoked).
