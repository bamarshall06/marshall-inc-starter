# Getting started in Cursor and Claude Code

About fifteen minutes the first time. These steps are general on purpose. Menus move and plans
change, so if a button isn't exactly where this says, ask Claude or look at the tool's own help.

## 1. What you need

- **A Claude plan that includes Claude Code.** Claude Code is the worker: it reads your files,
  runs commands and makes changes, and asks first.
- **Cursor**, the editor where you read and change files. Claude Code runs in its terminal.
- **git** and a **GitHub account**, so every change is saved and can be undone.
- **Python 3**, for the four small scripts in `scripts/`.
- **On Windows:** do all of this inside **WSL** (Linux on Windows), and open folders with
  Cursor's WSL extension. Everything below then works the same as on a Mac.

New to any of these? My Start Here videos walk through each one, including *Set Up Cursor +
Claude Code* and *WSL in Cursor*:
https://www.youtube.com/playlist?list=PLHdusAKY4gWk

## 2. Get your own copy of this kit

1. On this repo's GitHub page, click **Use this template** → **Create a new repository**.
   Name it (for example `my-organization`) and make it **private**: it will hold your life.
2. Copy its URL from the green **Code** button.
3. In a terminal (on Windows, the WSL terminal):
   ```sh
   git clone <your repo URL>
   cd my-organization
   cursor .
   ```
   Or, in Cursor: **File → Open Folder** and pick the folder.

## 3. Start Claude Code

1. Open Cursor's terminal (**View → Terminal**) and type `claude`.
2. The first time, sign in when it asks.
3. Give it this first prompt:

   > Read CLAUDE.md, docs/sop-local.md and docs/standards/sop.md. Tell me in plain words what
   > this kit is, run scripts/check_floors.py, and tell me what I should fill in first.
   > Don't change anything yet.

## 4. Make it yours

1. **Fill in HQ.** Ask Claude: *"Help me fill in the [FILL IN] parts of CLAUDE.md and
   docs/sop-local.md. Ask me questions one at a time."*
2. **Make your floors.** The kit comes with three examples (Class 1, Class 2, Flag Football).
   Keep, rename or replace them. One floor for each part of your life:
   > Make me a floor called "Part-time Job", about "my shifts at the campus bookstore".
   > Dry run first.

   Claude uses the `new-floor` skill, which runs `scripts/new_floor.py`.
3. **Check the building:** `python3 scripts/check_floors.py`. It must say `"ok": true`.
4. **Commit:** ask Claude to commit just the files it changed, and push.

## 5. Work one floor at a time

- To work on a floor, open a **new** Claude Code session in that floor's folder
  (`cd floors/class-1` then `claude`), so it reads that floor's rules.
- Put notes in `brain/` and files you receive in `documents/`.
- When one floor needs something from another, send a message:
  > Send a message from flag-football to class-1: practice moved to Thursday.

## 6. Make the system better

This is the part that matters most. When something annoys you, or breaks:

1. **Find it.** Say what went wrong in one sentence.
2. **Plan it with Claude.** *"Here's the problem. Give me two or three ways to fix it."*
3. **Build it.** File it as a GitHub issue (see `REQUESTS.md`), then ask Claude to build the
   fix on a branch, check it, and merge it.
4. **Write the rule down**, in `docs/sop-local.md` or the floor's `CLAUDE.md`, so it never
   happens again. That's how every one of the standards started.

## 7. Keep the standards current

The standards come from one master copy. To pull the latest:
`python3 scripts/update_standards.py` (dry run), then `--confirm`.
