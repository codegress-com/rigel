"""Exercise the product workflow through its normal CLI entry point."""

import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from rigel.catalog import catalog
from rigel.cli import main
from rigel.preflight import profile_digest, scaffold_name
from rigel.verification import digest_file
from rigel.workflow import review_context

SPEC = "# Scope\nVisual impact: none\nData impact: none\n- R1 Manage a slot.\n- S1 [R1] The slot reflects the requested action.\n"


class ProductWorkflowTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="rigel product ")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.state = self.root / ".rigel"
        self.product = self.state / "product"
        self.profile = catalog()["web/nextjs"].copy()
        self.profile.update(generator=[sys.executable, "-c",
                                       "from pathlib import Path; import sys; Path(sys.argv[1]).mkdir()", "{name}"],
                            scaffold_files=[], dev_dependencies={}, lockfiles=["pnpm-lock.yaml"])
        current = patch("rigel.product.catalog", return_value={"web/nextjs": self.profile})
        current.start()
        self.addCleanup(current.stop)

    def run_cli(self, *args, exit_code=0, root_flag=True):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = main([*args, "--root", str(self.root)] if root_flag else list(args))
        self.assertEqual(code, exit_code, stdout.getvalue() + stderr.getvalue())
        return stdout.getvalue() + stderr.getvalue()

    def status(self):
        return self.run_cli("status", str(self.root), root_flag=False)

    def save(self, relative, content):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def git(self, *args):
        return subprocess.check_output(
            ("git", "-c", "user.name=Rigel Test", "-c", "user.email=fixture@example.invalid", *args),
            cwd=self.root, text=True,
        ).strip()

    def brief(self, ui_enabled=False, cross_regression=False):
        self.run_cli("init")
        self.run_cli("init")
        self.assertFalse((self.root / ".git").exists())
        self.assertFalse((self.state / "project.json").exists())
        self.assertIn("/rgx-new", self.status())
        self.assertIn("brief.md", self.run_cli("product", "new"))
        self.save(".rigel/brief.md", "Display name: Garden rota\nConversation language: Czech\n")
        self.run_cli("product", "brief")
        detail = f"Product UI: {'required' if ui_enabled else 'none'}\n"
        if cross_regression:
            detail += "Cross-iteration regression: required\n"
        self.save(".rigel/product/detail.md", detail)
        self.save(".rigel/product/brand.md", "Use the existing garden identity.")

    def seed_preflight(self, passed=True):
        base = self.product / "preflight/web/nextjs"
        reports = base / "reports"
        reports.mkdir(parents=True, exist_ok=True)
        for name in ("licenses.json", "cve.json", "result.json"):
            (reports / name).write_text("{}")
        lock = base / "inventories/pnpm-lock.yaml"
        lock.parent.mkdir(exist_ok=True)
        lock.write_text("lockfileVersion: 9.0\n")
        inventory = {"pnpm-lock.yaml": digest_file(lock)}
        (base / "result.json").write_text(json.dumps({
            "schema": 1, "profile": "web/nextjs", "profile_sha256": profile_digest(self.profile),
            "app_name": scaffold_name(self.root), "allowed_licenses": ["MIT"],
            "additions": [], "rationale": None, "inventories": inventory, "passed": passed,
            "inputs": {"allowed_licenses": ["MIT"], "dependency_free": None, "inputs_sha256": inventory},
            "reports": {path.name: digest_file(path) for path in reports.iterdir()},
        }))

    def approve_roadmap(self, items=None):
        self.seed_preflight()
        if items is None:
            items = [
                {"id": "reserve", "title": "Reserve", "outcome": "Reserve an available slot.", "depends_on": []},
                {"id": "cancel", "title": "Cancel", "outcome": "Reopen a reserved slot.", "depends_on": ["reserve"]},
            ]
        self.run_cli("product", "roadmap")
        self.save(".rigel/product/roadmap.json", json.dumps({"profile": "web/nextjs", "iterations": items}))
        digest = self.run_cli("roadmap").split()[-1]
        self.run_cli("roadmap", "--record", digest)

    def plan(self, identifier):
        self.save(f".rigel/changes/{identifier}/spec.md", SPEC)
        self.run_cli("visual", identifier, "none")
        approval = self.run_cli("approval", identifier).strip()
        self.run_cli("approval", identifier, "--record", approval)
        self.run_cli("prepare", "plan", identifier)
        self.save(f".rigel/changes/{identifier}/design.md", "One application behavior.")
        self.save(f".rigel/changes/{identifier}/tasks.md", "- T1 Deliver behavior and docs.")
        self.assertIn("plan-coverage.json", self.run_cli("checkpoint", identifier, "plan", "--record", exit_code=2))
        mapping = f".rigel/changes/{identifier}/plan-coverage.json"
        test = {"runner": "unittest", "file": "tests/scenarios.py", "name": f"Slots.test_{identifier}"}
        self.save(mapping, json.dumps({"S1": {"tasks": ["T999"], "test": test}}))
        self.assertIn("valid task IDs", self.run_cli("checkpoint", identifier, "plan", "--record", exit_code=2))
        self.save(mapping, json.dumps({"S1": {"tasks": ["T1"], "test": test}}))
        self.run_cli("checkpoint", identifier, "plan", "--record")

    def run_scenario(self, scope, case, exit_code=0):
        return self.run_cli("scenario-run", scope, case, exit_code=exit_code)

    def accept_iteration(self, identifier):
        path = f".rigel/changes/{identifier}"
        self.run_cli("prepare", "implement", identifier)
        self.save(f"{path}/implementation.md", "Implemented behavior and documentation.")
        self.run_cli("progress", identifier, "--set", "T1", "complete")
        self.run_cli("checkpoint", identifier, "implement", "--record")
        self.run_cli("verify", identifier)
        self.save(f"{path}/verification.md", "Executable local checks passed.")
        fields = "".join(f"{key}: {value}\n" for key, value in review_context(self.root, identifier).items())
        self.save(f"{path}/review.md", fields + "Reviewer: Synthetic review fixture\nDecision: pass\n")
        self.assertIn("executable check for S1", self.run_cli("context", "review", identifier, exit_code=2))
        no_op = self.run_cli("scenario-run", identifier, "S1", "--root", str(self.root),
                             "--command", sys.executable, "-c", "pass", exit_code=2, root_flag=False)
        self.assertIn("without --command", no_op)
        with patch.dict("os.environ", {"RIGEL_FIXTURE_SKIP": "1"}):
            self.assertIn("did not report a passing result", self.run_scenario(identifier, "S1", exit_code=1))
        self.assertIn("passing executable evidence", self.run_cli("checkpoint", identifier, "review", "--record", exit_code=2))
        self.run_scenario(identifier, "S1")
        self.run_cli("verify", identifier)
        self.assertIn("passing executable evidence", self.run_cli("verify", identifier, "--check", exit_code=2))
        self.run_scenario(identifier, "S1")
        fields = "".join(f"{key}: {value}\n" for key, value in review_context(self.root, identifier).items())
        self.save(f"{path}/review.md", fields + "Reviewer: Synthetic review fixture\nDecision: pass\n")
        self.assertIn("review-result.json", self.run_cli("checkpoint", identifier, "review", "--record", exit_code=2))
        stamp = self.root / path / "scenario-results/S1.json"
        result = {"reviewer": "Synthetic review fixture", "review_session": "independent-fixture",
                  "verification_receipt": review_context(self.root, identifier)["Verification receipt"],
                  "scenarios": {"S1": digest_file(stamp)},
                  "checks": {"implementation": "Task corresponds to application behavior.",
                             "engineering_rules": "Fixture follows its rules.",
                             "dependencies": "Dependency-free fixture."},
                  "findings": [{"summary": "Missing behavior in test fixture", "blocking": True}]}
        self.save(f"{path}/review-result.json", json.dumps(result))
        self.assertIn("Review trace", self.run_cli("checkpoint", identifier, "review", "--record", exit_code=2))
        result["requirement_trace"] = {"R1": {"entry": "reserve.txt", "rule": "reserve.txt",
                                       "write": None, "scenarios": ["S1"], "observation": "Fixture state matches the scenario."}}
        self.save(f"{path}/review-result.json", json.dumps(result))
        self.assertIn("Independent review is blocked", self.run_cli("checkpoint", identifier, "review", "--record", exit_code=2))
        result["findings"] = []
        self.save(f"{path}/review-result.json", json.dumps(result))
        self.run_cli("checkpoint", identifier, "review", "--record")
        self.run_cli("present-acceptance", identifier)
        receipt = json.loads((self.state / "changes" / identifier / "accept-presented.json").read_text())
        self.save(f"{path}/acceptance.md", f"Presentation: {receipt['Presentation']}\nRevision: {receipt['Revision']}\n"
                  "Accepted by: Synthetic user\nTarget coverage: test fixture\nDecision: accepted\n")
        self.save(f"{path}/baseline.md", "Enduring behavior.")
        self.run_cli("checkpoint", identifier, "accept", "--record")

    def test_two_iterations_archive_regression_and_product_acceptance(self):
        self.brief(cross_regression=True)
        self.assertIn("roadmap", self.run_cli("context", "spec", exit_code=2))
        self.approve_roadmap()
        self.assertIn("prerequisite", self.run_cli("context", "spec", "cancel", exit_code=2))
        self.assertIn("Change: reserve", self.run_cli("context", "spec"))
        self.assertIn("Change: reserve", self.run_cli("context", "spec"))
        self.assertIn("spec.md", self.run_cli("scaffold", "reserve", exit_code=2))
        self.save(".rigel/changes/reserve/spec.md", "Visual impact: none\n")
        self.run_cli("visual", "reserve", "none")
        self.assertIn("spec.md needs requirements", self.run_cli("approval", "reserve", exit_code=2))
        self.save(".rigel/changes/reserve/spec.md", SPEC.replace("Data impact: none\n", ""))
        self.assertIn("Record Data impact", self.run_cli("approval", "reserve", exit_code=2))
        self.plan("reserve")

        self.run_cli("scaffold")
        self.run_cli("scaffold")
        self.assertIn("Garden rota", (self.root / "README.md").read_text())
        config = json.loads((self.state / "project.json").read_text())
        (self.root / "pnpm-lock.yaml").unlink()
        config["lockfiles"] = []
        config["dependency_free"] = "Synthetic application."
        config["test_patterns"] = ["tests/behavior.sh"]
        config.pop("target_evidence")  # This fixture supplies its own Makefile.
        self.save(".rigel/project.json", json.dumps(config))
        self.save("tests/behavior.sh", "set -eu\ngrep -qx 'Can reserve' reserve.txt\n"
                                      "test ! -e cancel.txt || grep -qx 'Can cancel' cancel.txt\n")
        self.save("Makefile", "verify:\n\t@sh tests/behavior.sh\n"
                              "\t@printf '%s' '{\"files\":[\"tests/behavior.sh\"]}' > \"$$RIGEL_SCAN_REPORT_DIR/tests.json\"\n")
        self.save("tests/scenarios.py", """
import os
from pathlib import Path
import unittest

class Slots(unittest.TestCase):
    @unittest.skipIf(os.environ.get("RIGEL_FIXTURE_SKIP"), "test the skip gate")
    def test_reserve(self):
        self.assertEqual(Path("reserve.txt").read_text().strip(), "Can reserve")

    @unittest.skipIf(os.environ.get("RIGEL_FIXTURE_SKIP"), "test the skip gate")
    def test_cancel(self):
        self.assertEqual(Path("cancel.txt").read_text().strip(), "Can cancel")

    def test_journey(self):
        self.test_reserve()
        self.test_cancel()
""")
        self.save("reserve.txt", "Can reserve\n")
        self.save("docs/usage.md", "# Usage\nReserve an available slot.\n")
        self.git("add", "Makefile", ".rigel/project.json", "reserve.txt", "docs", "tests", "README.md", "AGENTS.md",
                 ".rigel/tools", ".rigel/engineering.md", ".rigel/stack-guide.md", ".rigel/stack-rules")
        self.git("commit", "-qm", "Deliver reservations")
        self.assertIn("Complete the planned tasks", self.run_cli("verify", exit_code=2))
        self.accept_iteration("reserve")
        self.assertIn("Archive reserve", self.run_cli("regression", exit_code=2))
        self.run_cli("archive", "--doc", "docs/usage.md")
        self.assertIn("Change: cancel", self.run_cli("context", "spec"))
        self.plan("cancel")
        self.save("cancel.txt", "Can cancel\n")
        self.save("docs/usage.md", "# Usage\nReserve or cancel a slot.\n")
        self.git("add", "cancel.txt", "docs/usage.md")
        self.git("commit", "-qm", "Deliver cancellation")
        self.accept_iteration("cancel")
        self.run_cli("archive", "--doc", "docs/usage.md")
        self.assertIn("reserve: archived", self.status())
        self.assertIn("cancel: archived", self.status())

        self.assertIn("regression-plan.json", self.run_cli("regression", exit_code=2))
        plan = ".rigel/product/regression-plan.json"
        journey = {"reserve-and-cancel": {"outcome": "Reserve and cancel the same slot.",
                   "test": {"runner": "unittest", "file": "tests/scenarios.py", "name": "Slots.test_journey"}}}
        self.save(plan, json.dumps(journey))

        self.save("reserve.txt", "Regressed\n")
        self.git("add", "reserve.txt")
        self.git("commit", "-qm", "Simulate regression")
        self.run_cli("regression", exit_code=1)
        self.assertIn("did not pass", self.run_cli("product", "handoff", exit_code=2))
        self.save("reserve.txt", "Can reserve\n")
        self.git("add", "reserve.txt")
        self.git("commit", "-qm", "Restore reservations")
        self.assertIn("Required scenario: journey/reserve-and-cancel", self.run_cli("regression"))
        self.assertIn("product scenario results", self.run_cli("product", "handoff", exit_code=2))
        receipt = next(line.rsplit(" ", 1)[-1] for line in self.run_cli("regression", "--check").splitlines()
                       if line.startswith("Regression receipt:"))
        self.save(".rigel/product/regression.md", f"Regression receipt: {receipt}\nTarget coverage: local fixture\n"
                  "Decision: pass\nReserve and cancel workflows exercised.\n")
        self.assertIn("executable check", self.run_cli("regression", "--record", exit_code=2))
        self.run_scenario("_product", "reserve/S1")
        self.run_scenario("_product", "cancel/S1")
        self.assertIn("journey/reserve-and-cancel", self.run_cli("regression", "--record", exit_code=2))
        replacement = self.run_cli("scenario-run", "_product", "journey/reserve-and-cancel",
                                   "--root", str(self.root), "--command", sys.executable, "-c", "pass",
                                   root_flag=False, exit_code=2)
        self.assertIn("without --command", replacement)
        self.run_scenario("_product", "journey/reserve-and-cancel")
        self.run_cli("regression", "--record")
        self.run_cli("product", "handoff")
        self.save(".rigel/product/handoff.md", f"Regression receipt: {receipt}\nTarget coverage: local fixture\n"
                  "Reserve and cancel workflows exercised.\n")
        shown = self.run_cli("product-handoff")
        digest = shown.splitlines()[-1].split()[-1]
        self.run_cli("product-handoff", "--record", digest)
        self.assertIn("Product accepted and handed off", self.status())
        log = self.state / "reports/reserve/verify.log"
        original_log = log.read_bytes()
        try:
            log.write_bytes(original_log + b"\n")
            blocked = json.loads(self.run_cli("context", "regression", "--json", exit_code=2))
            self.assertEqual(blocked["code"], "archive_evidence")
            self.assertEqual(blocked["artifact"], ".rigel/reports/reserve/verify.log")
            self.assertEqual(blocked["iteration"], "reserve")
            self.assertEqual(blocked["next"], "/rgx-regression")
            self.assertIn("Archivní důkaz se změnil", blocked["message"])
            self.assertIn(blocked["artifact"], blocked["message"])
        finally:
            log.write_bytes(original_log)
        backup = log.with_name("verify-backup.log")
        log.rename(backup)
        try:
            self.assertIn("Archived evidence is missing for reserve", self.run_cli("product-handoff", "--check", exit_code=2))
            blocked = json.loads(self.run_cli("context", "handoff", "--json", exit_code=2))
            self.assertEqual(blocked["code"], "archive_evidence")
            self.assertEqual(blocked["artifact"], ".rigel/reports/reserve/verify.log")
            self.assertIn("Archivní důkaz chybí", blocked["message"])
        finally:
            backup.rename(log)
        self.run_cli("product-handoff", "--check")
        evidence = self.product / "scenario-results/journey/reserve-and-cancel.log"
        original = evidence.read_bytes()
        evidence.write_bytes(b"edited")
        self.assertIn("passing executable evidence", self.run_cli("product-handoff", "--check", exit_code=2))
        evidence.write_bytes(original)
        self.run_cli("product-handoff", "--check")
        notes = self.product / "regression.md"
        notes.write_text(notes.read_text() + "Additional observed scenario.\n")
        self.run_cli("regression", "--record")
        self.assertIn("record explicit final acceptance", self.run_cli("product-handoff", "--check", exit_code=2))
        journey["reserve-and-cancel"]["outcome"] = "Changed approved regression evidence"
        self.save(plan, json.dumps(journey))
        self.assertIn("stale", self.run_cli("regression", "--check", exit_code=2))


    def test_adoption_and_phase_gates_apply_to_all_entry_points(self):
        self.save("existing.txt", "Existing app.")
        self.run_cli("onboard", str(self.root), root_flag=False)
        self.assertIn("/rgx-onboard", self.run_cli("change", "add-export", exit_code=2))
        self.assertIn("/rgx-onboard", self.run_cli("context", "spec", "add-export", exit_code=2))
        self.assertFalse((self.state / "changes/add-export").exists())
        self.save(".rigel/onboarding-baseline.md", "Observed project behavior.")
        digest = self.run_cli("baseline").split()[-1]
        self.run_cli("baseline", "--record", digest)
        ready = json.loads(self.run_cli("context", "spec", "add-export", "--json"))
        self.assertEqual((ready["status"], ready["id"]), ("ready", "add-export"))
        blocked = json.loads(self.run_cli("context", "implement", "add-export", "--json", exit_code=2))
        self.assertEqual(blocked["status"], "blocked")
        self.assertIn("/rgx-plan", blocked["reason"])
        self.assertEqual(blocked["next"], "/rgx-plan add-export")
        self.assertIn("/rgx-plan", self.run_cli("prepare", "implement", "add-export", exit_code=2))
        self.assertFalse((self.state / "changes/add-export/implementation.md").exists())

    def test_approved_specs_reject_invalid_coverage_and_unknown_supersession(self):
        self.brief()
        self.approve_roadmap()
        self.run_cli("context", "spec")
        filename = ".rigel/changes/reserve/spec.md"
        self.save(filename, SPEC + "- R2 Reject an invalid slot.\n")
        self.run_cli("visual", "reserve", "none")
        self.assertIn("Requirements without scenarios: R2", self.run_cli("approval", "reserve", exit_code=2))
        self.save(filename, SPEC.replace("[R1]", "[R2]"))
        self.assertIn("Unknown scenario requirements: R2", self.run_cli("approval", "reserve", exit_code=2))
        self.save(filename, SPEC + "- Supersedes other/S1\n")
        self.assertIn("previously archived scenarios", self.run_cli("approval", "reserve", exit_code=2))

    def test_czech_blockers_and_validated_decisions(self):
        self.run_cli("init")
        self.save(".rigel/brief.md", "Display name: Community library\nConversation language: Czech\n")
        result = json.loads(self.run_cli("context", "roadmap", "--json", exit_code=2))
        self.assertEqual((result["status"], result["code"], result["next"]), ("blocked", "detail", "/rgx-brief"))
        self.assertIn("Nejprve doplňte", result["message"])
        original = (self.product / "decisions.json").read_bytes()
        self.run_cli("decisions", "--set", "access", "--category", "access", "--status", "open",
                     "--statement", "How is membership checked?", exit_code=2)
        self.assertEqual((self.product / "decisions.json").read_bytes(), original)
        self.run_cli("decisions", "--set", "access", "--category", "access", "--status", "open",
                     "--statement", "How is membership checked?", "--intent", "Jen členové.")
        self.run_cli("decisions", "--set", "access", "--category", "access", "--status", "confirmed",
                     "--statement", "On one computer only.")
        data = json.loads(self.run_cli("decisions", "--check"))
        self.assertEqual(data["decisions"][0]["intent"], "Jen členové.")
        self.run_cli("decisions", "--set", "access-audience", "--category", "access", "--status", "confirmed",
                     "--access-mode", "restricted", "--statement", "Only members see the list.", "--intent", "Jen členové.")
        entries = json.loads(self.run_cli("decisions", "--check"))["decisions"]
        method = next(item for item in entries if item["id"] == "access-method")
        self.assertEqual(method["status"], "open")
        context = json.loads(self.run_cli("context", "brief", "--json"))
        self.assertTrue(any(path.endswith("product/detail.md") for path in context["files"]))
        self.save(".rigel/product/decisions.json", '{"decisions":[{"topic":"access"}]}')
        result = json.loads(self.run_cli("context", "brief", "--json", exit_code=2))
        self.assertEqual((result["code"], result["next"]), ("decisions", "/rgx-brief"))

    def test_roadmap_requires_verified_starter_evidence_before_a_scaffold(self):
        self.brief()
        self.run_cli("product", "roadmap")
        self.save(".rigel/product/roadmap.json", json.dumps({"profile": "web/nextjs", "iterations": [
            {"id": "reserve", "title": "Reserve", "outcome": "Reserve an available slot.", "depends_on": []}
        ]}))
        self.assertIn("rigel profile-preflight web/nextjs", self.run_cli("roadmap", exit_code=2))
        self.seed_preflight(passed=False)
        self.assertIn("starter preflight is blocked", self.run_cli("roadmap", exit_code=2))
        self.seed_preflight()
        digest = self.run_cli("roadmap").split()[-1]
        self.run_cli("roadmap", "--record", digest)
        (self.product / "preflight/web/nextjs/reports/licenses.json").unlink()
        self.assertIn("evidence changed", self.run_cli("context", "spec", exit_code=2))
        self.assertFalse((self.root / "package.json").exists())

    def test_access_assumption_blocks_scope_approval(self):
        self.brief()
        self.approve_roadmap()
        self.run_cli("context", "spec")
        self.save(".rigel/changes/reserve/spec.md", SPEC)
        self.run_cli("visual", "reserve", "none")
        decisions = [
            {"id": "booking-access", "category": "access", "status": "assumed",
             "statement": "Anyone with the URL can book.", "applies_to": ["reserve"]},
            {"id": "mobile-privacy", "category": "privacy", "status": "open",
             "statement": "Decide location data retention.", "applies_to": ["cancel"]},
        ]
        self.save(".rigel/product/decisions.json", json.dumps({"decisions": decisions}))
        self.assertIn("booking-access", self.run_cli("approval", "reserve", exit_code=2))
        decisions[0].update(status="confirmed", statement="Only owners of an invitation can book.")
        self.save(".rigel/product/decisions.json", json.dumps({"decisions": decisions}))
        digest = self.run_cli("approval", "reserve").strip()
        self.run_cli("approval", "reserve", "--record", digest)
        decisions[0]["statement"] = "Only signed-in volunteers can book."
        self.save(".rigel/product/decisions.json", json.dumps({"decisions": decisions}))
        self.assertIn("require user approval", self.run_cli("approval", "reserve", "--check", exit_code=2))

    def test_without_id_requires_a_choice_if_two_iterations_are_active(self):
        self.brief()
        items = [
            {"id": "reserve", "title": "Reserve", "outcome": "Reserve an available slot.", "depends_on": []},
            {"id": "reminder", "title": "Reminder", "outcome": "Remind the coordinator.", "depends_on": []},
        ]
        self.approve_roadmap(items)
        self.run_cli("context", "spec", "reminder")
        self.run_cli("context", "spec", "reserve")
        message = self.run_cli("context", "spec", exit_code=2)
        self.assertIn("reserve (Reserve)", message)
        self.assertIn("reminder (Reminder)", message)

    def test_project_direction_precedes_roadmap_and_can_use_existing_visual_runner(self):
        self.brief(ui_enabled=True)
        self.assertIn("/rgx-ui", self.status())
        self.assertIn("direction", self.run_cli("product", "roadmap", exit_code=2))
        self.assertIn("direction/spec.md", self.run_cli("context", "ui"))
        self.save(".rigel/product/direction/spec.md", "Visual impact: required\nShow a user booking a slot.\n")
        self.run_cli("prepare", "ui", "project-direction")
        self.run_cli("visual", "project-direction", "pending", "--kind", "first")
        self.assertIn("decision is pending", self.run_cli("product", "roadmap", exit_code=2))
        self.run_cli("visual", "project-direction", "deferred", "User approved validating the native UI on device.")
        self.assertIn("Project visual decision: deferred", self.run_cli("context", "ui"))
        self.approve_roadmap()
        self.assertIn("/rgx-spec", self.status())
        self.save(".rigel/product/brand.md", "Changed palette.")
        self.assertIn("Approve the current ordered roadmap", self.run_cli("context", "spec", exit_code=2))
