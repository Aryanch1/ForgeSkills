---
name: test-loop
description: Use when building or fixing code so every change is proven by a failing test first and a passing test after.
---

# Test Loop

## When to use this

Use it for new behavior, bug fixes and refactors that touch logic other code depends on.

## Steps

1. Write the smallest test that describes the wanted behavior.
2. Run it and watch it fail for the right reason.
3. Write just enough code to make it pass.
4. Run the full suite so nothing nearby broke.
5. Clean up names and duplication while the tests stay green.
6. Repeat with the next slice instead of building everything at once.

## Done means

Each behavior has a test that failed before the change and passes after it, and the whole suite is green.
