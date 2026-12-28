---
name: state-machine-audit
description: Use when asked to audit or document an app's state machines, or to hunt invalid states, illegal transitions, race conditions or stuck states, such as a spinner that never ends, double submits, or status flags that contradict each other after a retry, cancellation or failure.
---

# State machine audit

Map every state machine in the app, prove which ones are broken, then fix them test-first. A bug is confirmed only when you have reproduced it.

Scope: the whole app, or the area named in the request. If the request is only to audit or report, stop after step 3.

## 1. Inventory

Find explicit and implicit machines across all layers: UI, client store, server, database, queues and jobs, caches, external services, native or desktop processes.

Explicit machines are enums, status columns, reducers and state charts. Implicit ones hide in:

- boolean or nullable combinations (`isLoading`, `error`, `data`, `deletedAt`)
- timers, retry counters, locks, in-flight promises, abort controllers
- presence of a row, file, cache key or token
- the order in which callbacks, webhooks or jobs are expected to arrive

## 2. Document

Write one file, `docs/state-machines.md` unless the project has a better home. Update it if it exists. For each machine:

- **Owner**: where the state lives and every writer, as `path:line`
- **States** and **events**
- **Transition table**: from, event, guard, to, side effects, code reference
- **Invariants**: what must always hold, including across layers

## 3. Analyze

Walk every state against every event, including events that arrive late, twice or out of order. For each asynchronous step, ask what happens on failure, timeout, retry, cancellation, unmount or shutdown, crash between two writes, and concurrent runs.

Look for reachable invalid states, illegal transitions, race conditions and stuck states.

Record findings in the same file, ordered by impact:

| Class | Requirement |
| --- | --- |
| Confirmed bug | Reproduced by running it: code references, sequence, expected behavior, actual behavior, impact |
| Suspected risk | Found by reading only, or not reproducible here: say what would confirm it |

If you cannot tell whether a behavior is intended, record the question and ask. Do not fix it.

## 4. Fix

Group related fixes into issues, highest impact first. Keep the issues in the file; publish them to a tracker only when asked.

For each issue:

1. Write a regression test for each confirmed bug and watch it fail for the documented reason. Force race orderings with controlled promises, fake clocks or barriers, not sleeps.
2. Make the smallest fix that restores the invariant. Preserve intended behavior. No unrelated refactoring.
3. Run the new test, then the existing test suite.
4. Update the file: transition tables, finding status, fix reference.

Run the existing suite once before the first fix, so earlier failures are not blamed on your changes.

## 5. Report

End the file with remaining risks, unfixed bugs and areas not examined. In the reply, give the file path, counts of confirmed, fixed and suspected, and the test results.
