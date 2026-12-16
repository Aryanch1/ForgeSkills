# ForgeSkills

Small composable engineering skills for coding agents, plus a tiny command line tool to list, search, install, validate and scaffold them. Built and maintained by Aryanmouli Cherupalli.

Agents are fast. Fast without discipline just makes a bigger mess sooner. ForgeSkills keeps the discipline small: each skill is one short file that fixes one common failure, written so any agent can load it and any engineer can edit it.

## Why this exists

1. The agent builds the wrong thing. Scope Check pins the goal, the boundaries and the proof before code changes begin.
2. The agent writes code nobody verified. Test Loop and Bug Hunt make every change earn a failing test first and a passing test after.
3. The design rots quietly. Design Review and Glossary Builder keep modules simple and the project language exact.
4. Shipping is where surprises live. Ship Check verifies tests, configuration, rollback and the live result in one pass.

## Quick start

Clone the repo and run the tool straight from source. No dependencies beyond Python 3.10 or newer.

```
git clone https://github.com/Aryanch1/ForgeSkills.git
cd ForgeSkills
PYTHONPATH=src python3 -m forgeskills list
```

## Commands

```
PYTHONPATH=src python3 -m forgeskills list
PYTHONPATH=src python3 -m forgeskills search regression test
PYTHONPATH=src python3 -m forgeskills show bug-hunt
PYTHONPATH=src python3 -m forgeskills install bug-hunt test-loop
PYTHONPATH=src python3 -m forgeskills install --all --dest .agents/skills
PYTHONPATH=src python3 -m forgeskills validate
PYTHONPATH=src python3 -m forgeskills new my-skill --description "Use when a repeatable task needs a playbook."
```

Installing copies plain skill folders into your project, so you own the files and can edit them freely. Point the destination at wherever your agent reads skills from.

## The skills

Engineering: Scope Check, Test Loop, Bug Hunt, Design Review, Ship Check and Glossary Builder.

Productivity: Plan Slices and Session Handoff.

Every skill follows the same shape: when to use it, the steps, and what done means. Short enough to read in a minute, strict enough to change behavior.

## Writing your own

Run the new command to scaffold a skill, fill in the steps, then run validate. The validator checks the frontmatter, the folder name, the description length and duplicate names so agents can load your skills reliably.

## Tests

```
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## License

MIT. Copyright (c) Aryanmouli Cherupalli. See the LICENSE file for the full text.
