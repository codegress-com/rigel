"""A configured runtime is checked before generation and by project doctor."""

from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from rigel.catalog import catalog
from rigel.cli import main
from rigel.project import create
from rigel.project_runner import node_runtime_requirements, node_runtime_status


class RuntimeRequirementsTests(unittest.TestCase):
    def test_explicit_node_checks_validate_their_inputs(self):
        for invalid in (
            None, {}, {"minimum_version": "v22"}, {"builtins": ["fs"]}, {"builtins": ["node:fs", "node:fs"]},
        ):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, "node_runtime"):
                node_runtime_requirements({"requirements": ["node"], "node_runtime": invalid})
        with self.assertRaisesRegex(ValueError, "requires node"):
            node_runtime_requirements({"requirements": [], "node_runtime": {"minimum_version": "22.13.0"}})
        self.assertIsNone(node_runtime_status({"requirements": ["node"]}))

    @unittest.skipUnless(shutil.which("node"), "Node is required for the runtime probe")
    def test_node_version_and_builtin_probes_use_the_actual_runtime(self):
        config = {"requirements": ["node"], "node_runtime": {"minimum_version": "20.0.0", "builtins": ["node:fs"]}}
        ready, output = node_runtime_status(config)
        self.assertTrue(ready, output)
        self.assertIn("node:fs", output)
        config["node_runtime"] = {"minimum_version": "999.0.0", "builtins": ["node:rigel_unavailable"]}
        ready, output = node_runtime_status(config)
        self.assertFalse(ready)
        self.assertIn("requires at least 999.0.0", output)
        self.assertIn("missing built-ins: node:rigel_unavailable", output)

    @unittest.skipUnless(shutil.which("node") and shutil.which("make"), "Node and Make are required")
    def test_incompatible_profile_stops_before_generator_and_project_can_require_more(self):
        profiles = catalog()
        profile = profiles["web/vanilla"]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            self.assertEqual(main(["init", "--root", str(root)]), 0)
            destination = root / "not-generated"
            rejected = {**profile, "node_runtime": {"builtins": ["node:rigel_unavailable"]}}
            with self.assertRaisesRegex(ValueError, "missing built-ins"):
                create(destination, rejected)
            self.assertFalse(destination.exists())
            output = io.StringIO()
            with (patch("rigel.preflight.catalog", return_value={"web/vanilla": rejected}),
                  redirect_stdout(output), redirect_stderr(output)):
                self.assertEqual(main(["profile-preflight", "web/vanilla", "--root", str(root)]), 2)
            self.assertIn("missing built-ins: node:rigel_unavailable", output.getvalue())
            self.assertFalse((root / ".rigel/product/preflight/web/vanilla/result.json").exists())

            generated = root / "app"
            create(generated, profile)
            config_path = generated / ".rigel/project.json"
            config = json.loads(config_path.read_text(encoding="utf-8"))
            self.assertEqual(config["node_runtime"], profile["node_runtime"])
            config["node_runtime"] = rejected["node_runtime"]
            config_path.write_text(json.dumps(config), encoding="utf-8")
            output = io.StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["doctor", "--root", str(generated)]), 1)
            self.assertIn("missing built-ins: node:rigel_unavailable", output.getvalue())
