"""Exercise the browser contract when a local Playwright module is supplied."""

import hashlib
import json
import struct
import zlib
import os
from pathlib import Path
import tempfile
import unittest

from rigel.artifacts import prepare
from rigel.change import add_change, approval, one_change
from rigel.design_quality import DIMENSIONS, MARKER
from rigel.visual import check_preview, compare_visual_evidence, visual


@unittest.skipUnless(os.environ.get("RIGEL_TEST_PLAYWRIGHT"), "set RIGEL_TEST_PLAYWRIGHT to run Chromium")
class VisualPreviewTests(unittest.TestCase):
    def test_first_design_checks_two_viewports_and_rejects_stale_evidence(self):
        with tempfile.TemporaryDirectory(prefix="rigel browser ") as sandbox:
            root = Path(sandbox).resolve()
            (root / ".rigel").mkdir()
            (root / ".rigel/project.json").write_text("{}")
            manifest = root / "package.json"
            lockfile = root / "pnpm-lock.yaml"
            manifest.write_text('{"name":"fixture"}')
            lockfile.write_text("lockfileVersion: 9.0")
            change_id = "reading-list"
            add_change(root, change_id, strict=False)
            prepare(root, "ui", change_id)
            change = one_change(root, change_id)
            (change / "spec.md").write_text("# Reading list with a local preview\n")
            (change / "ui.md").write_text("# Screen comparison\n\nVisual review: pass\n")
            self.assertEqual(visual(root, change_id, "pending", None, None, "first"), 0)
            ui = change / "ui"
            css = ui / "shared.css"
            base_css = "body { font: 1rem system-ui; margin: 24px; } [data-layout^=split] { margin-left: 80px; } [data-layout^=grouped] { text-align: center; }"
            css.write_text(base_css)
            def chunk(name, data):
                return struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name + data))
            for index in range(3):
                header = struct.pack(">IIBBBBB", 24, 24, 8, 2, 0, 0, 0)
                data = b"".join(b"\0" + b"".join(bytes((index * 70, row * 9, column * 9)) for column in range(24)) for row in range(24))
                png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(data)) + chunk(b"IEND", b"")
                note = ui / f"reference-{index}.png"
                note.write_bytes(png)
            options = ["list.html", "split.html", "grouped.html"]
            document = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Reading list</title><link rel="stylesheet" href="shared.css"></head>
