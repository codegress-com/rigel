"""Exercise the browser contract when a local Playwright module is supplied."""

import json
import os
from pathlib import Path
import tempfile
import unittest

from rigel.artifacts import prepare
from rigel.change import add_change, approval, one_change
from rigel.visual import check_preview, visual


@unittest.skipUnless(os.environ.get("RIGEL_TEST_PLAYWRIGHT"), "set RIGEL_TEST_PLAYWRIGHT to run Chromium")
class VisualPreviewTests(unittest.TestCase):
    def test_first_design_checks_two_viewports_and_rejects_stale_evidence(self):
        with tempfile.TemporaryDirectory(prefix="rigel browser ") as sandbox:
            root = Path(sandbox).resolve()
            (root / ".rigel").mkdir()
            (root / ".rigel/project.json").write_text("{}")
            change_id = "reading-list"
            add_change(root, change_id)
            prepare(root, "ui", change_id)
            change = one_change(root, change_id)
            (change / "spec.md").write_text("# Reading list with a local preview\n")
            (change / "ui.md").write_text("# Screen comparison\n\nVisual review: pass\n")
            self.assertEqual(visual(root, change_id, "pending", None, None, "first"), 0)
            ui = change / "ui"
            css = ui / "shared.css"
            css.write_text("body { font: 1rem system-ui; margin: 24px; }\n")
            options = ["list.html", "split.html", "grouped.html"]
            document = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Reading list</title><link rel="stylesheet" href="shared.css"></head>
<body><main><h1>Reading list</h1><p class="article">Winter garden</p>
<button type="button">Mark article read</button></main>
<script>document.querySelector("button").onclick = () => document.querySelector(".article").remove();</script>
</body></html>"""
            for option in options:
                (ui / option).write_text(document.replace("<main>", '<main data-layout="' + option + '">'))
            (ui / "preview-plan.json").write_text(json.dumps({
                "options": options,
                "stylesheet": "shared.css",
                "references": [
                    {"url": f"https://example.invalid/{index}", "observed": "Narrow list",
                     "adopt": "Clear title", "avoid": "Hidden fields"} for index in range(3)
                ],
                "baseline": [
                    {"action": "count", "selector": ".article", "value": 1},
                    {"action": "text", "selector": ".article", "value": "Winter garden"},
                ],
                "journey": [
                    {"action": "click", "selector": "button"},
                    {"action": "count", "selector": ".article", "value": 0},
                ],
            }))
            kit = Path(os.environ["RIGEL_TEST_PLAYWRIGHT"])
            self.assertEqual(visual(root, change_id, "render", None, kit, None), 0)
            self.assertEqual(len(list((ui / "rendered").glob("*.png"))), 12)
            self.assertEqual(visual(root, change_id, "links", None, None, None), 0)
            self.assertEqual(visual(root, change_id, "selected", options[0], None, None), 0)
            self.assertEqual(approval(root, change_id, None, False), 0)
            css.write_text("body { min-width: 1000px; }")
            with self.assertRaisesRegex(ValueError, "evidence is stale"):
                check_preview(change)
            with self.assertRaisesRegex(ValueError, "rendering failed"):
                visual(root, change_id, "render", None, kit, None)
