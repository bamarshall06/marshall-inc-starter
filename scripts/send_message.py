#!/usr/bin/env python3
"""Send a message from one floor to another. The body comes on stdin.

    echo "Practice moved to Thursday; can I skip the study group?" | \
      python3 scripts/send_message.py --from flag-football --to class-1 --subject "Thursday conflict"
    ... --confirm

A dry run by default. --confirm writes ONE new file into the other floor's
messages/, named YYYY-MM-DD-from-<floor>-<subject>.md. It never overwrites.

The floor that receives it does what it asks (or answers it), writes an
`actioned:` line into it, and moves it to messages/archive/. What is still at
the top of messages/ is what is still open; check_floors.py counts it.
"""
import argparse
import datetime
import os
import sys

from _kit import FLOORS, fail, floors, out, slug


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--from", dest="sender", required=True, help="your floor's folder name")
    p.add_argument("--to", required=True, help="the other floor's folder name")
    p.add_argument("--subject", required=True)
    p.add_argument("--confirm", action="store_true")
    a = p.parse_args()

    known = floors()
    for f in (a.sender, a.to):
        if f not in known:
            fail(f"no floor called {f!r}; floors are {known}")
    if a.sender == a.to:
        fail("a floor does not message itself")
    if "\n" in a.subject or not a.subject.strip():
        fail("the subject must be one non-empty line")
    body = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    if not body:
        fail("no message body on stdin")

    today = datetime.date.today().isoformat()
    name = f"{today}-from-{a.sender}-{slug(a.subject)[:60]}.md"
    path = os.path.join(FLOORS, a.to, "messages", name)
    text = (f"---\ntype: message\nfrom: {a.sender}\nto: {a.to}\ndate: {today}\nstatus: open\n"
            f"actioned:\n---\n\n# {a.subject.strip()}\n\n{body}\n")

    plan = {"ok": True, "to": f"floors/{a.to}/messages/{name}", "preview": text}
    if not a.confirm:
        out({**plan, "dry_run": True, "note": "Nothing sent. Re-run with --confirm."})
    if not os.path.isdir(os.path.dirname(path)):
        fail(f"floors/{a.to} has no messages/ folder; run check_floors.py")
    try:
        with open(path, "x") as f:
            f.write(text)
    except FileExistsError:
        fail(f"{name} already exists; change the subject")
    out({**plan, "sent": True})


if __name__ == "__main__":
    main()
