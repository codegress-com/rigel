"""A named Node scenario needs a framework result for the exact test."""

import contextlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from rigel.coverage import NAMED_MARKER, run_scenario


@unittest.skipUnless(shutil.which("node"), "Node is required for the named framework adapter")
class NamedScenarioTests(unittest.TestCase):
    def test_file_only_and_skipped_tests_cannot_pass(self):
        with tempfile.TemporaryDirectory(prefix="rigel named scenario ") as directory:
            root = Path(directory).resolve()
            change = root / ".rigel/changes/reserve"
            change.mkdir(parents=True)
            (change / NAMED_MARKER).touch()
            test = root / "case.mjs"

            def commit(content):
                test.write_text(content, encoding="utf-8")
                subprocess.run(["git", "add", "case.mjs"], cwd=root, check=True)
                subprocess.run(["git", "-c", "user.name=Rigel Test", "-c", "user.email=fixture@example.invalid",
                                "commit", "-qm", "Fixture"], cwd=root, check=True)

            def run(name):
                (change / "plan-coverage.json").write_text(json.dumps({
                    "S1": {"tasks": ["T1"], "test": {"runner": "node", "file": "case.mjs", "name": name}},
                }), encoding="utf-8")
                with contextlib.redirect_stdout(io.StringIO()):
                    return run_scenario(root, "reserve", "S1", [], lambda: "fixture")

            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            commit("export {};")
            self.assertEqual(run("case.mjs"), 1)
            commit('import test from "node:test"; test.skip("planned", () => {});')
            self.assertEqual(run("planned"), 1)
            commit('import test from "node:test"; import assert from "node:assert/strict";'
                   'test("planned [case]", () => assert.strictEqual(2 + 2, 4));')
            self.assertEqual(run("missing"), 1)
            self.assertEqual(run("planned [case]"), 0)
