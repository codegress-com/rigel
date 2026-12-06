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
from rigel.workflow import review_context


class ProductWorkflowTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="rigel product ")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.state = self.root / ".rigel"
        self.product = self.state / "product"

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

    def brief(self, ui_enabled=False):
        self.run_cli("init")
        self.run_cli("init")
        self.assertFalse((self.root / ".git").exists())
        self.assertFalse((self.state / "project.json").exists())
        self.assertIn("/rgx-new", self.status())
        self.assertIn("brief.md", self.run_cli("product", "new"))
        self.save(".rigel/brief.md", "Display name: Garden rota\nConversation language: Czech\n")
        self.run_cli("product", "brief")
        self.save(".rigel/product/detail.md", f"Product UI: {'required' if ui_enabled else 'none'}\n")
        self.save(".rigel/product/brand.md", "Use the existing garden identity.")

    def approve_roadmap(self, items=None):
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
        self.save(f".rigel/changes/{identifier}/spec.md", "# Scope\nVisual impact: none\n")
        self.run_cli("visual", identifier, "none")
        approval = self.run_cli("approval", identifier).strip()
        self.run_cli("approval", identifier, "--record", approval)
        self.run_cli("prepare", "plan", identifier)
        self.save(f".rigel/changes/{identifier}/design.md", "One application behavior.")
        self.save(f".rigel/changes/{identifier}/tasks.md", "- T1 Deliver behavior and docs.")
        self.run_cli("checkpoint", identifier, "plan", "--record")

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
        self.run_cli("checkpoint", identifier, "review", "--record")
        self.run_cli("present-acceptance", identifier)
        receipt = json.loads((self.state / "changes" / identifier / "accept-presented.json").read_text())
        self.save(f"{path}/acceptance.md", f"Presentation: {receipt['Presentation']}\nRevision: {receipt['Revision']}\n"
                  "Accepted by: Synthetic user\nTarget coverage: test fixture\nDecision: accepted\n")
        self.save(f"{path}/baseline.md", "Enduring behavior.")
        self.run_cli("checkpoint", identifier, "accept", "--record")

    def test_two_iterations_archive_regression_and_product_acceptance(self):
        self.brief()
        self.assertIn("roadmap", self.run_cli("context", "spec", exit_code=2))
        self.approve_roadmap()
        self.assertIn("prerequisite", self.run_cli("context", "spec", "cancel", exit_code=2))
        self.assertIn("Change: reserve", self.run_cli("context", "spec"))
        self.assertIn("Change: reserve", self.run_cli("context", "spec"))
        self.assertIn("spec.md", self.run_cli("scaffold", "reserve", exit_code=2))
        self.plan("reserve")

        fixture_profile = catalog()["web/nextjs"].copy()
        fixture_profile.update(generator=[sys.executable, "-c",
                                          "from pathlib import Path; import sys; Path(sys.argv[1]).mkdir()", "{name}"],
                               scaffold_files=[], dev_dependencies={}, lockfiles=[])
        with patch("rigel.product.catalog", return_value={"web/nextjs": fixture_profile}):
            self.run_cli("scaffold")
            self.run_cli("scaffold")
        self.assertIn("Garden rota", (self.root / "README.md").read_text())
        config = json.loads((self.state / "project.json").read_text())
        config["dependency_free"] = "Synthetic application."
        config["test_patterns"] = ["tests/behavior.sh"]
        self.save(".rigel/project.json", json.dumps(config))
        self.save("tests/behavior.sh", "set -eu\ngrep -qx 'Can reserve' reserve.txt\n"
                                      "test ! -e cancel.txt || grep -qx 'Can cancel' cancel.txt\n")
        self.save("Makefile", "verify:\n\t@sh tests/behavior.sh\n"
                              "\t@printf '%s' '{\"files\":[\"tests/behavior.sh\"]}' > \"$$RIGEL_SCAN_REPORT_DIR/tests.json\"\n")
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

        self.save("reserve.txt", "Regressed\n")
        self.git("add", "reserve.txt")
        self.git("commit", "-qm", "Simulate regression")
        self.run_cli("regression", exit_code=1)
        self.assertIn("did not pass", self.run_cli("product", "handoff", exit_code=2))
        self.save("reserve.txt", "Can reserve\n")
        self.git("add", "reserve.txt")
        self.git("commit", "-qm", "Restore reservations")
        self.run_cli("regression")
        self.assertIn("product scenario results", self.run_cli("product", "handoff", exit_code=2))
        receipt = next(line.rsplit(" ", 1)[-1] for line in self.run_cli("regression", "--check").splitlines()
                       if line.startswith("Regression receipt:"))
        self.save(".rigel/product/regression.md", f"Regression receipt: {receipt}\nTarget coverage: local fixture\n"
                  "Decision: pass\nReserve and cancel workflows exercised.\n")
        self.run_cli("regression", "--record")
        self.run_cli("product", "handoff")
        self.save(".rigel/product/handoff.md", f"Regression receipt: {receipt}\nTarget coverage: local fixture\n"
                  "Reserve and cancel workflows exercised.\n")
        shown = self.run_cli("product-handoff")
        digest = shown.splitlines()[-1].split()[-1]
        self.run_cli("product-handoff", "--record", digest)
        self.assertIn("Product accepted and handed off", self.status())
        notes = self.product / "regression.md"
        notes.write_text(notes.read_text() + "Additional observed scenario.\n")
        self.run_cli("regression", "--record")
        self.assertIn("record explicit final acceptance", self.run_cli("product-handoff", "--check", exit_code=2))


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
        self.approve_roadmap()
        self.assertIn("/rgx-spec", self.status())
        self.save(".rigel/product/brand.md", "Changed palette.")
        self.assertIn("Approve the current ordered roadmap", self.run_cli("context", "spec", exit_code=2))
