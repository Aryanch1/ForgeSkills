---
name: bug-hunt
description: Use when something is broken to reproduce the fault, shrink it to the smallest case, fix the cause and lock it in with a regression test.
---

# Bug Hunt

## When to use this

Use it for crashes, wrong output, flaky behavior and performance surprises.

## Steps

1. Reproduce the fault with a command or a test you can rerun.
2. Shrink the case until removing anything else makes the fault vanish.
3. State one clear guess about the cause and check it with evidence.
4. Fix the cause, not the symptom, in the smallest place that owns it.
5. Add a regression test that fails on the old code and passes on the new code.
6. Search for the same pattern elsewhere before calling it closed.

## Done means

The fault is reproduced, explained, fixed at its root and covered by a test.
