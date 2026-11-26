#!/usr/bin/env python3
"""Pull the latest standards from the one master copy, the public
marshall-inc-standards repo, into docs/standards/.

    python3 scripts/update_standards.py            # dry run: which files changed
    python3 scripts/update_standards.py --confirm  # replace them

This is the same idea Marshall Inc uses: the standards live in one place and
are pushed down to every floor. Never edit docs/standards/ yourself (this
would overwrite it); write your differences in docs/sop-local.md.
If the download fails, nothing is changed and the error is named.
"""
import argparse
import hashlib
import os
import urllib.request

from _kit import ROOT, config, fail, out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--confirm", action="store_true")
    a = p.parse_args()
    cfg = config()
    dest = os.path.join(ROOT, "docs", "standards")

    fetched, changed = {}, []
    for name in cfg["standards"]:
        url = cfg["standards_source"] + name
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                data = r.read()
        except Exception as e:
            fail(f"could not download {url}: {e}. Nothing was changed.")
        if not data.strip():
            fail(f"{url} came back empty. Nothing was changed.")
        fetched[name] = data
        path = os.path.join(dest, name)
        old = open(path, "rb").read() if os.path.isfile(path) else b""
        if hashlib.sha256(old).digest() != hashlib.sha256(data).digest():
            changed.append(name)

    if not a.confirm:
        out({"ok": True, "dry_run": True, "changed": changed,
             "note": "Nothing written. Re-run with --confirm." if changed else "Already current."})
    for name in changed:
        with open(os.path.join(dest, name), "wb") as f:
            f.write(fetched[name])
    out({"ok": True, "updated": changed})


if __name__ == "__main__":
    main()
