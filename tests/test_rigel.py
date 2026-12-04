from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from rigel.catalog import catalog
from rigel.change import add_change, approval, fingerprint, one_change
from rigel.project import adopt, apply_scaffold_files, create
from rigel.project_runner import read_config, report_sources, scan


class ProjectTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()

    def test_catalog_lists_all_first_profiles(self):
        self.assertEqual(set(catalog()), {"web/nextjs", "mobile/expo", "desktop/tauri"})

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

        def fake_generate(args, cwd, check, timeout):
            result = cwd / args[3]
            result.mkdir()
            (result / "README.md").write_text("Upstream README\n")
            return subprocess.CompletedProcess(args, 0)

        with patch("rigel.project.shutil.which", return_value="/tools/pnpm"), patch(
            "rigel.project.subprocess.run", side_effect=fake_generate
        ):
            create(destination, catalog()["web/nextjs"])
        self.assertIn("verify: doctor build lint test docs cve licenses", (destination / "Makefile").read_text())
        self.assertEqual((destination / "README.md").read_text(), "Upstream README\n")
        self.assertTrue((destination / "docs/development.md").is_file())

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
        add_change(self.root, "add-export")
        change = one_change(self.root, "add-export")
        digest = fingerprint(change)
        approval(self.root, "add-export", digest, False)
        self.assertEqual(approval(self.root, "add-export", None, True), 0)
        (change / "spec.md").write_text("# Changed proposal\n")
        with self.assertRaisesRegex(ValueError, "require user approval"):
            approval(self.root, "add-export", None, True)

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
