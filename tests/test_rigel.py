from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from rigel.catalog import ROOT, catalog, profile_rule_paths
from rigel.change import add_change, approval, fingerprint, one_change
from rigel.readiness import readiness
from rigel.progress import progress
from rigel.visual import visual
from rigel.project import adopt, apply_scaffold_files, create
from rigel.workflow import next_action
from rigel.context import print_context, source_recovery
from rigel.artifacts import prepare
from rigel.project_runner import read_config, report_sources, scan


class ProjectTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()

    def test_catalog_lists_all_first_profiles(self):
        self.assertEqual(set(catalog()), {"web/nextjs", "web/vanilla", "mobile/expo", "desktop/tauri"})

    def test_rule_paths_require_unique_local_markdown_files(self):
        for names in (["../data.md"], ["data.md", "data.md"]):
            with self.assertRaisesRegex(ValueError, "Invalid rule_files"):
                profile_rule_paths(self.root, {"rule_files": names})
        with self.assertRaisesRegex(ValueError, "Missing regular stack rule"):
            profile_rule_paths(self.root, {"rule_files": ["data.md"]})

    def test_onboard_preserves_existing_makefile_and_agent_rules(self):
        (self.root / "AGENTS.md").write_text("Existing guidance\n")
        (self.root / "Makefile").write_text("run:\n\tpnpm dev\n")
        (self.root / "package.json").write_text(json.dumps({
            "dependencies": {"next": "16.5.0"},
            "scripts": {"dev": "next dev", "test": "test-command"},
        }))
        (self.root / "pnpm-lock.yaml").touch()
        adopt(self.root)
        self.assertEqual((self.root / "AGENTS.md").read_text(), "Existing guidance\n")
        self.assertEqual((self.root / "Makefile").read_text(), "run:\n\tpnpm dev\n")
        self.assertTrue((self.root / ".rigel/makefile-reference").is_file())
        config = read_config(self.root)
        self.assertEqual(config["profile"], "web/nextjs")
        self.assertEqual(config["commands"]["test"], ["pnpm", "run", "test"])
        with self.assertRaisesRegex(ValueError, "already exists"):
            adopt(self.root)

    def test_init_stages_upstream_output_and_installs_makefile_contract(self):
        destination = self.root / "test-app"

        subprocess.run(["git", "init", "--quiet"], cwd=self.root, check=True)
        run = subprocess.run

        def fake_generate(args, cwd, **kwargs):
            if args[0] == "git":
                return run(args, cwd=cwd, **kwargs)
            self.assertEqual(Path(kwargs["env"]["NEXT_PRIVATE_TEST_CONFIG_DIR"]).parent, cwd)
            result = cwd / args[3]
            result.mkdir()
            (result / "README.md").write_text("Upstream README\n")
            return subprocess.CompletedProcess(args, 0)

        with patch("rigel.project.shutil.which", return_value="/tools/pnpm"), patch(
            "rigel.project.subprocess.run", side_effect=fake_generate
        ):
            create(destination, catalog()["web/nextjs"])
        self.assertIn("verify: doctor build lint test docs cve licenses", (destination / "Makefile").read_text())
        self.assertIn("make run", (destination / "README.md").read_text())
        self.assertEqual(subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"], cwd=destination, text=True
        ).strip(), str(destination))
        self.assertTrue((destination / "docs/development.md").is_file())
        profile = ROOT / "stacks/web/nextjs"
        for rule in ("data.md", "ui-and-tests.md"):
            self.assertEqual((destination / ".rigel/stack-rules" / rule).read_bytes(),
                             (profile / "rules" / rule).read_bytes())
        self.assertIn(".rigel/stack-rules/data.md", (destination / "AGENTS.md").read_text())

    def test_failed_generator_leaves_the_draft_and_no_destination(self):
        draft = self.root / ".rigel" / "drafts" / "first-project"
        draft.mkdir(parents=True)
        for name in ("brief.md", "spec.md", "brand.md"):
            (draft / name).write_text("Draft content")
        destination = self.root / "first-project"

        def fail_after_writing(args, cwd, **kwargs):
            (cwd / destination.name).mkdir()
            raise subprocess.CalledProcessError(1, args)

        with patch("rigel.project.shutil.which", return_value="/tools/pnpm"), patch(
            "rigel.project.subprocess.run", side_effect=fail_after_writing
        ):
            with self.assertRaisesRegex(ValueError, "Your draft is intact"):
                create(destination, catalog()["web/nextjs"], "first-project")
        self.assertFalse(destination.exists())
        self.assertEqual((draft / "spec.md").read_text(), "Draft content")
        self.assertEqual(list(self.root.glob(".rigel-init-*")), [])

    def test_scaffold_adaptation_requires_the_expected_upstream_file(self):
        project = self.root / "project"
        profile = self.root / "profile"
        project.mkdir()
        profile.mkdir()
        target = project / "hook.ts"
        target.write_text("upstream")
        (profile / "hook.ts").write_text("adapted")
        config = {"scaffold_files": [{
            "source": "hook.ts",
            "target": "hook.ts",
            "previous_sha256": hashlib.sha256(b"upstream").hexdigest(),
        }]}
        apply_scaffold_files(project, profile, config)
        self.assertEqual(target.read_text(), "adapted")
        with self.assertRaisesRegex(ValueError, "generator changed"):
            apply_scaffold_files(project, profile, config)

    def test_specification_change_invalidates_approval(self):
        (self.root / "seed.txt").touch()
        adopt(self.root)
        add_change(self.root, "add-export", strict=False)
        change = one_change(self.root, "add-export")
        with self.assertRaisesRegex(ValueError, "required fields"):
            approval(self.root, "add-export", None, False)
        (change / "spec.md").write_text("# A proposal")
        with self.assertRaisesRegex(ValueError, "visual decision"):
            approval(self.root, "add-export", None, False)
        visual(self.root, "add-export", "none", None, None, None)
        digest = fingerprint(change)
        with self.assertRaisesRegex(ValueError, "never presented"):
            approval(self.root, "add-export", digest, False)
        approval(self.root, "add-export", None, False)
        (change / "spec.md").write_text("# Revised scope")
        with self.assertRaisesRegex(ValueError, "reviewed inputs changed"):
            approval(self.root, "add-export", fingerprint(change), False)
        (change / "spec.md").write_text("# A proposal")
        approval(self.root, "add-export", digest, False)
        self.assertEqual(approval(self.root, "add-export", None, True), 0)
        (change / "spec.md").write_text("# Changed proposal\n")
        with self.assertRaisesRegex(ValueError, "require user approval"):
            approval(self.root, "add-export", None, True)

    def test_draft_parent_cannot_open_an_approvable_change(self):
        (self.root / ".rigel").mkdir()
        with self.assertRaisesRegex(ValueError, "Initialize or adopt"):
            add_change(self.root, "add-export", strict=False)
        with self.assertRaisesRegex(ValueError, "before final approval"):
            approval(self.root, "add-export", None, False)

    def test_pending_visual_routes_only_after_the_scope_is_written(self):
        (self.root / ".rigel").mkdir()
        (self.root / ".rigel/project.json").write_text("{}")
        add_change(self.root, "add-export", strict=False)
        self.assertTrue(next_action(self.root, "add-export").startswith("/rgx-spec"))
        change = one_change(self.root, "add-export")
        (change / "spec.md").write_text("# Add export\n\nVisual impact: required\n")
        self.assertTrue(next_action(self.root, "add-export").startswith("/rgx-ui add-export"))
        (change / "spec.md").write_text("# Add export\n\nVisual impact: none\n")
        self.assertTrue(next_action(self.root, "add-export").startswith("/rgx-spec add-export"))

    def test_draft_context_routes_a_wrong_ui_id_to_init(self):
        prepare(self.root, "draft", "first-project")
        draft = self.root / ".rigel/drafts/first-project"
        (draft / "spec.md").write_text("# Draft\nVisual impact: required.\n")
        from contextlib import redirect_stdout
        from io import StringIO
        out = StringIO()
        with redirect_stdout(out):
            self.assertEqual(print_context(self.root, "ui", "initial-scope"), 1)
        self.assertIn("Next: /rgx-init", out.getvalue())
        with self.assertRaisesRegex(ValueError, "/rgx-init"):
            prepare(self.root, "ui", "initial-scope")

    def test_required_visual_impact_cannot_be_recorded_as_nonvisual(self):
        (self.root / ".rigel").mkdir()
        (self.root / ".rigel/project.json").write_text("{}")
        add_change(self.root, "add-export", strict=False)
        one_change(self.root, "add-export").joinpath("spec.md").write_text("# Export\nVisual impact: required.\n")
        with self.assertRaisesRegex(ValueError, "contradicts"):
            visual(self.root, "add-export", "none", None, None, None)

    def test_source_recovery_refuses_to_stage_the_entire_workspace(self):
        with self.assertRaisesRegex(ValueError, "specific project-relative path"):
            source_recovery(self.root, ["."])

    def test_progress_leaves_planned_tasks_unchanged(self):
        (self.root / ".rigel").mkdir()
        (self.root / ".rigel/project.json").write_text("{}")
        add_change(self.root, "add-export", strict=False)
        tasks = one_change(self.root, "add-export") / "tasks.md"
        planned = "- [ ] T1 Add export\n- [ ] T2 Test export\n"
        tasks.write_text(planned)
        self.assertEqual(progress(self.root, "add-export", "T1", "complete"), 0)
        self.assertEqual(json.loads((tasks.parent / "progress.json").read_text())["tasks"], {"T1": "complete"})
        self.assertEqual(tasks.read_text(), planned)

    def test_readiness_runs_both_checks_even_when_first_fails(self):
        (self.root / "pnpm-lock.yaml").touch()
        adopt(self.root)
        with patch("rigel.readiness.subprocess.run", side_effect=[
            subprocess.CompletedProcess([], 1), subprocess.CompletedProcess([], 0),
        ]) as run:
            self.assertEqual(readiness(self.root), 1)
        self.assertEqual([call.args[0] for call in run.call_args_list], [("make", "cve"), ("make", "licenses")])

    def test_missing_dependency_inventory_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "No supported dependency inventory"):
            report_sources(self.root, {"lockfiles": []})
        with self.assertRaisesRegex(ValueError, "inventory is missing"):
            report_sources(self.root, {"lockfiles": ["pnpm-lock.yaml"]})

    def test_license_scan_requires_metadata_and_persists_evidence(self):
        (self.root / ".rigel").mkdir()
        lockfile = self.root / "pnpm-lock.yaml"
        lockfile.touch()
        config = {"lockfiles": ["pnpm-lock.yaml"], "allowed_licenses": ["MIT"]}
        result = {"results": [{
            "source": {"path": str(lockfile)},
            "packages": [{"package": {"name": "sample-library"}}],
        }]}
        with patch("rigel.project_runner.subprocess.run", return_value=subprocess.CompletedProcess(
            [], 0, json.dumps(result), ""
        )):
            with self.assertRaisesRegex(ValueError, "metadata requires review"):
                scan(self.root, config, "licenses")
        self.assertTrue((self.root / ".rigel/reports/licenses.json").is_file())


if __name__ == "__main__":
    unittest.main()
