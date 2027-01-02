# prototyping

Disposable prototypes built to answer one specific product, workflow, or UI question before engineering the real feature. It has two modes: Feature Prototype (local uncommitted branch suspending polish/tests/non-floor security to test real workflows) and Design Prototype (backend-free visual mock, with an optional multi-variant mode that costs roughly 3x tokens). It is heavy and only meant when explicitly asked to spike or test an idea, never for routine features or code meant to ship as-is.

## Contents

| File | Description |
| --- | --- |
| [SKILL.md](SKILL.md) | Playbook, Feature vs Design modes, suspensions, and hard floor |
| [ATTRIBUTION.md](ATTRIBUTION.md) | Sources and credits |
| [references/design-variants.md](references/design-variants.md) | Optional variant-mode guide for comparing distinct UI directions |

## Related Skills

- [lean](../lean/README.md) for clean rebuilds after a prototype answers its question
- [design](../design/README.md) for UI rules and `DESIGN.md` used in Design Prototypes
- [security](../security/README.md) for the hard floor that is never suspended (no real PII, no commits/pushes)
- [database](../database/README.md) for production schema and migration rules after validation
