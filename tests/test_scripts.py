"""Tests for the kit's scripts. Run from the top of the repo:

    python3 -m unittest discover tests

Each test works on a throwaway copy of the kit, so your own floors are never touched.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class KitTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.root = os.path.join(self.tmp, "kit")
        shutil.copytree(KIT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_script(self, name, *args, stdin=None):
        p = subprocess.run([sys.executable, os.path.join(self.root, "scripts", name), *args],
                           input=stdin, capture_output=True, text=True, cwd=self.root)
        return p.returncode, json.loads(p.stdout)

    def test_fresh_kit_checks_clean(self):
        code, r = self.run_script("check_floors.py")
        self.assertEqual(code, 0, r["fail"])
        self.assertTrue(r["ok"])

    def test_new_floor_dry_run_makes_nothing(self):
        code, r = self.run_script("new_floor.py", "--name", "Part-time Job", "--about", "my shifts")
        self.assertEqual(code, 0)
        self.assertTrue(r["dry_run"])
        self.assertFalse(os.path.exists(os.path.join(self.root, "floors", "part-time-job")))

    def test_new_floor_confirm_then_check_passes(self):
        code, r = self.run_script("new_floor.py", "--name", "Part-time Job", "--about", "my shifts", "--confirm")
        self.assertEqual(code, 0)
        claude = open(os.path.join(self.root, "floors", "part-time-job", "CLAUDE.md")).read()
        self.assertIn("my shifts", claude)
        self.assertNotIn("{{", claude)
        code, r = self.run_script("check_floors.py")
        self.assertEqual(code, 0, r["fail"])
        self.assertIn("part-time-job", [f["floor"] for f in r["floors"]])

    def test_new_floor_refuses_existing(self):
        code, r = self.run_script("new_floor.py", "--name", "Class 1", "--about", "x", "--confirm")
        self.assertEqual(code, 2)
        self.assertIn("already exists", r["error"])

    def test_missing_part_fails_check(self):
        shutil.rmtree(os.path.join(self.root, "floors", "class-1", "messages"))
        code, r = self.run_script("check_floors.py")
        self.assertEqual(code, 1)
        self.assertIn("class-1: missing messages", r["fail"])

    def test_message_lands_and_is_counted_open(self):
        args = ("--from", "flag-football", "--to", "class-1", "--subject", "Thursday conflict")
        code, r = self.run_script("send_message.py", *args, stdin="Practice moved.")
        self.assertTrue(r["dry_run"])
        code, r = self.run_script("send_message.py", *args, "--confirm", stdin="Practice moved.")
        self.assertEqual(code, 0)
        code, r = self.run_script("check_floors.py")
        class1 = next(f for f in r["floors"] if f["floor"] == "class-1")
        self.assertEqual(len(class1["open_messages"]), 1)

    def test_message_refuses_unknown_floor(self):
        code, r = self.run_script("send_message.py", "--from", "class-1", "--to", "nowhere",
                                  "--subject", "hi", "--confirm", stdin="x")
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
