# atlas-coder-fixture

Throwaway fixture repo for measuring coder-runner dispatch reliability per zenbrain Issue #18.

## Contract

This repo contains a small Python module (`fizzbuzz.py`) with an intentionally failing pytest (`tests/test_fizzbuzz.py`). A coder dispatch is **successful** when, after running, the test passes:

```bash
pytest -q
```

Currently fails: `assert fizzbuzz(15) == "FizzBuzz"` returns `"Fizz"` because the implementation is incomplete (handles only `% 3 == 0`, missing the `% 5` branch and the `% 15` precedence rule).

## Why throwaway

Each coder dispatch creates a fresh branch + draft PR. To prevent the main branch polluting with hundreds of measurement artifacts, the measurement harness:
- Resets the test file to its red state at the start of each variant run
- Closes + deletes branches at the end of each run via the harness's teardown step
- Leaves `main` always-red (the canonical failing state)

If a human ever needs to make `main` green by hand, that's a meta-bug: the harness drifted.

## Variant grid (planned, per Issue #18)

The harness in zenbrain (`scripts/measure_coder.py`, not yet written) will dispatch each of:

| Variant | Spec template | Hypothesis |
|---|---|---|
| baseline | `"Make tests pass"` | Minimal viable spec |
| tdd_explicit | `"Run pytest first to see failure; then edit fizzbuzz.py until pytest passes; commit only on green"` | TDD framing helps |
| acceptance_explicit | `"Acceptance: pytest -q exits 0. Edit fizzbuzz.py. Do NOT edit tests/."` | Explicit acceptance + negative constraint |
| atomic | `"In fizzbuzz.py:fizzbuzz(), handle n%15==0 BEFORE n%3 and n%5, returning 'FizzBuzz' / 'Fizz' / 'Buzz' / str(n)."` | Atomic mechanical spec |

Each variant runs N=10 times; success rate joined on `agent_results.success` after lease window.

## Out of scope (for v0)

- Multi-file diffs
- Refactoring tasks
- Code requiring external libraries
- Anything beyond a single 5-line function edit

W2 DispatchSeam smoke test.
## See also

- zenc-cp/zenbrain Issue #18 — measurement infra parent
- `~/.copilot/session-state/c1483664-.../files/handoff-20260609-0526.md` — handoff that pointed at this work
- zenbrain `agent_results` table — where the harness joins outcomes
