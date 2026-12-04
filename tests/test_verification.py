from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from rigel.change import add_change, approval, fingerprint, one_change
from rigel.visual import visual
from rigel.workflow import checkpoint, next_action
from rigel.verification import check_verification, run_verification


class VerificationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.git("init", "--quiet")
        (self.root / ".rigel").mkdir()
        (self.root / ".rigel/project.json").write_text("{}")
        self.git("add", ".rigel/project.json")
        (self.root / "source.txt").write_text("first revision\n")
        (self.root / "Makefile").write_text(
            'verify:\n\t@echo "verification ran"\n\t@test "$$RIGEL_FAIL_FIXTURE" != 1\n'
        )
        self.commit_sources()
        self.identifier = "add-export"
        add_change(self.root, self.identifier)
        self.change = one_change(self.root, self.identifier)
        (self.change / "spec.md").write_text("# Fixture scope")
        visual(self.root, self.identifier, "none", None, None, None)
        self.approve()
        self.reports = self.root / ".rigel" / "reports" / self.identifier

    def git(self, *args):
        return subprocess.check_output(
            ("git", "-c", "user.name=Rigel Test", "-c", "user.email=fixture@example.invalid", *args),
            cwd=self.root, text=True,
        ).strip()

    def commit_sources(self):
        self.git("add", "source.txt", "Makefile")
        self.git("commit", "--quiet", "-m", "Set fixture source revision")

    def approve(self):
        approval(self.root, self.identifier, None, False)
        approval(self.root, self.identifier, fingerprint(self.change), False)

    def verify(self):
        return run_verification(self.root, self.identifier)

    def check(self):
        return check_verification(self.root, self.identifier)

    def test_records_real_make_output_and_rejects_changed_code(self):
        self.assertEqual(self.verify(), 0)
        evidence = json.loads((self.reports / "verification.json").read_text())
        self.assertEqual(evidence["commit"], self.git("rev-parse", "HEAD"))
        self.assertEqual(evidence["approved_spec_sha256"], fingerprint(self.change))
        self.assertIn("verification ran", (self.reports / "verify.log").read_text())
        (self.change / "review.md").write_text("Local review record")
        self.assertEqual(self.check(), 0)
        (self.root / "source.txt").write_text("second revision")
        with self.assertRaisesRegex(ValueError, "set aside application changes"):
            self.check()
        self.commit_sources()
        with self.assertRaisesRegex(ValueError, "stale"):
            self.check()

    def test_new_approval_and_tampered_output_invalidate_evidence(self):
        self.assertEqual(self.verify(), 0)
        (self.change / "spec.md").write_text("# Revised scope")
        self.approve()
        with self.assertRaisesRegex(ValueError, "stale"):
            self.check()
        self.assertEqual(self.verify(), 0)
        (self.reports / "verify.log").write_text("Replacement output")
        with self.assertRaisesRegex(ValueError, "missing or changed"):
            self.check()

    def test_failed_rerun_replaces_the_prior_pass(self):
        self.assertEqual(self.verify(), 0)
        with patch.dict(os.environ, {"RIGEL_FAIL_FIXTURE": "1"}):
            self.assertEqual(self.verify(), 1)
        evidence = json.loads((self.reports / "verification.json").read_text())
        self.assertTrue(json.loads(next((self.reports / "history").glob("*/verification.json")).read_text())["passed"])
        self.assertFalse(evidence["passed"])
        self.assertNotEqual(evidence["exit_code"], 0)
        with self.assertRaisesRegex(ValueError, "did not pass"):
            self.check()

    def test_source_mutation_during_a_passing_command_fails_verification(self):
        (self.root / "Makefile").write_text('verify:\n\t@echo modified > source.txt\n')
        self.commit_sources()
        self.assertEqual(self.verify(), 1)
        evidence = json.loads((self.reports / "verification.json").read_text())
        self.assertFalse(evidence["passed"])
        self.assertFalse(evidence["source_unchanged"])

    def test_storage_review_needs_all_evidence_and_routes_current_findings(self):
        (self.change / "spec.md").write_text("# Browser storage\n\nPersistence: browser-local\n")
        self.approve()
        (self.change / "design.md").write_text("Design")
        (self.change / "tasks.md").write_text("- T1 Test persistence")
        checkpoint(self.root, self.identifier, "plan", True)
        self.assertEqual(self.verify(), 0)
        (self.change / "verification.md").write_text("Verified")
        review = self.change / "review.md"
        review.write_text("Decision: pass\n")
        with self.assertRaisesRegex(ValueError, "browser storage recovery"):
            checkpoint(self.root, self.identifier, "review", True)

        visuals = self.change / "implemented-ui"
        visuals.mkdir()
        (visuals / "browser.log").write_text("Test output")
        items = {name: {"passed": True, "command": "make test", "artifact": "browser.log"}
                 for name in ("reopen", "malformed", "overlapping_write")}
        (visuals / "storage-evidence.json").write_text(json.dumps(items))
        self.assertEqual(checkpoint(self.root, self.identifier, "review", True), 0)

        current = json.loads((self.reports / "verification.json").read_text())
        lines = f"Revision: {current['commit']}\nApproved specification: {current['approved_spec_sha256']}\n"
        review.write_text(lines + "Decision: changes-requested\n")
        self.assertEqual(next_action(self.root, self.identifier), "/rgx-implement (review requests changes)")
        review.write_text(lines.replace(current["approved_spec_sha256"], "previous") + "Decision: changes-requested\n")
        self.assertTrue(next_action(self.root, self.identifier).startswith("/rgx-review"))

    def test_an_active_run_prevents_a_second_check_or_run(self):
        self.assertEqual(self.verify(), 0)
        (self.reports.parent / ".verify.lock").mkdir()
        with self.assertRaisesRegex(ValueError, "in progress"):
            self.check()
        with self.assertRaisesRegex(ValueError, "lock is present"):
            self.verify()


if __name__ == "__main__":
    unittest.main()
