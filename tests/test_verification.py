from __future__ import annotations

from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import struct
import subprocess
import tempfile
import unittest
import zlib
from unittest.mock import patch

from rigel.change import add_change, approval, fingerprint, one_change
from rigel.design_quality import MARKER as DESIGN_MARKER
from rigel.visual import visual
from rigel.workflow import checkpoint, next_action, present_acceptance, review_context
from rigel.storage import STORAGE_CASES
from rigel.verification import check_verification, digest_file, run_verification


class VerificationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.git("init", "--quiet")
        (self.root / ".rigel").mkdir()
        (self.root / ".rigel/project.json").write_text(json.dumps({"lockfiles": [], "dependency_free": "Synthetic app with no dependencies."}))
        self.git("add", ".rigel/project.json")
        (self.root / "source.txt").write_text("first revision\n")
        (self.root / "Makefile").write_text(
            'verify:\n\t@echo "verification ran"\n\t@test "$$RIGEL_FAIL_FIXTURE" != 1\n'
        )
        self.commit_sources()
        self.identifier = "add-export"
        add_change(self.root, self.identifier, strict=False)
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

    def test_visual_review_requires_evidence_and_explicit_ui_acceptance(self):
        (self.change / DESIGN_MARKER).touch()
        (self.change / "spec.md").write_text("# Visual change\nVisual impact: required\nUI targets: desktop, narrow\n")
        visual(self.root, self.identifier, "deferred", "Fixture approval to test implemented UI directly.", None, None)
        self.approve()
        (self.change / "design.md").write_text("Design")
        (self.change / "tasks.md").write_text("- T1 Implement the scope")
        checkpoint(self.root, self.identifier, "plan", True)
        self.assertEqual(self.verify(), 0)
        (self.change / "verification.md").write_text("Observable verification")
        fields = "".join(f"{key}: {value}\n" for key, value in review_context(self.root, self.identifier).items())
        (self.change / "review.md").write_text(fields + "Reviewer: Independent reviewer\nDecision: pass\n")
        with self.assertRaisesRegex(ValueError, "coverage.json"):
            checkpoint(self.root, self.identifier, "review", True)

        visuals = self.change / "implemented-ui"
        visuals.mkdir()
        (visuals / "coverage.json").write_text(json.dumps({"desktop": "desktop.png"}))
        with self.assertRaisesRegex(ValueError, "narrow"):
            checkpoint(self.root, self.identifier, "review", True)
        (visuals / "coverage.json").write_text(json.dumps({"desktop": "desktop.png", "narrow": "narrow.png"}))
        (visuals / "desktop.png").write_text("No screenshot")
        (visuals / "narrow.png").write_text("No screenshot")
        with self.assertRaisesRegex(ValueError, "Capture a PNG"):
            checkpoint(self.root, self.identifier, "review", True)
        def chunk(name, data):
            return struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name + data))

        for width, name in ((1440, "desktop.png"), (390, "narrow.png")):
            header = struct.pack(">IIBBBBB", width, 1, 8, 2, 0, 0, 0)
            pixels = b"\0" + b"\xff" * width * 3
            (visuals / name).write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
                                        + chunk(b"IDAT", zlib.compress(pixels)) + chunk(b"IEND", b""))
        self.assertEqual(checkpoint(self.root, self.identifier, "review", True), 0)

        output = StringIO()
        with redirect_stdout(output):
            present_acceptance(self.root, self.identifier)
        self.assertIn("Visual decision: explicit user approval required", output.getvalue())
        self.assertIn(f"Implemented UI (desktop): {visuals / 'desktop.png'}", output.getvalue())
        self.assertIn(f"Implemented UI (narrow): {visuals / 'narrow.png'}", output.getvalue())

        presentation = json.loads((self.change / "accept-presented.json").read_text())
        notes = (f"Presentation: {presentation['Presentation']}\nRevision: {presentation['Revision']}\n"
                 "Accepted by: Pilot user\nTarget coverage: Chromium\nDecision: accepted\n")
        acceptance = self.change / "acceptance.md"
        acceptance.write_text(notes)
        (self.change / "baseline.md").write_text("Accepted baseline")
        baseline = self.root / ".rigel/specs/changes" / (self.identifier + ".md")
        with self.assertRaisesRegex(ValueError, "Visual decision"):
            checkpoint(self.root, self.identifier, "accept", True)
        acceptance.write_text(notes + "Visual decision: changes-requested\nVisual evidence reviewed: desktop.png\n")
        with self.assertRaisesRegex(ValueError, "Visual decision"):
            checkpoint(self.root, self.identifier, "accept", True)
        self.assertFalse(baseline.exists())
        acceptance.write_text(notes + "Visual decision: accepted\n")
        with self.assertRaisesRegex(ValueError, "Visual evidence reviewed"):
            checkpoint(self.root, self.identifier, "accept", True)
        acceptance.write_text(notes + "Visual decision: accepted\nVisual evidence reviewed: desktop.png and narrow.png\n")
        self.assertEqual(checkpoint(self.root, self.identifier, "accept", True), 0)
        self.assertEqual(checkpoint(self.root, self.identifier, "accept", False), 0)
        self.assertTrue(baseline.is_file())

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
        context = review_context(self.root, self.identifier)
        items = {name: {"passed": True, "command": "make test", "artifact": "browser.log",
                        "sha256": digest_file(visuals / "browser.log")} for name in STORAGE_CASES}
        items["revision"] = context["Revision"]
        items["approved_spec_sha256"] = context["Approved specification"]
        receipt = visuals / "storage-evidence.json"
        incomplete = dict(items)
        incomplete.pop("impossible_date")
        receipt.write_text(json.dumps(incomplete))
        with self.assertRaisesRegex(ValueError, "impossible_date"):
            checkpoint(self.root, self.identifier, "review", True)
        receipt.write_text(json.dumps(items))
        lines = "".join(f"{key}: {value}\n" for key, value in context.items()) + "Reviewer: Independent test reviewer\n"
        review.write_text(lines + "Decision: pass\n")
        self.assertEqual(checkpoint(self.root, self.identifier, "review", True), 0)

        review.write_text(lines + "Decision: changes-requested\n")
        self.assertEqual(next_action(self.root, self.identifier), "/rgx-implement add-export (review requests changes)")
        review.write_text(lines.replace(context["Approved specification"], "previous") + "Decision: changes-requested\n")
        self.assertTrue(next_action(self.root, self.identifier).startswith("/rgx-review"))

    def record_review(self):
        context = review_context(self.root, self.identifier)
        fields = "".join(f"{key}: {value}\n" for key, value in context.items())
        (self.change / "review.md").write_text(fields + "Reviewer: Independent reviewer\nDecision: pass\n")
        checkpoint(self.root, self.identifier, "review", True)

    def test_old_review_and_acceptance_cannot_be_promoted(self):
        (self.change / "design.md").write_text("Design")
        (self.change / "tasks.md").write_text("- T1 Test implementation")
        checkpoint(self.root, self.identifier, "plan", True)
        self.assertEqual(self.verify(), 0)
        self.assertTrue(next_action(self.root, self.identifier).startswith("/rgx-verify"))
        (self.change / "verification.md").write_text("Verified")
        self.record_review()
        acceptance = self.change / "acceptance.md"
        acceptance.write_text("Decision: accepted\n")
        (self.change / "baseline.md").write_text("Accepted baseline")
        with self.assertRaisesRegex(ValueError, "present-acceptance"):
            checkpoint(self.root, self.identifier, "accept", True)
        present_acceptance(self.root, self.identifier)
        presentation = json.loads((self.change / "accept-presented.json").read_text())
        fields = f"Presentation: {presentation['Presentation']}\nRevision: {presentation['Revision']}\n"
        acceptance.write_text(fields + "Accepted by: Pilot user\nTarget coverage: Chromium\nDecision: accepted\n")
        self.assertEqual(checkpoint(self.root, self.identifier, "accept", True), 0)
        with acceptance.open("a") as notes:
            notes.write("Decision: accepted\n")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            checkpoint(self.root, self.identifier, "accept", True)
        acceptance.write_text(acceptance.read_text().removesuffix("Decision: accepted\n"))
        (self.root / "source.txt").write_text("New source")
        self.commit_sources()
        self.assertEqual(self.verify(), 0)
        with self.assertRaisesRegex(ValueError, "Revision.*current"):
            checkpoint(self.root, self.identifier, "review", True)
        self.record_review()
        with self.assertRaisesRegex(ValueError, "present-acceptance"):
            checkpoint(self.root, self.identifier, "accept", True)

    def test_make_success_cannot_replace_scan_evidence(self):
        lock = self.root / "pnpm-lock.yaml"
        lock.touch()
        config = self.root / ".rigel/project.json"
        config.write_text(json.dumps({"lockfiles": [lock.name], "allowed_licenses": ["MIT"]}))
        self.git("add", lock.name, ".rigel/project.json")
        self.git("commit", "--quiet", "-m", "Declare fixture inventory")
        self.assertEqual(self.verify(), 1)
        with self.assertRaisesRegex(ValueError, "Missing evidence: cve"):
            self.check()

    def test_an_active_run_prevents_a_second_check_or_run(self):
        self.assertEqual(self.verify(), 0)
        (self.reports.parent / ".verify.lock").mkdir()
        with self.assertRaisesRegex(ValueError, "in progress"):
            self.check()
        with self.assertRaisesRegex(ValueError, "lock is present"):
            self.verify()


if __name__ == "__main__":
    unittest.main()
