#!/usr/bin/env python3
"""Make a new floor from floors/_template.

    python3 scripts/new_floor.py --name "Flag Football" --about "the team I coach on Saturdays"
    python3 scripts/new_floor.py --name "Flag Football" --about "..." --confirm

A dry run by default: it prints what it would make and changes nothing.
--confirm copies the template into floors/<name>/ and fills in its CLAUDE.md.
It never overwrites a floor that already exists.
"""
import argparse
import os
import shutil

from _kit import FLOORS, TEMPLATE, fail, out, slug


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--name", required=True, help='the floor\'s name, e.g. "Class 1"')
    p.add_argument("--about", required=True, help="one sentence: what this part of your life is")
    p.add_argument("--confirm", action="store_true", help="actually make it")
    a = p.parse_args()

    if not a.about.strip():
        fail("--about is empty: say in one sentence what this floor is for")
    folder = slug(a.name)
    dest = os.path.join(FLOORS, folder)
    if not os.path.isdir(TEMPLATE):
        fail(f"missing the template: {TEMPLATE}")
    if os.path.exists(dest):
        fail(f"floors/{folder} already exists; pick another name or edit that floor")

    plan = {"ok": True, "floor": folder, "path": f"floors/{folder}", "name": a.name, "about": a.about}
    if not a.confirm:
        out({**plan, "dry_run": True, "note": "Nothing made. Re-run with --confirm."})

    shutil.copytree(TEMPLATE, dest)
    for rel in ("CLAUDE.md", os.path.join("brain", "README.md")):
        path = os.path.join(dest, rel)
        with open(path) as f:
            text = f.read()
        text = text.replace("{{NAME}}", a.name).replace("{{FOLDER}}", folder).replace("{{ABOUT}}", a.about)
        with open(path, "w") as f:
            f.write(text)
    out({**plan, "made": True, "next": "Run python3 scripts/check_floors.py"})


if __name__ == "__main__":
    main()
