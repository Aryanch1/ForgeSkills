---
name: design-review
description: Use before merging to check that a change is simple, well placed and easy for the next engineer to change again.
---

# Design Review

## When to use this

Use it on a finished change, before review or merge, and whenever a module starts to feel heavy.

## Steps

1. Read the change as a stranger and note where you had to guess.
2. Check each new piece has one clear job and a small surface.
3. Look for logic duplicated in two places that will drift apart.
4. Confirm names say what things do in the language of the project.
5. Ask what the next likely change would cost with this design.
6. Fix the cheap problems now and record the expensive ones as follow ups.

## Done means

The change is understandable cold, each part has one job, and known design debt is written down.
