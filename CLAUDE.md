# CLAUDE.md: HQ

<!-- The contract for the whole building. Claude Code reads this at the start of every
     session opened at the top of this repo. Fill in the [FILL IN ...] parts; leave the rest. -->

## This organization

[FILL IN: one or two sentences: whose organization this is, and what it runs. Example: "My
school year and my team: two classes and the flag football team I coach."]

Each part of my life is a **floor**, a folder in `floors/`, with its own contract
(`floors/<floor>/CLAUDE.md`), notes, documents and messages. HQ (this folder) holds the
standards and the scripts every floor shares.

## Layout

```
CLAUDE.md               this file: the rules for the whole building
docs/standards/         the ten standards; never edited here (scripts/update_standards.py replaces them)
docs/sop-local.md       how this building differs from the standards, with reasons
floors/<floor>/         one per part of my life; floors/_template is what new_floor.py copies
scripts/                new_floor, check_floors, send_message, update_standards (all dry run first)
.claude/skills/         skills: a SKILL.md says when and how; a script does the work
REQUESTS.md             how the building gets better: a request becomes an issue, Claude builds it
```

## How to work here

- **Start with `docs/standards/sop.md`.** It is the front page and points to the other nine.
  They describe one person's much bigger setup; take what fits, and write the difference in
  `docs/sop-local.md`. That file wins here, except over the rules below.
- **One floor, one session.** To work on a floor, open a Claude Code session in that floor's
  folder, so it reads that floor's `CLAUDE.md`.
- **Floors don't write into each other.** One floor asks another with `scripts/send_message.py`.
- **After any change to the building, run `python3 scripts/check_floors.py`.** It must pass.
- **Every script is a dry run until `--confirm`.** Show me the dry run first.

## Rules that are never broken

These are copied here on purpose: an agent that has to follow a link to learn a rule will
sometimes not follow it.

1. **Nothing gets built without an issue**, and nothing is finished until something other than
   you has checked it (a test, a script passing, a page that loads).
2. **Dry run first.** Show what a change would do, and act only when I say so.
3. **Never delete without asking.** Copy, check the copy, then act.
4. **No secrets in files.** Passwords and keys live in a password manager, never in the repo.
5. **Commit only the files you changed.** Never `git add -A`.
6. **Nothing private goes public.** No grades, student records, addresses or account numbers in
   git. Received documents stay in `documents/`, which git ignores.
