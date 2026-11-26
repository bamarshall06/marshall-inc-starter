# CLAUDE.md: Flag Football

<!-- The contract for this floor. Claude Code reads it at the start of every session
     opened in this folder. Keep it short: rules here, reasons in brain/. -->

## What this floor is for

The flag football team I play on: practices, games, the roster and who brings what.

**Not here:** anything that belongs to another floor. Send it there with
`python3 ../../scripts/send_message.py --from flag-football --to <floor> --subject "..."`.

## Where things go

| Folder | Holds |
|---|---|
| `brain/` | what I wrote: notes in markdown, one idea per file, in git |
| `documents/` | what I received: PDFs, scans, handouts. Not in git (see `.gitignore`) |
| `intake/` | new files waiting to be filed into `documents/` or turned into a note |
| `messages/` | messages from other floors. Open until they get an `actioned:` line and move to `messages/archive/` |

## The standards

This floor follows HQ's standards in `../../docs/standards/`, starting with `sop.md`.
HQ's differences are in `../../docs/sop-local.md`. Write this floor's own differences
in the section below, with the reason.

## This floor's own rules

<!-- One bullet per rule, each with why. Add one every time something breaks. -->

## Rules that are never broken

1. **Nothing gets built without an issue**, and nothing is finished until something other than
   you has checked it.
2. **Dry run first.** Show what a change would do; act only when I say so.
3. **Never delete without asking.** Copy, check the copy, then act.
4. **No secrets in files.** Passwords and keys live in a password manager.
5. **Commit only the files you changed.** Never `git add -A`.
