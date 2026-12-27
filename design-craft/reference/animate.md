> **Additional context needed**: performance constraints.

Use motion to explain state, relationship, and hierarchy, or to create one authored moment the surface has earned. Decoration without purpose is animation debt.

The default thesis is maximum morph — see [morph.md](morph.md), which overrides generic Operate motion brakes.

---

## Visitor mode

- **Persuade + Experience:** motion may carry the voice. Prefer one rehearsed focal sequence to repeated section reveals.
- **Operate + Read:** follow [morph.md](morph.md) (perceptible 250–450 ms morph on tracked state/layout changes; only brake is motion without function). No decorative page-load choreography.
- **Native (`ios` / `android` / `adaptive`):** follow the Motion section of [ios.md](ios.md) or [android.md](android.md), including the platform's Reduce Motion behavior. Do not apply the web tooling below.

## Find the job

Inspect the existing motion language, interaction states, target devices, and performance budget. Find only the places where motion would:

- acknowledge an action;
- make a state change or spatial relationship legible;
- preserve continuity through navigation or layout change;
- direct attention at a meaningful moment;
- embody the selected visual world.

Ask only when a material constraint cannot be inferred. Do not animate a static area merely because it exists.

## Set the motion thesis

Write a short plan before implementation. Complete this sentence before choosing an easing curve:

> When the person ___, the ___ moves from ___ to ___ because ___, leaving ___ visible.

- **Focal moment:** the one sequence or interaction that deserves authorship, if any.
- **Anchor:** what stays still while the rest changes (title, avatar, selected item, or control).
- **Continuity:** the state, layout, or navigation changes that need explanation.
- **Feedback:** the controls and outcomes that need acknowledgment.
- **Exit:** how the person reverses, dismisses, corrects, or repeats the action.
- **Budget:** which effects may be expensive and how often they run.

