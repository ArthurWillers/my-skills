# Laws of UX — Practical Heuristics

Source: [lawsofux.com](https://lawsofux.com/) (Jon Yablonski). Use these psychological and perceptual principles as objective UX guardrails during `shape`, `new-work`, `critique`, `audit`, `distill`, `layout`, and `onboard` — independent of aesthetic style.

## Interaction & Effort

- **Jakob's Law:** Users spend most of their time on other products and expect yours to work the same way. Reuse familiar navigation, shortcuts, and control patterns; innovate only where it delivers clear value.
- **Fitts's Law:** Time to acquire a target depends on its distance and size. Make primary actions large enough to hit reliably (≥44×44px touch targets), place related controls close together, and separate destructive actions.
- **Hick's Law:** Decision time grows with the number and complexity of choices. Minimize simultaneous options, break complex tasks into steps, highlight a recommended default, and avoid overwhelming menus.
- **Doherty Threshold:** Productivity soars when system response stays under 400ms. Keep interactions snappy; when work takes longer, show immediate feedback (optimistic UI, skeleton, progress bar) so the interface never feels frozen.
- **Postel's Law (Robustness):** Be liberal in what you accept and conservative in what you output. Tolerate varied user input formats (phones, dates, whitespace, casing), validate forgivingly, and return clear, predictable states.
- **Tesler's Law (Conservation of Complexity):** Every system has irreducible complexity that either the system or the user must absorb. Shift complexity into code (smart defaults, inference, auto-formatting) instead of exposing raw knobs — without hiding controls power users genuinely need.

## Memory, Flow & Motivation

- **Miller's Law & Chunking:** Working memory holds ~7 (±2) chunks at once. Group related content into small, scannable chunks (forms, tables, nav groups, card metadata) instead of flat walls of items.
- **Cognitive Load:** Minimize extraneous mental effort (clutter, inconsistent labels, competing focal points) so users spend attention on their actual goal.
- **Serial Position Effect:** People remember the first and last items in a sequence best. Place the most important navigation items or actions at the start and end of lists and bars, and keep less critical items in the middle.
- **Goal-Gradient Effect:** Motivation rises as users get closer to finishing. Show concrete progress (steps remaining, completion state) and give an early sense of momentum on multi-step flows.
- **Zeigarnik Effect:** Incomplete tasks stay salient in memory. Use clear progress indicators, draft states, and checklists to help users pick up where they left off without nagging.
- **Peak-End Rule:** Users judge an experience mainly by its emotional peak and its ending. Pay extra attention to the highest-stakes moment (checkout, publish, destructive confirmation) and the completion/confirmation state.

## Visual Perception (Gestalt)

- **Law of Proximity:** Elements placed close together are perceived as related. Use tighter spacing within a group and wider spacing between groups (more space above a heading than below it).
- **Law of Similarity:** Elements sharing visual traits (color, shape, size, typography) read as part of the same group or function. Keep interactive affordances visually consistent and distinct from static labels.
- **Law of Common Region:** Elements inside a shared boundary (card, panel, subtle background) read as a single unit. Use boundaries sparingly so regions clarify structure rather than adding box noise.
- **Law of Uniform Connectedness:** Visually linked elements (lines, connectors, matching accents, containers) are perceived as more related than unlinked ones. Use explicit connectors for flows, timelines, and parent-child relationships.
- **Law of Prägnanz:** People interpret complex visuals in the simplest possible way. Favor clean, unambiguous geometry and clear hierarchy over intricate visual puzzles.
- **Von Restorff Effect (Isolation):** Among similar items, the visually distinct one stands out and is remembered. Reserve strong visual contrast for the single primary action or critical alert — if everything is highlighted, nothing stands out.

## Simplicity & Judgment

- **Aesthetic-Usability Effect:** Users perceive visually polished interfaces as easier to use and forgive minor friction — but polish never substitutes for broken usability or missing functionality.
- **Occam's Razor:** Between competing layouts or flows that solve the same problem equally well, pick the one with fewer elements and assumptions.
- **Pareto Principle (80/20):** Most user value comes from a small fraction of features. Prioritize the core 20% of tasks in primary layout and navigation; tuck rare edge-case controls into secondary menus.
- **Parkinson's Law:** Tasks expand to fill available time. Trim unnecessary steps, prefill known data, and keep forms and workflows as short as the task allows.
