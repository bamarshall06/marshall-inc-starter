---
name: new-floor
description: Make a new floor (a folder for one part of the user's life) from floors/_template. Use when the user says "make a floor", "add a floor", "new floor for", "set up a folder for my <class/job/team>", or /new-floor.
---

# New floor

A skill in the DOE pattern (Directive, Orchestration, Execution, from Nick Saraev): this file
says when and how; Claude decides; `scripts/new_floor.py` does the work, the same way every time.

## Procedure

1. Ask for anything missing: the floor's **name** and **one sentence** on what it is for.
2. Dry run, from the top of the repo, and show the user the JSON:
   `python3 scripts/new_floor.py --name "<name>" --about "<sentence>"`
3. On the user's yes, run the same command with `--confirm`.
4. Run `python3 scripts/check_floors.py`. It must say `"ok": true`. If it doesn't, report
   the `fail` list; do not call the floor done.
5. Offer to commit only the new floor's files (`git add floors/<folder>`), never `git add -A`.

## Rules

- Never overwrite a floor; the script refuses, so pick another name.
- The floor's `CLAUDE.md` comes from `floors/_template/CLAUDE.md`. To change what every new
  floor gets, change the template, not this skill.

## Self-annealing notes

Each time this skill goes wrong, write what happened and the fix here, with the date, so it
doesn't happen twice.

- (none yet)
