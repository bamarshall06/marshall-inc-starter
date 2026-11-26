"""Shared helpers for the starter kit's scripts. Standard library only.

Every floor is a folder in floors/. What a floor must have is data, in
scripts/kit.json, so a rule changes without a code edit.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLOORS = os.path.join(ROOT, "floors")
TEMPLATE = os.path.join(FLOORS, "_template")


def config():
    path = os.path.join(ROOT, "scripts", "kit.json")
    if not os.path.isfile(path):
        fail(f"missing {path}: the kit's rules file")
    with open(path) as f:
        return json.load(f)


def floors():
    """Every floor folder, skipping the template and hidden folders."""
    if not os.path.isdir(FLOORS):
        fail(f"missing {FLOORS}")
    return sorted(
        d for d in os.listdir(FLOORS)
        if not d.startswith((".", "_")) and os.path.isdir(os.path.join(FLOORS, d))
    )


def slug(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    if not s:
        fail(f"cannot make a folder name from {text!r}")
    return s


def out(obj, code=0):
    print(json.dumps(obj, indent=2))
    sys.exit(code)


def fail(msg):
    out({"ok": False, "error": msg}, 2)
