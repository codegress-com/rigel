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


class DataRiskTests(unittest.TestCase):
    specification = """Data impact: update
- R1 Update the underlying record.
- S1 [R1] Invalid input leaves data unchanged.
- S2 [R1] A failed transaction preserves the previous record.
- S3 [R1] A stale update reports a conflict.
- Risk invalid-input S1
- Risk failed-write S2
- Risk stale-update S3
"""

    def test_updates_require_distinct_observable_failures(self):
        from rigel.coverage import scenarios

        self.assertEqual(set(scenarios(self.specification)), {"S1", "S2", "S3"})
        for invalid in (
            self.specification.replace("- Risk stale-update S3\n", ""),
            self.specification.replace("stale-update S3", "stale-update S1"),
            self.specification.replace("stale-update S3", "stale-update S4"),
        ):
            with self.assertRaisesRegex(ValueError, "risk|Risk"):
                scenarios(invalid)

    def test_review_trace_needs_committed_write_boundary_and_exact_cases(self):
        from rigel.coverage import review_trace

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            change = root / ".rigel/changes/update"
            change.mkdir(parents=True)
            (change / NAMED_MARKER).touch()
            cases = ["S1", "S2", "S3"]
            mapping = {case: {"test": {"runner": "node", "file": "source.mjs", "name": case}} for case in cases}
            (change / "plan-coverage.json").write_text(json.dumps(mapping), encoding="utf-8")
            (root / "source.mjs").write_text("export {};\n", encoding="utf-8")
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "add", "source.mjs"], cwd=root, check=True)
            subprocess.run(["git", "-c", "user.name=Rigel Test", "-c", "user.email=fixture@example.invalid",
                            "commit", "-qm", "Fixture"], cwd=root, check=True)
            trace = {"R1": {"entry": "source.mjs", "rule": "source.mjs", "write": "source.mjs",
                            "scenarios": cases, "observation": "The transaction rejects a stale write."}}
            review_trace(root, "update", self.specification, trace)
            for key, bad in (("write", None), ("entry", "../source.mjs"), ("scenarios", ["S1"])):
                with self.assertRaises(ValueError):
                    review_trace(root, "update", self.specification, {"R1": {**trace["R1"], key: bad}})
