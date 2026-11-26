# Requests: how this building gets better

Marshall Inc improves itself. When a floor needs something it doesn't have, it files a
**request**. A request is built, checked and merged, and then every floor has it. You do the
same thing here, with Claude doing the building.

## The loop

1. **Find it.** Something breaks, or you do the same thing by hand for the third time.
2. **File it.** Open a GitHub issue with the **Request** template (`.github/ISSUE_TEMPLATE/request.md`),
   or ask Claude:
   > File a request: every floor should have a weekly to-do list that check_floors shows.
   > Use the request template, and show me the issue before you create it.
3. **Plan it with Claude.** *"Read issue #N. Give me two or three ways to build it, and which you'd pick."*
4. **Build it.** *"Build your pick for issue #N on a branch. Add a test. Run the tests and
   check_floors.py, then open a pull request."*
5. **Check it, then merge it.** A passing test or script is the proof, not Claude saying it worked.
6. **Write it down.** If it came from something breaking, add the rule to `docs/sop-local.md`
   or the floor's `CLAUDE.md`, and a note to the skill's *Self-annealing notes*.

## Ideas to start with

- A `todo.md` per floor, with `check_floors.py` counting open items.
- A script that files everything in a floor's `intake/` into `documents/` with a dated name.
- A weekly summary: what changed on every floor this week (from `git log`).
- A second skill, for example `send-message`, wrapping `scripts/send_message.py`.
- A small web page that shows every floor and its open messages. That's how the Marshall Inc
  app started.
