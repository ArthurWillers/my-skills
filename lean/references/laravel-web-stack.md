# Laravel, Livewire, Blade & Alpine Stack Conventions

Load on demand when applying `lean` inside a Laravel web project.

## UI Layering (Climb Only When Needed)

**Inline Blade → Blade Component → Alpine.js → Livewire**

- **Blade components:** anonymous by default; always propagate `$attributes->merge(...)`. Pass rich HTML via slots rather than sprawling `@props`. Replace mutually exclusive booleans (`isPrimary`/`isSecondary`) with one `variant` prop. Use class-based components only for real logic, DI, or typed enum contracts. Prefer components over `@include` (avoids implicit parent scope leaks). Never run DB queries inside a component rendered in a loop.
- **Alpine.js:** purely visual client state (dropdowns, tabs, modals, local toggles).
- **Livewire:** server state or mutations. Never use Livewire for table rows or static markup. **Re-authorize inside every Livewire action** (`mount()` does not protect subsequent requests; `#[Locked]` is not authorization — see `security`).

## Backend Layering

- Follow standard Laravel structure; cherry-pick patterns for smaller apps instead of imposing heavy ceremony.
- **Thin Controllers & Livewire components:** business operations with domain rules or multiple callers live in an **Action** (constructor DI, transaction inside; never accepts `Request`, raw `array`, or `mixed`).
- **Form Requests** validate/authorize HTTP input and pass `readonly` **DTOs** across layer boundaries.
- **Domain types:** PHP **Enums** for finite state/variant sets with exhaustive `match` (no silent `default`); **Value Objects** when primitives carry rules (e.g., `Money` in integer cents); **Scopes** for reused query filters; custom Query Builders only when a Model grows into a query catalog.
- **Idempotent Jobs:** slow/fallible work runs in Jobs that delegate domain logic to an Action.
- **Strictness:** `declare(strict_types=1)` and typed signatures; associative arrays only as local plumbing, never contracts; `Model::shouldBeStrict()` enabled outside production.

## Security & Performance Floor (Laravel)

- Explicit `$fillable` (never `$guarded = []` or `$request->all()`).
- Policies on every sensitive read/write with server-side owner/tenant scoping.
- `{{ }}` always (`{!! !!}` only for trusted sanitized HTML); raw SQL strictly with bindings and allowlisted column/`orderBy` names.
- Explicit eager loading (`with` / `withCount` / `withSum`), including for accessors and `@can` inside loops.

## Verification Gates

Run and prove with real output: **Pest** (tests + `arch()` rules), **Pint** (formatting), **Larastan / PHPStan** (static analysis).
