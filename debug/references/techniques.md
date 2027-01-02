# Debugging Techniques (Tracing, Waiting, Bisect)

Adapted from `obra/superpowers` (`systematic-debugging`, MIT) and `mattpocock/skills` (`diagnosing-bugs`, MIT).

## 1. Backward Root-Cause Tracing

When an error explodes deep in the call stack (wrong path, `null` dereference, invalid state):
1. Observe the immediate failing line and exact bad value.
2. Ask: *who called this with that bad value?* Walk up caller by caller.
3. If the chain is obscured by async/events/hooks, add one targeted `[DEBUG-<tag>]` stack-trace print right before the failure.
4. Keep walking up until you reach the **origin** where the invalid value was created or left uninitialized.
5. Fix at the origin — and add a lightweight guard at the boundary so the class of bug cannot silently propagate again.

## 2. Condition-Based Waiting (Kill Flaky `sleep()` Tests)

Arbitrary `sleep(500)` / `setTimeout(r, 100)` calls pass on fast laptops and flake under load. **Wait for the actual condition with a bounded timeout:**
- Poll every `10–25ms` for the concrete condition (event emitted, state reached, row/file present, element visible) with a clear timeout error (e.g., `5000ms`).
- Always call the fresh getter inside the poll loop (never cache state outside).
- An explicit delay is justified **only** when testing time-based behavior itself (debounce/throttle/TTL) — wait for the trigger condition first, then document in 1 line *why* the exact duration is required.

## 3. Automated Bisection (`git bisect run`)

When a regression appeared between a known-good commit and HEAD:
1. Wrap the tight Phase 1 feedback loop in a small script exiting `0` (good), `1` (bad), or `125` (unbuildable/skip).
2. Run:
   ```bash
   git bisect start HEAD <known-good-sha>
   git bisect run ./repro-check.sh
   git bisect reset
   ```
   Logarithmic search finds the exact offending commit in `O(log N)` steps without guesswork.

## 4. Isolating Test Pollution

When a test passes alone and fails only in the full suite:
- Run the failing test paired with the first half of prior tests, then bisect the halves until the single polluting test (shared DB state, mutated global/env, leftover temp file, unclosed timer) is isolated.
- Fix the polluter's cleanup/isolation — never mask it by reordering tests.