<body><main><h1>Reading list</h1><p class="article">Winter garden</p>
<button type="button">Mark article read</button></main>
<script>document.querySelector("button").onclick = () => document.querySelector(".article").textContent = "Winter garden read";</script>
</body></html>"""
            for option in options:
                (ui / option).write_text(document.replace("<main>", '<main data-layout="' + option + '">'))
            (ui / "preview-plan.json").write_text(json.dumps({
                "options": options,
                "stylesheet": "shared.css",
                "references": [
                    {"url": f"https://public-reference-{index}.com/", "observed": "Narrow list",
                     "adopt": "Clear title", "avoid": "Hidden fields", "capture": f"reference-{index}.png"} for index in range(3)
                ],
                "baseline": [
                    {"action": "count", "selector": ".article", "value": 1},
                    {"action": "text", "selector": ".article", "value": "Winter garden"},
                ],
                "primary": {"selector": ".article", "before": "Winter garden", "after": "Winter garden read"},
                "journey": [
                    {"action": "click", "selector": "button"},
                    {"action": "text", "selector": ".article", "value": "Winter garden read"},
                ],
            }))
            kit = Path(os.environ["RIGEL_TEST_PLAYWRIGHT"])
            self.assertEqual(visual(root, change_id, "render", None, kit, None), 0)
            self.assertEqual(len(list((ui / "rendered").glob("*.png"))), 12)
            self.assertEqual(manifest.read_text(), '{"name":"fixture"}')
            self.assertEqual(lockfile.read_text(), "lockfileVersion: 9.0")
            self.assertEqual(visual(root, change_id, "links", None, None, None), 0)
            self.assertEqual(visual(root, change_id, "selected", options[0], None, None), 0)
            with self.assertRaisesRegex(ValueError, "current receipt"):
                approval(root, change_id, None, False)
            digest = hashlib.sha256((ui / "rendered/receipt.json").read_bytes()).hexdigest()
            with (change / "ui.md").open("a") as notes:
                notes.write(f"Visual receipt: {digest}\nVisual reviewer: Independent reviewer\n")
            self.assertEqual(approval(root, change_id, None, False), 0)
            css.write_text(base_css + " .article { display: none; }")
            with self.assertRaisesRegex(ValueError, "rendering failed"):
                visual(root, change_id, "render", None, kit, None)
            (ui / options[0]).write_text(document.replace('<p class="article">Winter garden</p>',
                '<output class="article">Winter garden</output>'))
            css.write_text(base_css)
            with self.assertRaisesRegex(ValueError, "rendering failed"):
                visual(root, change_id, "render", None, kit, None)
            (ui / options[0]).write_text(document.replace("<main>", '<main data-layout="list.html">'))
            css.write_text("body { margin: 24px; }")
            with self.assertRaisesRegex(ValueError, "identical"):
                visual(root, change_id, "render", None, kit, None)
            css.write_text(base_css + "body { min-width: 1000px; }")
            with self.assertRaisesRegex(ValueError, "evidence is stale"):
                check_preview(change)
            with self.assertRaisesRegex(ValueError, "rendering failed"):
                visual(root, change_id, "render", None, kit, None)
            plan_path = ui / "preview-plan.json"
            scoped = json.loads(plan_path.read_text())
            scoped.update(options=options[:1], references=[])
            plan_path.write_text(json.dumps(scoped))
            css.write_text(base_css)
            self.assertEqual(visual(root, change_id, "pending", None, None, "scoped"), 0)
            self.assertEqual(visual(root, change_id, "render", None, kit, None), 0)
            self.assertEqual(len(list((ui / "rendered").glob("*.png"))), 4)

            live = document.replace('<main>', '<main data-rigel-record>').replace(
                '<p class="article">', '<p class="article" aria-live="polite">')
            (ui / options[0]).write_text(live)
            scoped["primary"]["record"] = "[data-rigel-record]"
            scoped["journey"].insert(0, {"action": "capture", "selector": "button", "value": "confirmation"})
            plan_path.write_text(json.dumps(scoped))
            self.assertEqual(visual(root, change_id, "render", None, kit, None), 0)
            self.assertEqual(len(list((ui / "rendered").glob("*.png"))), 6)
            self.assertEqual(visual(root, change_id, "selected", options[0], None, None), 0)
            scope = "Visual impact: required\nUI targets: narrow\nUI states: initial, confirmation, outcome\n"
            evidence = change / "implemented-ui"
            evidence.mkdir()
            comparisons = {"narrow": {}}
            for state in ("initial", "confirmation", "outcome"):
                suffix = "" if state == "initial" else "-" + state
                reference = f"rendered/option-1-mobile{suffix}.png"
                file = evidence / f"{state}.png"
                file.write_bytes((ui / reference).read_bytes() + state.encode())
                comparisons["narrow"][state] = {
                    "reference": reference, "implemented": file.name,
                    "observation": "The task state and action are visible.", "matches": True,
                }
            compare_visual_evidence(change, scope, comparisons)
            comparisons["narrow"]["confirmation"]["matches"] = False
            with self.assertRaisesRegex(ValueError, "visual mismatch at narrow/confirmation"):
                compare_visual_evidence(change, scope, comparisons)

            (change / MARKER).touch()
            direction = "# Visual direction\n\n" + "\n\n".join(
                f"## {title}\n{body}"
                for title, body in (
                    ("Task and layout", "Keep the first article and its action together."),
                    ("Components and states", "Use a labeled button and visible article status."),
                    ("Responsive behavior", "Keep context and action visible on both widths."),
                    ("Brand and tokens", "Use neutral surfaces and system type."),
                )
            )
            (change / "design-direction.md").write_text(direction)
            with self.assertRaisesRegex(ValueError, "preview-design-review.json"):
                visual(root, change_id, "quality", None, None, None)
            receipt = hashlib.sha256((ui / "rendered/receipt.json").read_bytes()).hexdigest()
            scorecard = {
                "scores": {name: {"score": 4.8, "observation": "The action stays beside the record.",
                                   "evidence": ["rendered/option-1-desktop.png", "rendered/option-1-mobile.png"]}
                           for name in DIMENSIONS},
                "findings": [],
            }
            report = {"receipt": receipt, "reviewer": "Independent reviewer", "session": "separate-review",
                      "options": {options[0]: scorecard}}
            file = change / "preview-design-review.json"
            scorecard["scores"]["hierarchy"]["score"] = 4.4
            file.write_text(json.dumps(report))
            with self.assertRaisesRegex(ValueError, "Visual quality needs rework"):
                visual(root, change_id, "selected", options[0], None, None)
            scorecard["scores"]["hierarchy"]["score"] = 4.8
            finding = {"id": "DQ-1", "priority": "P2", "evidence": "rendered/option-1-mobile.png",
                       "summary": "Primary action competes with the following content.",
                       "status": "open", "resolution": "Give the action a clear variant."}
            scorecard["findings"].append(finding)
            file.write_text(json.dumps(report))
            with self.assertRaisesRegex(ValueError, "Resolve visual finding DQ-1"):
                visual(root, change_id, "quality", None, None, None)
            finding["status"] = "resolved"
            file.write_text(json.dumps(report))
            self.assertEqual(visual(root, change_id, "quality", None, None, None), 0)
            self.assertEqual(visual(root, change_id, "selected", options[0], None, None), 0)
            report["receipt"] = "older-preview"
            file.write_text(json.dumps(report))
            with self.assertRaisesRegex(ValueError, "current preview receipt"):
                visual(root, change_id, "quality", None, None, None)
