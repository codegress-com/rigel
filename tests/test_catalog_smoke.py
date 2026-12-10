"""A fresh catalog project exercises the generated Makefile and real server."""

import contextlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from rigel.cli import main
from rigel.verification import run_verification, verification_snapshot


@unittest.skipUnless(shutil.which("node") and shutil.which("make"), "Node and Make are required")
class CatalogSmokeTests(unittest.TestCase):
    def test_scaffold_evidence_and_unrun_docs_target(self):
        with tempfile.TemporaryDirectory() as directory:
            app = Path(directory).resolve() / "catalog-smoke"
            app.mkdir()

            def run(*args, expected=0):
                output = io.StringIO()
                with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                    status = main([*args, "--root", str(app)])
                self.assertEqual(status, expected, output.getvalue())
                return output.getvalue()

            run("init")
            run("context", "new")
            (app / ".rigel/brief.md").write_text("Display name: Catalog smoke\nConversation language: English\n")
            run("context", "brief")
            (app / ".rigel/product/detail.md").write_text("Product UI: none\n")
            (app / ".rigel/product/brand.md").write_text("Use the existing project identity.\n")
            run("profile-preflight", "web/vanilla")
            run("context", "roadmap")
            (app / ".rigel/product/roadmap.json").write_text(json.dumps({
                "profile": "web/vanilla",
                "iterations": [{"id": "home", "title": "Home page", "outcome": "Serve the project home.", "depends_on": []}],
            }))
            digest = run("roadmap").split()[-1]
            run("roadmap", "--record", digest)
            run("context", "spec")
            scope = app / ".rigel/changes/home"
            (scope / "spec.md").write_text(
                "Visual impact: none\nData impact: none\n- R1 Deliver a home page.\n- S1 [R1] The home page responds.\n")
            run("visual", "home", "none")
            run("approval", "home", "--record", run("approval", "home").strip())
            (scope / "design.md").write_text("Use the catalog server.\n")
            (scope / "tasks.md").write_text("- T1 Test the HTTP boundary.\n")
            (scope / "plan-coverage.json").write_text(json.dumps({
                "S1": {"tasks": ["T1"], "test": {"runner": "node", "file": "test/home.test.mjs",
                                                 "name": "the project home page is served over HTTP"}},
            }))
            run("checkpoint", "home", "plan", "--record")
            run("scaffold", "home")
            subprocess.run(["make", "install"], cwd=app, check=True, capture_output=True)
            run("readiness")
            spec = app / "test" / "home.test.mjs"
            spec.parent.mkdir()
            spec.write_text(r"""import test from "node:test";
import assert from "node:assert/strict";
import { once } from "node:events";
import { createApp } from "../server.mjs";

test("the project home page is served over HTTP", async () => {
  const app = createApp();
  app.listen(0, "127.0.0.1");
  await once(app, "listening");
  try {
    const response = await fetch("http://127.0.0.1:" + app.address().port);
    assert.equal(response.status, 200);
    assert.match(await response.text(), /<h1>catalog-smoke<\/h1>/);
  } finally {
    await new Promise(resolve => app.close(resolve));
  }
});
""", encoding="utf-8")

            def commit():
                subprocess.run(["git", "add", "."], cwd=app, check=True)
                subprocess.run(["git", "-c", "user.name=Rigel Test", "-c", "user.email=fixture@example.invalid",
                                "commit", "-qm", "Smoke fixture"], cwd=app, check=True)

            commit()
            receipt = lambda: "smoke"
            self.assertEqual(run_verification(app, "_product", receipt), 0)
            report, _ = verification_snapshot(app, "_product", receipt)
            self.assertEqual(report["target_coverage"]["lint"]["kind"], "syntax-only")
            self.assertEqual(report["target_coverage"]["lint"]["paths"], ["public/app.js"])
            self.assertEqual(report["target_coverage"]["docs"]["kind"], "entry-points-only")
            target = app / ".rigel/reports/_product/target-lint.json"
            original = target.read_bytes()
            target.write_bytes(original + b"\n")
            with self.assertRaisesRegex(ValueError, "evidence changed"):
                verification_snapshot(app, "_product", receipt)
            target.write_bytes(original)

            makefile = app / "Makefile"
            content = makefile.read_text(encoding="utf-8")
            makefile.write_text(content.replace("verify: doctor build lint test docs", "verify: doctor build lint test"),
                                encoding="utf-8")
            commit()
            self.assertEqual(run_verification(app, "_product", receipt), 1)
            report = json.loads((target.parent / "verification.json").read_text(encoding="utf-8"))
            self.assertIn("target-docs.json", report["evidence_error"])
