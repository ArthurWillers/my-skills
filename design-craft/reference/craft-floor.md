# Craft floor

Load this after direction is settled; build without announcing it. A pinned brief or committed visual world overrides anything here except a ban. When the design hook is active, act on its mechanical findings instead of re-auditing them. <!-- rule:skill-craft-floor -->

## Verify

Check these together in each batched look at the render (web: `scripts/design-craft shot <page or url>`). When the app cannot run, start with committed visual-regression goldens or screenshot fixtures; verify target and freshness against current tokens, CSS, components, or assets, resolve conflicts, and compare theme/variant captures.

- **Contrast:** body/placeholder ≥4.5:1, large text ≥3:1. On colored surfaces, tint secondary text from that hue or foreground; never gray. <!-- rule:skill-color-verify-contrast -->
- **Depth:** shadows carry an offset and soft blur; zero-offset colored halos are decoration. <!-- rule:skill-color-no-glow-halo -->
- **Spacing:** tight groups, generous separation, more space above a heading than below it. Check computed values. <!-- rule:skill-layout-spacing-rhythm -->
- **Type:** body measure 65-75ch, display max 6rem, tracking floor -0.04em, balanced headings, clear scale/weight steps. Test real copy at every breakpoint and fix overflow. <!-- rule:skill-typo-floor --> <!-- rule:skill-ban-text-overflow -->
- **Motion:** morph is the default for tracked state/layout changes (250–450 ms, `cubic-bezier(0.22, 0.8, 0.2, 1)` / `cubic-bezier(0.16, 1, 0.3, 1)`, see `reference/morph.md`); only brake is motion without function. Clean interruption from current state, overshoot rare and only on the carrier (never text glyphs). Verify by watching without sound at shipped size (`rest, contact, midpoint, settled, expanded, dismissed`) + `prefers-reduced-motion`. Reach past transform/opacity when smooth. <!-- rule:skill-motion-floor --> <!-- rule:skill-motion-materials-palette --> <!-- rule:skill-motion-no-section-fade -->
- **Icons (filled default):** **filled** is standard (Lucide-style thin outline is a tell to avoid unless pinned by brief). One consistent set in weight/grid; never mix filled and outline on the same screen (exception only if recorded). Glyph ≥18 px in lists, ≥22 px in nav; increase touch target to ≥44×44 px without inflating the glyph. Distinguish icons by shape, not louder color. Icon-only actions need accessible name + label or tooltip in dense lists. Active = filled + color, inactive = filled neutral — never swap filled↔outline for state. <!-- rule:skill-icons-filled-default -->
- **States:** idle, focus, hover, pressed, changing, settled, cancelled, disabled, loading, error, empty (only those the surface uses), plus clean panel close returning focus to the trigger, real content, working controls, responsive layout, and keyboard focus. <!-- rule:skill-floor-shipping -->
- **Browser surfaces:** theme text selection, caret, scrollbars, focus rings, underline offset, and tabular numerals from the palette instead of shipping browser defaults. <!-- rule:skill-craft-browser-surfaces -->
- **Copy:** the product's own language; controls name their action; errors name problem and recovery. Ask before replacing factual copy or adding claims. <!-- rule:skill-copy-design-material -->
- **Coverage:** every brief requirement present and findable within seconds. <!-- rule:skill-floor-brief-coverage -->

## Refuse

Category defaults, not bans (except where marked ban): the brief can earn them; unchosen, rewrite the element.

Page scaffolds:

- Same-size icon+heading+text card grids as page structure; nested cards are always wrong. <!-- rule:skill-ban-identical-card-grids --> <!-- rule:skill-layout-cards-lazy -->
- Hero-metric template: big number, small label, supporting stats, accent. <!-- rule:skill-ban-hero-metric -->
- Kicker or eyebrow above a heading (ban: no brief earns it back; delete the label). <!-- rule:skill-ban-eyebrow-on-every-section -->
- Section numbers (01 / 02 / 03) unless sequence carries needed information. <!-- rule:skill-ban-numbered-section-markers -->
- Modals for tasks needing neither interruption nor protected focus. <!-- rule:skill-reflex-modal-by-reflex -->

Surface habits:

- Gradient text (use weight or size). <!-- rule:skill-ban-gradient-text -->
- Glass and blur as decoration rather than a specific effect. <!-- rule:skill-ban-glassmorphism-default -->
- A bar down one side of a rounded box (one-sided border, inset shadow, or pseudo-element), any color or state. Use a full border, tint, or leading icon/label. <!-- rule:skill-ban-side-stripe-borders -->
- Hard offset shadows (`box-shadow: 4px 4px 0`) outside a genuinely neobrutalist world. <!-- rule:skill-ban-hard-offset-shadow -->
- Sparklines, progress rings, and soft-shadowed rounded rectangles standing in for content. <!-- rule:skill-reflex-decorative-chrome -->
- Monospace as a "technical" costume rather than for code, data, or measurement. <!-- rule:skill-reflex-mono-as-technical -->
- System display faces (Impact, Arial Black, platform sans) as an own-world display voice. Source and self-host a matching face (Google: `scripts/design-craft font-fetch <Family>`); closest installed font is a failure. <!-- rule:skill-ban-system-display-face -->
- Unicode glyphs, emoji, or thin-stroke outline defaults standing in for icons. Use a real **filled** icon library or authored filled SVG in one consistent weight and grid (see Verify → Icons). <!-- rule:skill-ban-glyph-icons -->
- Geometric masks (circle, polygon, radial-gradient cutout) approximating an organic photographic contour; derive an alpha matte or produce a cut-out asset. <!-- rule:skill-ban-geometric-occlusion-mask -->
- Loaded symbols as ornament (ban): emblems tied to militarism, supremacy, or hate movements (e.g. Rising Sun rays, Confederate battle flag, Nazi-era insignia or stylised variants); reach for neutral forms instead. Factual documentation stays as is. <!-- rule:skill-loaded-symbols -->
- Light or dark picked by category instead of the physical use scene (who, where, ambient light). <!-- rule:skill-reflex-theme-by-habit -->

<codex>
- Tracking stops at -0.04em (-0.02 to -0.03em usually reads better). <!-- rule:skill-typo-codex-tracking-repeat -->
- Declare elevation once: border or shadow (no 1px border under a wide soft shadow). Card radii 12-16px; pills for small controls. <!-- rule:skill-codex-elevation-radius --> <!-- rule:skill-ban-codex-ghost-card --> <!-- rule:skill-ban-codex-over-round -->
- Real illustration or none. No sketch-style SVG scenes, `loose-sketch`/`doodle` classes, or `feTurbulence` grain. Crisp geometric vector shapes, diagrams, animated linework, and shaders stay allowed; shaded, perspectived, or figure-bearing illustrations are pictures, not geometry. <!-- rule:skill-ban-codex-sketchy-svg -->
- Backgrounds are surfaces textured only from the subject's world; `repeating-linear-gradient` stripes and two-axis grids need an actual canvas, map, blueprint, or measuring tool under them. <!-- rule:skill-ban-codex-stripes --> <!-- rule:skill-ban-codex-grid-backgrounds -->
- Claims and configuration come from supplied truth; label illustrative values honestly. Naming a concept and then ironizing it is not a claim. <!-- rule:skill-codex-material-honesty --> <!-- rule:skill-ban-codex-x-theater -->
</codex>

The floor holds mechanics, not direction. With every check green, spend the page on the committed world; when torn between refined and committed, commit. <!-- rule:skill-floor-not-ceiling -->
