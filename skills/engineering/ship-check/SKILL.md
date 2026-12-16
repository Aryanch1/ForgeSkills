---
name: ship-check
description: Use before a release or deploy to verify tests, configuration, migrations, rollback and the live result in one pass.
---

# Ship Check

## When to use this

Use it before deploying, publishing a package or handing work to users.

## Steps

1. Run the full test suite and read the result, not just the exit code.
2. Confirm configuration and secrets are set for the target environment.
3. Check data migrations run forward and have a way back.
4. Write the rollback step before you need it.
5. Deploy, then exercise the real user path on the live system.
6. Report what shipped, the link or version, and anything left pending.

## Done means

The live system was used like a real user would use it and the result is reported with evidence.
