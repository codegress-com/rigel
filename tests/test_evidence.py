"""Regressions for missing, stale and incomplete proof."""

import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from rigel.evidence import checked_artifacts
from rigel.project_runner import report_sources
from rigel.catalog import ROOT


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.reports = self.root / "reports"
        self.reports.mkdir()

    def test_requires_both_scans_for_the_correct_inventory(self):
        (self.root / "pnpm-lock.yaml").touch()
        config = {"lockfiles": ["pnpm-lock.yaml"], "allowed_licenses": ["MIT"]}
        report = {"results": [{"source": {"path": "pnpm-lock.yaml"}, "packages": [
            {"package": {"name": "sample", "version": "1"}, "licenses": ["MIT"]},
        ]}]}
        (self.reports / "cve.json").write_text(json.dumps(report))
        with self.assertRaisesRegex(ValueError, "Missing evidence: licenses"):
            checked_artifacts(self.root, config, self.reports)
        report["results"][0]["source"]["path"] = "elsewhere.json"
        (self.reports / "licenses.json").write_text(json.dumps(report))
        with self.assertRaisesRegex(ValueError, "Unexpected or empty inventory"):
            checked_artifacts(self.root, config, self.reports)

    def test_explicit_no_dependencies_rejects_a_declared_dependency(self):
        config = {"lockfiles": [], "dependency_free": "No package dependencies."}
        self.assertEqual(report_sources(self.root, config), set())
        (self.root / "package.json").write_text('{"dependencies":{"some-package":"1"}}')
        with self.assertRaisesRegex(ValueError, "declares dependencies"):
            report_sources(self.root, config)

    @unittest.skipUnless(shutil.which("node"), "requires Node")
    def test_node_reporter_detects_omitted_suite(self):
        for name in ("alpha", "beta"):
            (self.root / f"{name}.test.cjs").write_text(f'require("node:test")("{name}", () => {{}});')
        reporter = ROOT / "scripts/test-reporter.cjs"
        command = ["node", "--test", f"--test-reporter={reporter}"]
        from os import environ
        environment = {**environ, "RIGEL_SCAN_REPORT_DIR": str(self.reports)}
        result = subprocess.run([*command, "alpha.test.cjs"], cwd=self.root, env=environment, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        config = {"lockfiles": [], "dependency_free": "Synthetic app with built-in tests."}
        with self.assertRaisesRegex(ValueError, "beta.test.cjs"):
            checked_artifacts(self.root, config, self.reports)
        (self.reports / "tests.json").unlink()
        subprocess.run(command, cwd=self.root, env=environment, check=True, capture_output=True)
        self.assertEqual(checked_artifacts(self.root, config, self.reports), ["tests.json"])
