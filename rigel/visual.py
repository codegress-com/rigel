"""Track visual decisions and verify rendered preview evidence."""

import hashlib
import json
from pathlib import Path
import struct
import subprocess

from .artifacts import completed_text, state_path
from .catalog import ROOT


def visual_state(change: Path) -> dict:
    file = change / "visual-state.json"
    if file.is_symlink():
        raise ValueError("Visual state must be a regular file.")
    return json.loads(file.read_text(encoding="utf-8")) if file.is_file() else {}


def preview_file(root: Path, relative: str) -> Path:
    path = root / relative
    if not path.resolve().is_relative_to(root) or path.resolve() != path or not path.is_file():
        raise ValueError(f"Preview files must exist inside ui/: {relative}")
    return path


def preview_hashes(ui: Path) -> dict:
    return {
        file.relative_to(ui).as_posix(): hashlib.sha256(preview_file(ui, file.relative_to(ui).as_posix()).read_bytes()).hexdigest()
        for file in sorted(ui.rglob("*")) if file.is_file() and "rendered" not in file.relative_to(ui).parts
    }


def preview_plan(change: Path) -> dict:
    ui = change / "ui"
    plan = json.loads(preview_file(ui, "preview-plan.json").read_text(encoding="utf-8"))
    options = plan["options"]
    count = 3 if visual_state(change).get("kind") == "first" else 1
    if len(options) != count or len(set(options)) != count:
        raise ValueError(f"This change requires {count} distinct visual option(s).")
    for option in options:
        if not option.endswith(".html"):
            raise ValueError("Preview options must be HTML files.")
        preview_file(ui, option)
    preview_file(ui, plan["stylesheet"])
    references = plan["references"]
    if not 3 <= len(references) <= 5 or any(
        not item["url"].startswith("https://") or not all(item[key].strip() for key in ("adopt", "avoid", "observed"))
        for item in references
    ) or len({item["url"] for item in references}) != len(references):
        raise ValueError("Record three to five distinct benchmarks with an adopt and avoid decision.")
    if not all(plan[key] for key in ("baseline", "journey")):
        raise ValueError("Supply shared baseline assertions and a clickable journey.")
    steps = plan["journey"]
    if not any(step["action"] in ("click", "fill", "select") for step in steps[:-1]) or steps[-1]["action"] not in (
        "text", "count", "visible", "hidden"
    ):
        raise ValueError("The journey needs an interaction and an observable outcome.")
    return plan


def check_preview(change: Path) -> dict:
    ui = change / "ui"
    plan = preview_plan(change)
    record = json.loads(preview_file(ui, "rendered/receipt.json").read_text(encoding="utf-8"))
    if record["inputs"] != preview_hashes(ui) or record["options"] != plan["options"]:
        raise ValueError("Preview evidence is stale. Render the current options again.")
    expected = {
        f"rendered/option-{index}-{size}{suffix}.png": viewport
        for index in range(1, len(plan["options"]) + 1)
        for size, viewport in (("desktop", (1440, 1000)), ("mobile", (390, 844)))
        for suffix in ("", "-outcome")
    }
    if record["captures"].keys() != expected.keys():
        raise ValueError("Both desktop and mobile captures are required for every option.")
    for name, viewport in expected.items():
        png = preview_file(ui, name).read_bytes()
        if png[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR" or len(png) < 24 or struct.unpack(
            ">II", png[16:24]
        ) != viewport:
            raise ValueError(f"Unexpected preview dimensions: {name}")
        if hashlib.sha256(png).hexdigest() != record["captures"][name]:
            raise ValueError(f"Preview capture changed: {name}")
    return plan


def require_visual_decision(change: Path) -> None:
    state = visual_state(change)
    if not state:
        return  # Existing proposals keep their original approval contract.
    mode = state.get("mode")
    if mode == "none":
        return
    if mode == "deferred" and state.get("value", "").strip():
        return
    if mode == "selected":
        content = completed_text(change / "ui.md")
        if "Visual review: pass" not in content.splitlines():
            raise ValueError("Record an independent visual review in ui.md before approval.")
        if state["value"] in check_preview(change)["options"]:
            return
    raise ValueError("A visual decision is pending. Run /rgx-ui before final approval.")


def visual(root: Path, identifier: str, action: str, value: str | None, kit: Path | None, kind: str | None) -> int:
    change = state_path(root, "changes", identifier)
    if not (change / "spec.md").is_file():
        raise ValueError("Open the change first.")
    ui = change / "ui"
    file = change / "visual-state.json"
    current = visual_state(change)
    if action == "links":
        for option in check_preview(change)["options"]:
            print(preview_file(ui, option))
        return 0
    if action == "render":
        if kit is None or not kit.is_dir():
            raise ValueError("Pass --playwright with the directory containing the Playwright module.")
        plan = preview_plan(change)
        inputs = preview_hashes(ui)
        rendered = ui / "rendered"
        if rendered.resolve() != rendered:
            raise ValueError("Preview output must remain inside ui/.")
        rendered.mkdir(exist_ok=True)
        receipt = rendered / "receipt.json"
        receipt.unlink(missing_ok=True)
        for previous in rendered.glob("option-*.png"):
            previous.unlink()
        try:
            subprocess.run(["node", str(ROOT / "scripts" / "render-preview.cjs"), str(ui), str(kit.resolve())],
                           check=True, timeout=180)
        except subprocess.SubprocessError as error:
            raise ValueError("Preview rendering failed. See the browser output and rerun after fixing it.") from error
        if inputs != preview_hashes(ui):
            raise ValueError("Preview inputs changed during rendering.")
        captures = {file.relative_to(ui).as_posix(): hashlib.sha256(file.read_bytes()).hexdigest()
                    for file in rendered.glob("option-*.png") if file.is_file() and not file.is_symlink()}
        receipt.write_text(json.dumps({"inputs": inputs, "options": plan["options"], "captures": captures}) + "\n",
                           encoding="utf-8")
        check_preview(change)
        print(f"Verified captures: {rendered}")
        return 0
    if action == "selected" and value not in check_preview(change)["options"]:
        raise ValueError("Select an option listed in the verified preview plan.")
    if action == "deferred" and not (value or "").strip():
        raise ValueError("Record the reason the user explicitly approved deferring a preview.")
    state = {"mode": action, "kind": kind or current.get("kind", "scoped")}
    if value:
        state["value"] = value
    file.write_text(json.dumps(state) + "\n", encoding="utf-8")
    print(f"Visual decision: {action}")
    return 0
