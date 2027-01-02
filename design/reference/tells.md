# AI-Generated UI Tell Catalog

Classes:
- **A · template signature:** one occurrence justifies a fix.
- **B · default system:** matters when 2+ appear together.
- **C · weak alone:** act only alongside A or B on the same page.

IDs match `scripts/audit.py` output (`A*`, `B*`, `C*`, `E*`).

## A · Template Signatures

| ID | Tell | Signal / code | Why it gives AI away | Fix | Legitimate exception |
|---|---|---|---|---|---|
| A1 | Eyebrow above heading | Small uppercase wide-tracked label above `h1`/`h2` (`uppercase tracking-widest text-xs`, `.eyebrow`, `.kicker`, often with `—`/`•`/`✨`). | Cheap SaaS template hierarchy without content work. | Cut; move real metadata (category, date, section #) to breadcrumb, meta row, or title. | Editorial category above headline, numbered docs; never every section. |
| A2 | Gradient headline word | 1–2 headline words in gradient (`bg-clip-text text-transparent bg-gradient-to-*`). | Default startup emphasis cliché. | Solid headline color; emphasize with copy, weight, size, or imagery. | Brand identity is literally a gradient. |
| A3 | Bicolor headline | Dark headline with last 1–3 words in accent (`<h1>...<span class="text-primary">`). | "Sober" sibling of A2. | Single-color heading. | Once in editorial/hero logo lockup with clear reason. |
| A4 | Display serif + italic tail | Display serif (`Playfair`, `Instrument Serif`, `Fraunces`, etc.) with last 1–2 words italic on beige/cream/olive pastel. | Second AI template ("editorial/calm" default). | Use serif only if content/brand earns it, without italic trick or preset beige palette. | Brand font, or real editorial italic (work titles, foreign terms). |
| A5 | Colored side/top stripe card | 3–4px colored bar on left/top of cards (`border-l-4`, `border-t-4`, inset shadow). | Cheap differentiation without structure. | Plain card; use grouping, headings, or proper DS alert with icon+text. | Consistent DS semantic alert/status component. |
| A6 | Decorative quote block | Giant `“` or striped `<blockquote>` wrapping invented marketing copy. | Filler to break page rhythm. | Real attributed quote (person, role, source) or move to plain copy / cut. | Real attributed quote. |
| A7 | Fake pulsing "live" dot | Badge "● Live / Available now" with `animate-ping`/`animate-pulse` and no real-time feed. | Simulates life/urgency without live data. | Cut; pulse only when actually live. | Real-time status page, live stream, active ops monitor. |
| A8 | Hero sparkle pill | Small pill above hero (`✨ New: AI powered`, `rounded-full` + `Sparkles`). | Hero version of A1. | Cut; real news gets a dated announcement bar or concrete sentence. | Real dated release announcement with link. |
| A9 | Emoji as icon | `🚀 ⚡ ✨ 🔒 📊` used for feature icons, bullets, buttons. | Zero-import stand-in for real icons. | Real **filled** icon set (see `craft-floor.md`) or no icon. | Informal brand voice (sparingly) or user-generated content. |
| A10 | Default Tailwind purple/indigo | `violet-500/600`, `indigo-500/600`, `purple-*`, purple glow on dark. | Tailwind/shadcn docs default, now "the AI color". | Brand/product/photo-derived accent, used sparingly. | Brand is genuinely purple (use exact brand hex). |
| A11 | 3-step numbered circles | 3 columns with `1/2/3` circles + one-word titles ("Configure. Build. Ship."). | Generic SaaS filler fitting any product. | Show real product screenshots, short video, or concrete example; cut if obvious. | Truly sequential non-obvious process with specific steps. |
| A12 | Glassmorphism | Translucent blurred cards (`backdrop-blur-*`, `bg-white/10`) over blobs/gradients. | Disguises missing imagery. | Solid surfaces; blur only over real photo/video/content. | Native OS material language (macOS/iOS). |
| A13 | Fake-clickable card | Static `div` with `hover:-translate-y-1`, `hover:scale-105`, `cursor-pointer` and no link/action. | Blanket hover applied everywhere. | Hover only on interactive elements; make it a real link or remove hover. | Never without an action. |

## B · Default System

| ID | Tell | Signal / code | Fix |
|---|---|---|---|
| B1 | SaaS template for any business | Abstract hero + 2 CTAs + "no credit card" + logos + 3-col features + 3-tier pricing + FAQ on non-SaaS sites. | Match the real site type (bakery: menu/hours/location; agency: work/team/contact; gov: services/search). |
| B2 | Pasteurized card grid | 3–6 identical `rounded-xl border p-6` cards (icon tile + title + 2 lines) or arbitrary bento grid. | Let content choose form: list, table, asymmetric hierarchy, real screenshot, or prose. |
| B3 | Icon in tinted square tile | Icon inside `rounded-lg bg-primary/10 p-2` on every card/feature. | Loose icon when it aids scanning; drop icon when it doesn't. |
| B4 | Missing imagery | Text, icons, gradients, and cards only — zero photos, screenshots, or data visuals. | Real photos/screenshots/charts; if unavailable, explicit placeholders and flag it. |
| B5 | Pill/over-rounded everything | `rounded-full` or `rounded-2xl/3xl` on buttons, tags, inputs, cards, tabs alike. | Small radius scale (e.g., 0/4/8 or 8/12); reserve pill for one role at most. |
| B6 | Background gradients / glow / neon | Blobs, mesh/radial gradients, `blur-3xl` orbs, neon glow (`box-shadow: 0 0 40px`), SVG wave dividers. | Solid surfaces; color comes from imagery or data (exception: brand or data scale). |
| B7 | Generic decorative motion | Every section fades up on scroll (`whileInView`, `data-aos`), static marketing numbers count `0→N`, infinite marquees, identical hover lifts. | Use purposeful motion (`morph.md`): state morph, filter reflow, collapse on delete, rolling live numbers, short list stagger; static content enters still. |
| B8 | Out-of-the-box library theme | Unmodified shadcn/zinc/slate defaults, identical radii/shadows/sidebars. | Apply project tokens (color, type, radius, density); use libraries for behavior/a11y, not default look. |
| B9 | Monotonous section rhythm | Same padding, max-width, centered heading, alternating light/gray bands throughout. | Content-driven rhythm: left-aligned default, varied proportions, full-bleed breaks when earned. |
| B10 | Floating tilted device mockup + fake UI | 3D tilted laptop/phone surrounded by floating fake toasts ("+32% this month"). | Large, straight, legible real product screenshot with plausible data (or clean mobile frame without floating clutter). |
| B11 | Template copy | Abstract headlines, "All in one place", "No credit card", generic social proof, uppercase "LEARN MORE →". | Specific product language (see `clarify.md`). |

## C · Weak Alone (act when paired with A/B)

| ID | Tell | When to act |
|---|---|---|
| C1 | Default sans (`Inter`, `Geist`, `Plus Jakarta`, `DM Sans`, `Manrope`) + "minimalist" heading | Alongside A/B; a good sans can still be right. |
| C2 | Arbitrary colors / too many font families | When no system governs them. |
| C3 | Identical soft shadows everywhere | Alongside B2. |
| C4 | Uppercase arrow CTA (`LEARN MORE →`) | Alongside A1. |
| C5 | Carousel with pill-expanding active dot | When carousel hides important content. |
| C6 | Colored-circle checkmarks in lists | Alongside B2/B11. |
| C7 | Friction-zero microcopy under CTA ("No credit card · Cancel anytime") | Alongside B1. |
| C8 | Navy-black dark mode with washed gray text as sole option | Alongside B6. |
| C9 | Theme toggle on a landing navbar | When nobody asked for it. |

## E · Extended Unslop Catalog

### Hero, Surface & Rhythm (E1–E14)

| ID | Tell | Signal / code | Fix | Exception |
|---|---|---|---|---|
| E1 (A) | Hero atmosphere strip | Mono/uppercase abstract nouns (`BRAND · MOTION · SPACE`) on hero edge. | Empty edge or one concrete product fact. | Never as default. |
| E2 (A) | Scroll cue | "Scroll to explore" or `animate-bounce` chevron/mouse. | Cut; page already scrolls. | Never. |
| E3 (A) | Blinking cursor on static text | `@keyframes blink` caret in headline or fake terminal. | Caret only in editable fields/real terminals. | Real input/terminal. |
| E4 (A) | Hero version/status pill | `BETA`, `V0.6`, `EARLY ACCESS` in hero outside a launch brief. | Move to nav/changelog link. | Dated launch announcement. |
| E5 (A) | Unrelated time/weather chip | Live clock or city/temperature chip unrelated to the product. | Cut. | Location/travel/weather product. |
| E6 (B) | Decorative grid/dot background | Graph paper or `radial-gradient` dots fading with `mask-image` behind non-canvas UI. | Solid surface, real image, or whitespace. | Measuring/canvas tool with crisp grid. |
| E7 (B) | Decorative section numbers | `01`, `02`, `03` on non-sequential sections. | Number only ordered steps. | Real sequential steps. |
| E8 (B) | Unsourced stat row | 3+ huge numbers (`99%`, `2.4M`, `150+`) with tiny labels below hero. | One real attributed metric with context, or cut. | Real attributed metric. |
| E9 (B) | Spring/bounce in routine UI | `animate-bounce`, `easeOutBack`, overshoot `cubic-bezier` (`y1`/`y2` <0 or >1) in dialogs/menus/chips. | Clean ease-out settle once; if earned, apply overshoot only to the carrier, never the text glyph (**E49**). | Explicitly playful brand (never dialogs). |
| E10 (B) | Mid-page theme flip | Light page suddenly drops into dark band (or vice versa) without reason. | Pick light/dark/system once; contrast band only for one real CTA/media. | Single deliberate CTA/media break. |
| E11 (C) | Double border treatment | 1px border **and** wide shadow on same card; `border-t` + `border-b` on every row. | Pick border **or** shadow; single divider between rows. | Alongside B2/B9. |
| E12 (C) | Extreme radius on small card | Small card with `rounded-3xl` squeezing content. | Match radius to role; reserve huge radius for pills/media. | Alongside B5. |
| E13 (C) | Gray text on colored surface | `text-gray-400` over saturated panel. | Light ink or surface-hue tint meeting contrast. | — |
| E14 (C) | Justified or uppercase body | `text-align: justify` or `uppercase` on paragraphs. | Left-aligned sentence case. | Short labels only. |

### Functional Screens, Dashboards & Product Cards (E15–E38)

| ID | Tell | Signal / code | Why it gives AI away | Fix | Exception |
|---|---|---|---|---|---|
| E15 (A) | Modal inside modal | Nested `<Dialog>`/`<Modal>`/`role="dialog"` (`audit.py`). | Solves each subflow with another dialog instead of inline state. | Inline selector, popover, in-modal expansion, or dedicated route. | Irreversible discard confirmation inside an editor modal (max depth 2). |
| E16 (A) | Unreserved media layout shift | `<img>` without `width`+`height`, `aspect-ratio`, or fixed size (`audit.py`). | Expects CSS to reflow after load, causing CLS. | Reserve box via intrinsic dims, `aspect-*`, or fixed container + `object-cover`. | Below-the-fold unknown-ratio media with no interactive content below. |
| E17 (A) | Mismatched skeleton geometry | Generic 3-bar/monolith `<Skeleton>` swapping into table or multi-col grid (`audit.py`). | Pastes generic placeholder without mirroring real layout. | Mirror exact columns, rows, and heights of final layout. | Initial route-level shell before view type is known. |
| E18 (A) | Marketing copy in app UI | Slogans ("Supercharge your workflow") inside dashboards, settings, or empty states. | Reuses landing-page tone in authenticated screens. | Name the screen, current state, or concrete next action. | Explicit upgrade paywall or single onboarding welcome. |
| E19 (B) | Excess / ubiquitous badges | Badge on ≥80% of rows including normal states ("Active", "Paid") (`audit.py`), or 3+ stacked badges (status + tag + type + alert) on one row. | Maps every enum to a colored `<Badge>`, breaking Von Restorff. | Plain text for default states; keep at most the badge that changes a decision (exceptions: overdue, error, blocked). | Status-comparison pipelines/CI monitors using neutral tone for normal. |
| E20 (B) | Redundant helper text | Helper text repeating label ("Enter your email address"). | Fills `FormDescription` slot on every field by reflex. | Cut unless answering a real non-obvious constraint (format, privacy, permanence). | Genuine non-obvious rule. |
| E21 (B) | Decorative header above short list | Welcome banner + obvious KPI cards ("Total: 4") + filter bar above a handful of items. | Stamps SaaS dashboard template onto simple lists. | Start directly with title, primary action, and items; add filters/KPIs only when volume earns them. | True analytical dashboard or high-volume searchable list. |
| E22 (B) | Tiny click target on whole row | Only a right-edge chevron or "Open" link is clickable while row body does nothing (Fitts). | Attaches `onClick`/`<Link>` only to the trailing icon. | Make full row clickable (+ keyboard focus) with `stopPropagation` on secondary actions. | Multi-action equal-weight rows, inline-editable cells, or copy-heavy logs. |
| E23 (B) | Invented layout for standard flow | Exotic arrangement for settings, inbox, list+detail, login, or checkout (Jakob). | Applies Persuade novelty to Operate flows. | Use the familiar category pattern; spend craft on clarity, speed, and states. | Brief explicitly tests a proven shorter flow. |
| E24 (B) | Thick default scrollbar shifting layout | Wide native scrollbar inside panels/drawers causing horizontal jump on overflow toggle. | Uses `overflow-y-auto` without styling or gutter. | Thin, floating/subtle scrollbar (`scrollbar-width: thin`) + `scrollbar-gutter: stable`. | Main page scroll where OS default or wide-bar a11y is expected. |
| E25 (A) | Vague button label | Button reads only `OK`, `Submit`, `Confirm`, `Send`, `Yes`, `Continue`, `Click here` (`audit.py`). | Generic placeholder ignoring action context. | Name verb + object ("Save transaction", "Delete account", "Add to cart"). | Pure read-only notice ("Got it") or unambiguous step right under verb heading. |
| E26 (B) | Too many font sizes in one component | 5+ distinct `font-size` values inside one card/panel (`audit.py`). | Tweaks each line ad hoc instead of using a tight scale. | Cap at ≤3 sizes per component; use weight, color, and spacing for hierarchy. | Dense technical spec/receipt with intentional DS levels. |
| E27 (B) | Ornamental symbols / separators | `¶`, `§`, `✦`, `❖`, em-dash `—` in short UI labels, or `a · b` / `a \| b` replacing layout (`audit.py`). | Mimics print ornament instead of layout spacing. | Remove ornament; separate with layout/spacing and plain punctuation. | Legal `§` or long-form editorial prose. |
| E28 (B) | Mixed controls for same decision | Same boolean choice rendered as checkbox, switch, segmented toggle, and radio on one screen. | Generates each form block independently. | Pick one rule (e.g., switch = instant effect, checkbox = form submit) and stay consistent. | Semantics genuinely differ (instant vs. saved on submit). |
| E29 (B) | Card per metric | 4–6 separate bordered cards each holding one related KPI number. | Wraps every metric in `<Card>`. | Group related metrics in one segmented container with subtle dividers. | Each card navigates/acts independently or spans unrelated domains. |
| E30 (B) | Empty zero-value metric | KPI tile displaying `0` ("Cancelled: 0") with no action (`audit.py`). | Renders every enum state to fill a 4-col row. | Hide unactionable zeros or demote to secondary detail. | Zero is the monitored SLA/health target ("Open incidents: 0"). |
| E31 (B) | Contextless big number | Bare KPI (`42`) with no delta, timeframe, or label/value hierarchy. | Drops `label`+`value` without comparison data. | Large `tabular-nums` value, quiet label, plus delta/comparison ("+12% vs. 30d"). | Self-explanatory absolute count ("12 team members"). |
| E32 (B) | Semantic color everywhere (or nowhere) | Arbitrary rainbow colors across cards/charts, or flat gray hiding real states. | Decorates blocks with palette colors or strips all state signals. | Neutral base + hierarchy via size/weight; color only where it means something (status, delta, series, primary CTA). | Brand/categorical chart with stable legend. |
| E33 (B) | Donut/pie where bar reads directly | Donut chart for 3–5 simple states forcing eye-jumps to legend. | Reflexive "dashboard" ornament. | Segmented horizontal bar or direct numbers with inline labels. | Single dominant part-of-whole progress goal. |
| E34 (A) | Competing primary buttons | 2+ filled primary buttons side by side in the same view/card. | Uses default `<Button>` variant on every action. | One filled primary CTA per view/card; demote secondary actions to outline/ghost/link. | Genuinely symmetric choice with no recommendation. |
| E35 (B) | Undersized product photo | Product image shrunk inside wide `p-6` padding with dead margin. | Applies text-card padding to whole card. | Full-bleed top photo with reserved `aspect-ratio` (**E16**); pad only text area. | Cutout catalog items needing uniform breathing room. |
| E36 (B) | Flat/opaque pricing | Final price, old price, and discount at same weight/size; missing savings or tax note. | Dumps product fields in one flat row. | Large final price first, smaller struck old price, explicit savings, tax/included note. | B2B quote-only or non-discounted item. |
| E37 (B) | Variants hidden in dropdown | Closed `<select>` for 2–5 obvious options (color, size, plan). | Treats every variant as a generic form select. | Expose short variants inline (color swatches/chips with accessible selected state). | >6–8 options that would break card rhythm. |
| E38 (B) | Surprise fees/shipping at checkout | Card hides shipping cost, delivery window, or mandatory fees until final step. | Builds card with only title, photo, price, button. | Show shipping/fees and delivery estimate directly on card/summary. | Address-dependent shipping: state "Shipping calculated at ZIP" instead of hiding. |

### Interface Contrast, Navigation, Locale, Icons & Motion (E39–E49)

| ID | Tell | Signal / code | Why it gives AI away | Fix | Exception |
|---|---|---|---|---|---|
| E39 (B) | Washed-out uppercase section title | Section heading (`h2`/`h3`) in small `UPPERCASE` light gray with low contrast (distinct from **A1**, which sits *above* a title). | Demotes headings into faded labels, flattening hierarchy. | Sentence case, size/weight above body, contrast ≥4.5:1. | Dense sidebar/table group header still ≥4.5:1. |
| E40 (A) | Small light-gray metadata on textured/dotted ground | 11–13 px muted text directly over dot grid, lines, or noise (compounds **E6**). | Combines two defaults without checking contrast over the pattern. | Solid surface wherever text sits + real contrast ≥4.5:1. | Never with low contrast. |
| E41 (A) | Two competing active nav states | Top bar, sidebar, or tabs showing two simultaneous equal-weight active items (duplicate `aria-current="page"`). | Nav bars generated independently without shared active state. | One obvious active state in primary nav; sub-nav clearly subordinate. | Parent rail + clearly subordinate sub-tab, never equal weight. |
| E42 (B) | Clipped horizontal tabs/menu | `overflow-x-auto` hard-cutting items at viewport edge without edge fade, arrow, or peeking next item. | "Fixes" mobile while hiding horizontal scrollability. | Let next item peek + subtle edge fade (arrows on desktop), or group/reduce items. | All items fit without overflow. |
| E43 (B) | Inconsistent locale formatting | Mixed `.` and `,` decimals; `-R$` in one spot and `- R$` in another; foreign date format in localized UI. | Ad-hoc string concatenation mixing English defaults. | Single `Intl.NumberFormat`/`Intl.DateTimeFormat` for app locale + `tabular-nums`. | Technical logs, ISO-8601 exports, or code. |
| E44 (A) | Tiny light-gray action icon | 12–16 px low-contrast icon button without label/tooltip and <44 px touch target. | Shrinks secondary actions until invisible. | Glyph ≥18 px list / ≥22 px nav, ≥44 px touch target, real contrast, `aria-label` + label/tooltip. | Never without accessible target and contrast. |
| E45 (A) | Off switch looks disabled | `aria-checked="false"` rendered washed-out like `disabled`, or missing accessible name. | Reuses `opacity-50` for off state. | Crisp track/thumb for off (≥3:1); reserve dimmed opacity for `disabled`; accessible name required. | Never — off and disabled must always read distinct. |
| E46 (B) | Thin outline icons (Lucide) or mixed set | Thin-stroke outline icons as default, mixing filled+outline on one screen, or swapping filled↔outline for active state. | `lucide-react` is the default codegen import. | **Filled** icons from one consistent set; active = filled + color, inactive = filled neutral (`craft-floor.md`). | Brief explicitly pins an outline system (record exception; never mix). |
| E47 (B) | Linear transition in interactive UI | `transition: ... linear`, `transition-timing-function: linear`, `ease-linear` (`audit.py`). | Mechanical, lifeless UI motion. | Use ease-out settle (`cubic-bezier(0.22, 0.8, 0.2, 1)`) or local swap (`cubic-bezier(0.4, 0, 0.2, 1)`) per `morph.md`. | Continuous progress/hold-to-delete fill bar, spinner, or shimmer `@keyframes`. |
| E48 (B) | UI transition duration out of table | `transition-duration` / `transition` / `duration-*` > 800 ms or 1–59 ms (`audit.py`). | Either feels like latency (>800 ms) or instant jump (<60 ms). | Use `morph.md` table (90–780 ms by role; 250–450 ms core morph); cut dead time before speeding up. | `motion-reduce:duration-0`, continuous `@keyframes` (shimmer 1.4–1.8 s, hold 2 s). |
| E49 (B) | Overshoot applied to text glyph | `animate-bounce`, `easeOutBack`, `backOut`, or overshoot `cubic-bezier` directly on text tags `h1`–`h6`, `p`, `span`, `label`, `strong`, `em` (`audit.py`). | Warps/jitters typography and looks rubbery. | Keep text crisp; if overshoot is earned, apply only to the carrier/container. | Never on text glyphs. |

## Swaps That Are the Same Default (Avoid)

| Leaving | Don't swap to | Why |
|---|---|---|
| Tailwind purple | Beige + olive + serif | `/frontend-design` default (A4) |
| Inter | Playfair with italic | A4 |
| Gradient | Glassmorphism | A12 |
| Emoji | Thin outline (Lucide) icon in tinted square | B3 + E46 |
| Uppercase eyebrow | Italic serif eyebrow | Still A1 |
| Shadowed cards | Side-striped cards | A5 |
| Centered hero | Split hero with floating mockup | B10 |
| "Transform your business" | "Clarity to decide better" | Still abstract |

### Static Accessibility & Never-Ship Motion Checks (E50–E61, automated in `scripts/audit.py`)

- **E50:** `<img>` missing `alt` attribute (decorative images must carry `alt=""`).
- **E51:** `<input>` / `<select>` / `<textarea>` without associated `<label>` or `aria-label`/`aria-labelledby`.
- **E52:** Icon-only `<button>` or `<a>` without accessible name.
- **E53:** `<html>` missing `lang` attribute.
- **E54:** Positive `tabindex` (`tabindex > 0`) hijacking reading/Tab order.
- **E55:** Redundant ARIA role (`<button role="button">`, `<nav role="navigation">`) or `aria-hidden="true"` on a focusable element.
- **E56:** `outline: none` / `outline-none` without a visible focus-ring replacement.
- **E57:** Statically co-declared text/background hex pair with contrast ratio `< 4.5:1`.
- **E58:** `transition: all` or propertyless `transition` animating unintended properties (Never Ship).
- **E59:** `scale(0)` entrance transform instead of `scale(0.9–0.97)` + `opacity: 0` (Never Ship).
- **E60:** `ease-in` easing on a UI transition/animation (Never Ship — use `ease-out` or custom `--ease-out`).
- **E61:** Ungated `:hover` transform/motion outside `@media (hover: hover)` (phantom touch hover — Never Ship).

The real exit is always the same: return to real content, real material, and the user's chosen references.
