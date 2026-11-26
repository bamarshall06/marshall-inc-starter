#!/usr/bin/env python3
"""Check the whole building: HQ and every floor. Read-only.

    python3 scripts/check_floors.py

Prints JSON. Exits 1 if anything fails, 0 if everything passes.
- fail: a floor is missing a part (scripts/kit.json -> floor_parts), a floor's
  CLAUDE.md still has a [FILL IN ...] marker, or HQ is missing a file.
- todo: HQ's own CLAUDE.md or sop-local.md still has a [FILL IN ...] marker.
  Not a failure on day one, but fill it in.
- open: messages still sitting in a floor's messages/ (not yet archived).
"""
import os

from _kit import ROOT, FLOORS, config, floors, out


def has_marker(path, marker):
    with open(path, errors="replace") as f:
        return marker in f.read()


def main():
    cfg = config()
    marker = cfg["placeholder"]
    fails, todos, report = [], [], []

    for rel in cfg["hq_files"]:
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            fails.append(f"HQ: missing {rel}")
        elif rel != "docs/standards/sop.md" and has_marker(path, marker):
            todos.append(f"HQ: {rel} still has {marker} ...]")

    names = floors()
    if not names:
        fails.append("no floors yet: make one with scripts/new_floor.py")

    for name in names:
        base = os.path.join(FLOORS, name)
        missing = [part for part in cfg["floor_parts"] if not os.path.exists(os.path.join(base, part))]
        unfilled = os.path.isfile(os.path.join(base, "CLAUDE.md")) and has_marker(os.path.join(base, "CLAUDE.md"), marker)
        msg_dir = os.path.join(base, "messages")
        open_msgs = sorted(
            f for f in os.listdir(msg_dir) if f.endswith(".md")
        ) if os.path.isdir(msg_dir) else []
        for m in missing:
            fails.append(f"{name}: missing {m}")
        if unfilled:
            fails.append(f"{name}: CLAUDE.md still has {marker} ...]")
        report.append({"floor": name, "ok": not missing and not unfilled, "missing": missing,
                       "open_messages": open_msgs})

    out({"ok": not fails, "floors": report, "fail": fails, "todo": todos}, 0 if not fails else 1)


if __name__ == "__main__":
    main()
