# design

Guides frontend UI design, redesign, critique, audit, polish, simplification, hardening, accessibility (WCAG 2.2 AA), motion, and `DESIGN.md` documentation across web, mobile web/PWA, and native interfaces, running 100% locally. Default work loads `craft-floor.md` plus only the matching playbook for the surface mode (Persuade, Operate, Read, or Experience); full redesigns and new surfaces add `new-work.md` and multi-width browser verification. Does not cover backend-only tasks, custom SVG icon authoring, or disposable prototypes.

## Contents

- Core: [SKILL.md](SKILL.md), [ATTRIBUTION.md](ATTRIBUTION.md).
- Agents (`agents/`): [design-asset-producer.md](agents/design-asset-producer.md), [design-documenter.md](agents/design-documenter.md), [design-finish-reviewer.md](agents/design-finish-reviewer.md), [design-manual-edit-applier.md](agents/design-manual-edit-applier.md), [design-motion-reviewer.md](agents/design-motion-reviewer.md).
- Scripts (`scripts/`): [design](scripts/design), [audit.py](scripts/audit.py), [test_audit.py](scripts/test_audit.py), [command-metadata.json](scripts/command-metadata.json), [engine-checksums.txt](scripts/engine-checksums.txt), [VERSION](scripts/VERSION), [live-browser.js](scripts/live-browser.js), [live-browser-dom.js](scripts/live-browser-dom.js), [live-browser-ignores.js](scripts/live-browser-ignores.js), [live-browser-session.js](scripts/live-browser-session.js), [modern-screenshot.umd.js](scripts/modern-screenshot.umd.js), [data/font-index.json](scripts/data/font-index.json), [data/font-index-failures.json](scripts/data/font-index-failures.json).
- Foundation & planning: [craft-floor.md](references/craft-floor.md), [laws-of-ux.md](references/laws-of-ux.md), [routing.md](references/routing.md), [shape.md](references/shape.md), [init.md](references/init.md), [document.md](references/document.md), [extract.md](references/extract.md), [new-work.md](references/new-work.md), [new-work-world.md](references/new-work-world.md), [new-work-comp.md](references/new-work-comp.md), [mode-operate.md](references/mode-operate.md), [mode-persuade.md](references/mode-persuade.md), [mode-read.md](references/mode-read.md), [operate.md](references/operate.md), [learn-taste.md](references/learn-taste.md), [region-map.md](references/region-map.md).
- Review & hardening: [critique.md](references/critique.md), [critique-rubric.md](references/critique-rubric.md), [audit.md](references/audit.md), [polish.md](references/polish.md), [component-review.md](references/component-review.md), [harden.md](references/harden.md), [break-ui.md](references/break-ui.md), [layout-shift.md](references/layout-shift.md), [accessibility.md](references/accessibility.md), [tells.md](references/tells.md), [browser-verification.md](references/browser-verification.md), [optimize.md](references/optimize.md).
- Visual & content tuning: [bolder.md](references/bolder.md), [quieter.md](references/quieter.md), [distill.md](references/distill.md), [delight.md](references/delight.md), [overdrive.md](references/overdrive.md), [typeset.md](references/typeset.md), [layout.md](references/layout.md), [colorize.md](references/colorize.md), [clarify.md](references/clarify.md), [onboard.md](references/onboard.md), [adapt.md](references/adapt.md), [visualize.md](references/visualize.md).
- Motion & interaction: [motion-rules.md](references/motion-rules.md), [animation-vocabulary.md](references/animation-vocabulary.md), [animate.md](references/animate.md), [morph.md](references/morph.md), [gestures.md](references/gestures.md), [choreograph.md](references/choreograph.md).
- Mobile, native & tooling: [mobile-web.md](references/mobile-web.md), [mobile-web-ios.md](references/mobile-web-ios.md), [mobile-web-android.md](references/mobile-web-android.md), [audit-native.md](references/audit-native.md), [adapt-native.md](references/adapt-native.md), [ios.md](references/ios.md), [android.md](references/android.md), [headless-ui-sdk.md](references/headless-ui-sdk.md), [live.md](references/live.md), [live-setup.md](references/live-setup.md), [generate.md](references/generate.md), [doctor.md](references/doctor.md), [hooks.md](references/hooks.md).

## Usage

```bash
./scripts/design context
python3 -I scripts/audit.py <file-or-dir>
./scripts/design shot <page>
```

## Related Skills

- [icons](../icons/README.md): Custom SVG icons, favicons, and app icons sharing `animation-vocabulary.md`.
- [humanizer](../humanizer/README.md): English prose and UI microcopy voice.
- [humanizer-pt](../humanizer-pt/README.md): Brazilian Portuguese prose and UI microcopy.
- [prototyping](../prototyping/README.md): Disposable UI mocks before clean implementation.
- [pixelart](../pixelart/README.md): Pixel-grid raster art and sprites.
- [seo](../seo/README.md): Meta tags, CWV, and indexing for public pages.
- [security](../security/README.md): Uploads, XSS sanitization, and form CSRF/auth.
