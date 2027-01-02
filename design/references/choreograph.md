# Choreography (Coordinating Multiple Moving Elements)

Adapted from Emil Kowalski's `choreograph` skill (MIT). Load when two or more elements move in response to the same event (entrances, view swaps, item removal + gap close, multi-part icons/cards). Good choreography is mostly about **cutting moving parts and running the remaining ones together**.

## Hard Rules

1. **One entrance per container.** If a panel or drawer slides in, its contents are already present — never animate a container *and* stagger its children (two layers of waiting).
2. **Never stagger high-frequency or keyboard-triggered UI.** Dropdown rows, command menus, tab panels, and list items opened repeatedly appear together (or instantly).
3. **No uniform stagger.** Equal delays (`i * 100ms`), distances, and durations read like a mechanical metronome. Vary timing and travel by importance (shrinking delays or eased stagger).
4. **Never block interaction.** Controls must be clickable as soon as visible; delayed siblings never hold back an action the user is already reaching for.
5. **Survive interruption.** Re-triggering mid-sequence cancels in-flight animations before starting new ones — never stack runs.

## Step 1 — Cast Every Element Into a Role

Before writing a single delay, assign every moving element a role:

| Role | What it is | Motion treatment |
|---|---|---|
| **Lead** | The one thing the user must notice (title, new view, acted item) | Moves first, travels farthest, settles last |
| **Support** | Secondary content following the lead (subtitle, CTAs, remaining rows) | Shorter travel, tighter timing |
| **Decoration** | Badges, pills, accents, dividers | Opacity fade only — or no motion at all |
| **Static** | Containers whose children move, structural chrome | Does not animate |

If two elements compete to be **Lead**, fix the visual hierarchy first — motion cannot solve a hierarchy problem.

## Step 2 — Choose One Relationship Per Pair

- **Together (default):** same start, same easing family (e.g., removing an item takes it out of flow immediately via `position: absolute` so siblings close the gap *while* it fades — never wait for exit before reflowing; crossfading views in one container runs exit + enter simultaneously).
- **Overlap (stagger):** only when order carries meaning (reading order, cause → effect). Product UI: `30–80ms` steps, total **≤ 300ms** (stagger only the first 4–6 items; let the rest arrive with the last). Marketing/first-run: up to `100–150ms` steps. Follow importance, not raw DOM order.
- **Sequence (wait):** only when simultaneous overlap looks broken (a container morphing *both* width and height between two dense views, or a drawing cause → effect like checkbox box then checkmark). Overlap the handoff slightly so it reads as one gesture, not a queue.
- **Carry:** animate the parent container and let children ride along instead of tuning each child separately.

## Step 3 — Sync, Scale & Direction

- **Sync secondary accents to the moment that matters:** sync bursts/sparkles/lines to the **last ~20% of the lead's timeline** (`0.7–0.9`), with the primary accent first and secondary accents `~40ms` behind (also used by `icons`). Sync reactions to the exact event (click pulses on click, not hover).
- **Scale by change size:**
  - Container resize crossfades scale duration with delta: `clamp(150ms, Δheight / 500, 270ms)`.
  - Smaller elements need slightly more bounce to feel alive; large panels need less or zero bounce.
- **Direction matches mental model:** Forward slides new content in from right (old leaves left); Back reverses. Exits are **simultaneous, shorter, and simpler** (never reverse-stagger items out) and leave along the axis they entered.
- **Idle / attention loops (rare):** wait `~2.5s` before first run, repeat rarely (`~6s`), stop immediately on interaction, and resume only after reset completes.
- **Reduced motion:** collapse choreography — drop delays and spatial travel, keep opacity so the group appears cleanly together.
