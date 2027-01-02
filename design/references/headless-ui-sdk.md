# Headless Behavior Reference — Studying `vercel-labs/ui` (UI SDK)

**Hard rule: NEVER install `@ui-sdk/*` as a project dependency.** Use `https://github.com/vercel-labs/ui` (Apache-2.0) strictly as a **reference codebase** to inspect battle-tested headless interaction behaviors (keyboard navigation, focus management, ARIA state machines, dismissal, typeahead, drag/drawer physics) and **re-implement the minimal needed behavior cleanly in Laravel Livewire + Alpine.js + Blade** (respecting `lean`).

## Why Study Before Hand-Rolling

Complex interactive widgets (combobox, command palette, dialog/drawer, roving-tabindex menu, tabs, accordion, popover, calendar, carousel, select) have dozens of subtle edge cases that naive `x-data="{ open: false }"` implementations miss:
- Focus recovery when a focused button unmounts (e.g., clearing a search field).
- Focus trap + focus return to exact trigger on Escape or outside click.
- Nested overlay dismissal order (closing a popover inside a modal must not close the modal).
- Roving `tabindex` vs `aria-activedescendant` (and Home/End/ArrowUp/ArrowDown/PageUp/PageDown wrapping & disabled-item skipping).
- Typeahead buffer reset timing (~500ms) without colliding with Space/Enter selection.
- Pointer vs keyboard modality distinction and scroll-into-view without hijacking page scroll.

## Workflow (Read → Extract State Machine → Rebuild in Livewire/Alpine)

1. **Locate the primitive in `vercel-labs/ui`** (`packages/core/src/components/<widget>/` — e.g., `combobox`, `command`, `accordion`, `calendar`, `carousel`, `checkbox`, `autocomplete`, `avatar`, `button`, plus shared behaviors in `packages/core/src/behaviors/`).
2. **Read its behavior files** (`*-api.ts`, `*-keyboard.ts`, `*-parts.ts`):
   - Extract the **state variables** (open, activeId, selectedValue, focus origin).
   - Extract the **ARIA attributes per slot** (`role`, `aria-expanded`, `aria-controls`, `aria-activedescendant`, `aria-selected`, `aria-haspopup`, `id` wiring).
   - Extract the **keyboard map** (every key, modifier, and disabled-item rule).
   - Extract **dismissal & focus-recovery rules** (outside pointerdown, Escape, blur/focusout, trigger focus restore).
3. **Rebuild cleanly in the project stack (see `lean`):**
   - Visual/open/keyboard state → **Alpine.js** (`x-data`, `@keydown.*`, `x-trap` / `focus()`, `$id(...)` for unique ARIA IDs).
   - Server data / filtering / persistence → **Livewire** (`wire:model`, server actions with re-authorization).
   - Reusable markup & `$attributes->merge(...)` → **Blade component** (`<x-ui.combobox>` etc.).
   - Native HTML first whenever possible (`<dialog>` for modals, `<details>` for simple disclosure, native `<select>` when custom styling isn't needed — see `accessibility.md`).
4. **Verify keyboard + screen-reader behavior** (`accessibility.md`) and zero visual regressions (`browser-verification.md`).