Use one main movement per beat; add supporting motion only when it explains direction, contact, hierarchy, or completion, and let the result settle before starting the next action. Run the **Swap test** and **Freeze test** (`0%`, `35%`, `70%`, `100%`) from [shape.md](shape.md#phase-2-resolve-the-design-direction) before coding.

The focal moment must come from this product and surface concept. A generic fade-and-rise, hover lift, parallax layer, or scroll reveal is not a thesis.

## Choose material by meaning

Transform and opacity are reliable foundations, not the entire palette. Choose properties for what the transition communicates:

- **Continuity and relationship:** shared-element motion, FLIP-style transforms, view transitions, or deliberate spatial movement.
- **Focus and depth:** bounded blur, filter, backdrop, light, or shadow changes.
- **Reveal and composition:** masks, clip paths, cropping, or controlled occlusion.
- **Material and energy:** color, gradient position, texture, distortion, or shader effects when the world and runtime support them.
- **State and feedback:** the smallest change that makes cause and result unmistakable.

Do not stack techniques for spectacle. One strong material idea, carried through the focal sequence and quiet supporting states, is usually enough.

Sibling stagger is appropriate when a list appears as a list. Cap the total delay, and never reinterpret every scrolled section as a staggered list.

## Timing and easing

Use the single unified timing and easing table in [morph.md](morph.md#timing--easing) (core perceptible morph `250–450 ms`, press `90–150 ms`, icon/color `160–240 ms`, label roll `240–280 ms`, hover follower `200–320 ms`, tab/panel `350–550 ms`, object unfold `480–780 ms`, reading hold `0.8–2.5 s`).

Start with `cubic-bezier(0.22, 0.8, 0.2, 1)` (or `cubic-bezier(0.16, 1, 0.3, 1)`) for confident settle and `cubic-bezier(0.4, 0, 0.2, 1)` for local swaps. Keep overshoot rare and only on the carrier (never the text glyph); if it feels rubbery, remove overshoot first. If motion feels slow, cut dead time before speeding it up. Exit faster than entrance. Stagger `25–45 ms` per list item (cap `~200–250 ms`) and `45–85 ms` between related structural layers. Long feedback feels like latency.

## Hover

Hover motion never moves a neighbor or takes its pointer target. Keep the hovered element still and let a child carry the motion (`.card:hover .card-surface { transform: translateY(-2px) }`). An element that moves itself slides out from under a pointer near its edge and flickers. For row/list previews, let a single rounded highlight follow the pointed row by interpolating position and size from its current bounds, updating foreground contrast as it passes and restoring the selected row on leave. Optional previews wait for the pointer to settle: for a CSS reveal, set `transition-delay` on the hover state only, so leaving is not delayed.

## Implement to the runtime

- Use CSS transitions and keyframes for declarative state and bounded sequences.
- Use Web Animations API or the project's existing motion library for interruption, sequencing, and dynamic values.
- Use View Transitions or shared-element techniques when continuity across states is the point.
- Use scroll-driven motion only when the scroll relationship itself carries meaning, with a robust fallback.
- Do not add a dependency for an effect the existing stack can express cleanly.

Keep content visible in the default state so failed scripts do not hide the page. Avoid casually animating layout-driving properties such as `width`, `height`, `top`, `left`, and margins; use FLIP, transforms, or grid techniques when appropriate. Bound blur, filter, shadow, canvas, and shader work to isolated regions. Apply `will-change` only during known animation. Measure on target viewports and devices rather than assuming transform means fast.

## Accessibility and control

Respect autoplay and sound preferences. Any nonessential loop must stop when offscreen or hidden.

Every web animation needs a `prefers-reduced-motion` path with a static, legible view and manual navigation. Remove or reduce spatial movement while preserving opacity, color, and state transitions that carry meaning. Autoplay or nonessential loops must never fight manual exploration. Reduced motion means fewer and gentler animations, not disabling all motion; feedback that confirms an action should remain legible.

## Verify

Watch implemented motion **without sound, at shipped size** — screenshots alone never approve motion. Inspect **rest, contact, midpoint, settled, expanded, dismissed, and loop-boundary** frames; overlap, accidental clipping, and visible resets are failures.

On the web, capture implemented motion before calling it smooth. Use the skill-internal measuring verb (not a separate user command), once normally and once with reduced motion, with the same URL, interaction, and region:

```sh
scripts/design-craft motion-capture '<url>' --click '<selector>' --region '<region-selector>' --out-dir .impeccable/review/motion/normal
scripts/design-craft motion-capture '<url>' --click '<selector>' --region '<region-selector>' --reduced-motion --out-dir .impeccable/review/motion/reduced
```

For keyboard or multi-step interactions pass `--steps <json-file>` instead of `--click`, such as `[{"click":"#toggle"},{"press":"Enter"}]`; steps are click, hover, press (navigation keys), and wait (milliseconds). Capture each entrance and exit separately: for an exit, `--setup <json-file>` runs the same kind of steps and lets them settle before the first frame, such as opening the panel whose close is under review. The fixed capture points are before, first animated, evenly spaced middle, last animated, and settled frames. Inspect each directory's frame PNGs, `filmstrip.png`, and `report.json` before sending it: blank, wrong-region, stale, or missing evidence requires recapture. The report's limitations are unmeasured checks, not a clean result. Never judge motion by a single element or a single screenshot.

Spawn the shipped `design-craft-motion-reviewer` fresh (`design_craft_motion_reviewer` in Codex; `/design-craft-motion-reviewer` in Grok Build; on GitHub Copilot say "Use the design-craft-motion-reviewer agent"), with no forked conversation history. Pass the original request, the motion thesis above, both capture directories (plus entrance and exit captures where applicable), DESIGN.md's motion rules if any, and the craft-floor reference path. The reviewer has no browser and reviews only the provided evidence. Never read its agent definition before spawning; the harness loads it. Wait with one long timeout; verify a disposition-first return with `continuity`, `craft`, `reduced_motion`, `material_fixes`, and `keep`. Respawn an empty or incomplete return once with the same packet. Only when the harness has no subagent capability, run a separate fresh pass from [degraded/motion-reviewer.md](degraded/motion-reviewer.md), and disclose the substitution at finish.

Act on the disposition. **recapture:** repair the named evidence and request a full review; invalid evidence binds no verdict. **fix:** apply the ordered material fixes in one batch, recapture normal and reduced motion over the same files, and continue the same reviewer for a verdict pass scoring each fix resolved, partial, or unresolved. Without continuation, pass the prior findings and new captures to a fresh reviewer. **ship:** report that word at the scope the reviewer actually checked. Two rounds maximum (initial review, then post-fix verdict); stop if a round resolves nothing. Report remaining fixes or missing evidence honestly at the ceiling; never turn a partial or unresolved verdict into a claim of smoothness.

- The focal motion is specific to the selected world and surface.
- Every supporting animation explains feedback, state, or relationship.
- Interruption and rapid repeat clicks start from the current visible state and cancel stale timers/callbacks; pointer cancellation works cleanly.
- Closing panels/pickers returns focus to the trigger with no layout jump, stray selection, or accidental reopen.
- In dashboards, the filter/control animates before the chart/data updates.
- Desktop, mobile, and keyboard paths remain usable.
- The `prefers-reduced-motion` path delivers a static, legible view with manual navigation without erasing meaningful feedback or state changes.
- Expensive effects stay smooth on the target device.
- Removing an animation would lose meaning or authored character, not merely decoration.

When motion earns its place, hand off to `/design-craft polish` for the final pass.
