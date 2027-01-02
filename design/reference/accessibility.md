# Practical Accessibility (WCAG 2.2 AA)

Single authoritative accessibility chapter for `design`. `audit.md` scores, `harden.md` hardens, `motion-rules.md` / `morph.md` handle motion — the WCAG rules and test method live here. Usability first: good accessibility is clear UI for everyone, never a bolted-on layer.

Two hard prohibitions:
- **Never ship accessibility overlays/widgets** (floating "fix my site" toolbars). They break real assistive tech.
- **Never claim legal compliance.** Report exactly what was tested, how, and what remains untested.

## Method: Automated Tools Catch ~30%, Humans Catch ~70%

Static scanners (`scripts/audit.py` E50–E57, axe, Lighthouse) catch missing `alt`, computable contrast, missing labels, and invalid ARIA. Focus order, screen-reader announcements, and error clarity only appear when used:
1. **Automated scan:** run `python3 -I scripts/audit.py <target>` (E50–E57) + Lighthouse/axe on rendered output. Fix in source templates/components.
2. **Keyboard walk:** Tab start to finish without a mouse. Visible focus? Logical reading order? Enter/Space activate, Escape closes, arrows work in tabs/menus/lists? Zero focus traps; panels return focus to their trigger.
3. **Screen reader:** test headings, landmarks, links, primary form submit + error + dynamic update (NVDA/VoiceOver/TalkBack).
4. **Visual stress:** 200% zoom, 320px width reflow, measured contrast, `prefers-reduced-motion: reduce`, light & dark modes.

Always separate reports into: **tool-checked** × **human-checked (browser + AT pair)** × **not checked**.

## Semantics Before ARIA

First rule of ARIA: **don't use ARIA when native HTML exists.** `<button>` over `<div onclick>`, `<a href>` for navigation, `<label>` for inputs, `<main>`/`<nav>`/`<header>`/`<footer>`, ordered `<h1>`–`<h6>`, `<table>` for tabular data, `<dialog>` for modals. Use ARIA only for patterns HTML lacks (tabs, combobox, tree) — and implement the **full** ARIA + keyboard contract (see `headless-ui-sdk.md`). Half-ARIA is worse than none.

Common traps:
- Redundant roles (`<button role="button">`, `<nav role="navigation">`) → flagged by **E55**.
- `aria-label` on generic non-interactive `<div>` (ignored by most screen readers).
- `aria-hidden="true"` on a focusable element or ancestor of one (**E55**).
- Decorative icon inside a labeled button → `aria-hidden="true"` on the SVG; icon-only button → mandatory accessible name (**E52**).
- **Dynamic updates (Livewire/Alpine):** mount an empty `role="status"` (polite) or `role="alert"` (interrupting error only) live region in the DOM *before* injecting status text; visual toasts without a live region are invisible to screen readers.

## Keyboard & Focus

- Everything clickable is keyboard-focusable and activatable; never hover-only.
- **Tab order = reading order.** Positive `tabindex` is forbidden (**E54**). Use `tabindex="0"` only to make custom controls focusable, `tabindex="-1"` for programmatic focus.
- **Always visible focus (2.4.7):** theme-colored `:focus-visible` ring with ≥3:1 contrast; never `outline: none` without a replacement (**E56**).
- **Focus not obscured (2.4.11, WCAG 2.2):** sticky headers/bottom bars must not cover focused elements — set `scroll-padding-top` / `scroll-margin-top` to match fixed header height.
- **Skip link** ("Skip to content") on pages with substantial navigation. Single-character shortcuts (e.g. `/`) must not fire while typing in inputs.

## Targets, Gestures & Dragging

- WCAG 2.2 AA minimum target: **24×24 CSS px** (2.5.8). **House floor remains ≥44×44px on touch** (48px on Android); expand hit area around 18–22px icons without inflating the glyph.
- **Dragging alternatives (2.5.7):** reorder, sliders, kanban, and swipe actions must provide single-pointer / keyboard alternatives (move up/down buttons, numeric input).

## Measured Contrast (Never Guessed)

- **4.5:1** normal text (including placeholders); **3:1** large text (≥24px, or ≥18.66px bold) and meaningful UI components/icons/focus rings. Disabled state is the only exemption (still recognizable).
- Pocket reference on white: `#767676` = 4.54:1 (pass); `#777777` = 4.48:1 (fail). Measure rendered contrast across light, dark, hover, focus, and error states (**E57** checks co-declared hex pairs statically).
- **Never color alone:** pair errors with text/icon, active states with shape/weight, inline links with underline or distinct styling.

## Forms

- **Visible associated `<label>`** on every input/select/textarea (**E51**). Placeholders are not labels.
- **`:user-invalid` / `:user-valid` (CSS-only post-interaction feedback):** style validation states with `:user-invalid` / `:user-valid` instead of bare `:invalid` so fields never shout red errors before the user interacts with them.
- Bind hints and errors with `aria-describedby` and `aria-invalid="true"`; move focus to error summary or first invalid field on failed submit; **never clear user input on error**.
- Set `autocomplete` (`name`, `email`, `tel`, `current-password`, `one-time-code`) and mobile `inputmode`; group radios/checkboxes in `<fieldset>` + `<legend>`.
- **Accessible authentication (3.3.8):** never block paste in password/OTP fields; support password managers/passkeys; no cognitive-puzzle-only CAPTCHA. Do not re-ask already-provided data in the same flow (3.3.7).

## Media, Motion, Zoom & Page Structure

- **Images:** informative `alt` describes meaning in context; decorative uses `alt=""` (omitting `alt` is **E50**); functional links name the destination/action. Captions for video speech, transcripts for audio; never autoplay sound; never flash >3×/s.
- **Zoom & Reflow:** 200% zoom without content loss (1.4.4), 320px reflow without horizontal scroll (1.4.10), never `user-scalable=no`. Respect `prefers-reduced-motion: reduce` (`motion-rules.md`).
- **Page:** valid `<html lang="...">` (**E53**), unique descriptive `<title>`, single `<h1>`, non-skipped heading hierarchy, descriptive link text (no repeated "click here"), consistent navigation across pages.
