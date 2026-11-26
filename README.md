# Marshall Inc Starter

A basic version of the system I use to run my whole life with Claude Code, small enough to
start this week. One repo is your building. **HQ** at the top holds the rules. Each part of
your life gets a **floor**: a folder with its own contract for Claude, its own notes, documents
and messages. It comes with three example floors, **Class 1**, **Class 2** and **Flag
Football**; keep them, rename them or replace them.

Dr. Bryan Marshall · [YouTube](https://www.youtube.com/@drbryanmarshall) · [bryanmarshall.com](https://bryanmarshall.com)

**→ Start with [GETTING-STARTED.md](GETTING-STARTED.md)**: Cursor, Claude Code and this repo,
step by step, on Mac or Windows (WSL).

## What's in it

```
CLAUDE.md               HQ's contract: what Claude reads first, the rules that are never broken
docs/standards/         the ten standards that run Marshall Inc (public edition)
docs/sop-local.md       how YOUR building differs from them, with reasons
floors/
  _template/            what every new floor starts as
  class-1/  class-2/  flag-football/
     CLAUDE.md          this floor's contract
     brain/             what you wrote: markdown notes, in git
     documents/         what you received: PDFs and scans, NOT in git
     intake/            new files waiting to be filed
     messages/          messages from other floors; archive/ when done
scripts/
  new_floor.py          make a floor                    (dry run; --confirm)
  check_floors.py       check HQ and every floor        (read-only; exit 1 on a fail)
  send_message.py       one floor asks another          (dry run; --confirm)
  update_standards.py   pull the latest standards       (dry run; --confirm)
.claude/skills/new-floor/   a skill: Claude makes a floor the same way every time
REQUESTS.md             how the building gets better: request → issue → Claude builds it → check
tests/                  python3 -m unittest discover tests
```

Python 3 and nothing else: no packages to install.

## The three ideas

1. **Walls.** Each part of your life gets its own floor, so a session working on Class 1 never
   touches your team's roster. On my Mac every floor is its own drive (an APFS volume); a folder
   is the right place to start.
2. **Written rules.** `CLAUDE.md` at HQ and on every floor is the contract Claude reads at the
   start of every session. When something breaks, a rule gets written down.
3. **The loop.** Find the problem, plan it with Claude, build it, check it. The building gets
   better because you use it. See [REQUESTS.md](REQUESTS.md).

## What it leaves out (on purpose)

Marshall Inc also has a desktop app, scheduled jobs, a password-manager vault per floor, linked
cloud folders and a search index over every note. You don't need any of them to start. Add one
when a real problem asks for it, the same way I did.

## The videos

- [Two Macs, One Desk: How I Fix Problems with Claude](https://youtu.be/rf93txZfUx0): the find it / plan it / build it process.
- [How I Build Marshall Inc](https://youtu.be/7U8FYGVo6c8): a floor for each part of life.
- [The 10 Rules That Run My AI Company](https://youtu.be/dEqfeqZxSZA): the why behind each standard.
- New to Claude Code? Start with the [Start Here playlist](https://www.youtube.com/playlist?list=PLHdusAKY4gWk).

The full standards, with how they reach every floor, are in
[marshall-inc-standards](https://github.com/bamarshall06/marshall-inc-standards). The skills
follow Nick Saraev's DOE framework (Directive, Orchestration, Execution).
