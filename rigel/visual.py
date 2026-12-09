"""Track visual decisions and verify rendered preview evidence."""

import hashlib
import json
import os
import re
import shlex
from pathlib import Path
import struct
import subprocess
from urllib.parse import urlparse
import zipfile

from .artifacts import NAME, change_path, completed_text, product_workspace, state_path
from .catalog import ROOT
from .design_quality import PREVIEW_REVIEW, check_direction, check_scorecard, enabled as design_quality_enabled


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


def visual_impact(specification: str) -> str | None:
    values = re.findall(r"^Visual impact:[ \t]*(required|none)\b", specification, re.M | re.I)
    fields = re.findall(r"^Visual impact:", specification, re.M | re.I)
    if len(fields) != len(values) or len(values) > 1:
        raise ValueError("Record one Visual impact field with required or none.")
    return values[0].lower() if values else None


def ui_targets(specification: str) -> set[str]:
    fields = [line.partition(":")[2] for line in specification.splitlines() if line.startswith("UI targets:")]
    targets = [target.strip() for target in fields[0].split(",")] if fields else []
    if len(fields) > 1 or any(not NAME.fullmatch(target) for target in targets) or len(set(targets)) != len(targets):
        raise ValueError("List distinct UI targets as comma-separated slugs, for example desktop, narrow.")
    return set(targets)


def require_implemented_ui(scope: Path, specification: str) -> None:
    if visual_impact(specification) != "required":
        return
    root = scope / "implemented-ui"
    coverage = root / "coverage.json"
    if root.resolve() != root or not coverage.is_file() or coverage.is_symlink():
        raise ValueError("Record implemented UI evidence in implemented-ui/coverage.json before review.")
    data = json.loads(coverage.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not data or any(not NAME.fullmatch(key) or not isinstance(value, str)
                                                     for key, value in data.items()):
        raise ValueError("Map each UI target to its screenshot or browser trace in coverage.json.")
    missing = ui_targets(specification) - data.keys()
    if missing:
        raise ValueError(f"Missing implemented UI evidence for: {', '.join(sorted(missing))}.")
    if len(set(data.values())) != len(data):
        raise ValueError("Capture distinct evidence for each implemented UI target.")
    captures = {implemented_capture(root, name) for name in data.values()}
    if len(captures) != len(data):
        raise ValueError("The implemented UI evidence is identical across targets.")


def implemented_capture(root: Path, name: str) -> str:
    path = preview_file(root, name)
    with path.open("rb") as file:
        header = file.read(24)
        screenshot = (path.suffix == ".png" and len(header) == 24
                      and header[:16] == b"\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR"
                      and all(struct.unpack(">II", header[16:24])))
        trace = False
        if path.suffix == ".zip" and zipfile.is_zipfile(path):
            with zipfile.ZipFile(path) as archive:
                trace = any(entry.endswith("trace.trace") for entry in archive.namelist())
        if not (screenshot or trace):
            raise ValueError(f"Capture a PNG or Playwright trace for implemented UI evidence: {name}.")
        file.seek(0)
        return hashlib.file_digest(file, "sha256").hexdigest()


def visual_states(specification: str) -> set[str]:
    fields = [line.partition(":")[2] for line in specification.splitlines() if line.startswith("UI states:")]
    states = [state.strip() for state in fields[0].split(",")] if fields else ["initial", "outcome"]
    if (len(fields) > 1 or any(not NAME.fullmatch(state) for state in states)
            or len(set(states)) != len(states) or not {"initial", "outcome"} <= set(states)):
        raise ValueError("List distinct UI states including initial and outcome.")
    return set(states)


def compare_visual_evidence(change: Path, specification: str, comparisons: object) -> None:
    if visual_impact(specification) != "required":
        return
    root = change / "implemented-ui"
    states = visual_states(specification)
    targets = ui_targets(specification) or set(json.loads((root / "coverage.json").read_text(encoding="utf-8")))
    if not isinstance(comparisons, dict) or set(comparisons) != targets:
        raise ValueError("Review the approved and implemented UI for every target in review-result.json visual.")
    state = visual_state(change)
    selected = state.get("mode") == "selected"
    if selected:
        plan = check_preview(change)
        index = plan["options"].index(state["value"]) + 1
    captures = set()
    for target, entries in comparisons.items():
        if not isinstance(entries, dict) or set(entries) != states:
            raise ValueError(f"Compare every approved UI state on {target}: {', '.join(sorted(states))}.")
        for label, item in entries.items():
            if (not isinstance(item, dict) or set(item) != {"reference", "implemented", "observation", "matches"}
                    or not isinstance(item["observation"], str) or not item["observation"].strip()
                    or not isinstance(item["implemented"], str)):
                raise ValueError(f"Record the visual evidence and specific observation for {target}/{label}.")
            if item["matches"] is not True:
                raise ValueError(f"Resolve the visual mismatch at {target}/{label} before acceptance.")
            if selected:
                sizes = {"desktop": ("desktop",), "narrow": ("mobile",), "mobile": ("mobile",)}
                suffix = "" if label == "initial" else "-" + label
                expected = {f"rendered/option-{index}-{size}{suffix}.png"
                            for size in sizes.get(target, ("desktop", "mobile"))}
                if not isinstance(item["reference"], str) or item["reference"] not in expected:
                    raise ValueError(f"Use the selected preview capture for {target}/{label}.")
                preview_file(change / "ui", item["reference"])
            elif item["reference"] is not None:
                raise ValueError("Use a null reference when the preview was deferred.")
            name = item["implemented"]
            digest = implemented_capture(root, name)
            if name.endswith(".png") and digest in captures:
                raise ValueError("Capture distinct implemented screenshots for distinct visual states.")
            if name.endswith(".png"):
                captures.add(digest)



def preview_plan(change: Path) -> dict:
    ui = change / "ui"
    plan = json.loads(preview_file(ui, "preview-plan.json").read_text(encoding="utf-8"))
    if not isinstance(plan, dict):
        raise ValueError("preview-plan.json must be an object. Run rigel preview-guide.")
    for key, expected in {"options": list, "stylesheet": str, "references": list,
                          "baseline": list, "journey": list, "primary": dict}.items():
        if not isinstance(plan.get(key), expected) or (key != "references" and not plan[key]):
            raise ValueError(f"preview-plan.json field '{key}' requires a nonempty {expected.__name__}.")
    options = plan["options"]
    count = 3 if visual_state(change).get("kind") == "first" else 1
    if not all(isinstance(option, str) and option.endswith(".html") for option in options):
        raise ValueError("preview-plan.json options must contain HTML path strings.")
    if len(options) != count or len(set(options)) != count:
        raise ValueError(f"This change requires {count} distinct visual option(s).")
    for option in options:
        preview_file(ui, option)
    preview_file(ui, plan["stylesheet"])
    references = plan["references"]
    if (count == 3 or references) and not 3 <= len(references) <= 5:
        raise ValueError("preview-plan.json requires three to five references.")
    urls, captures = set(), set()
    for index, item in enumerate(references, 1):
        keys = ("url", "observed", "adopt", "avoid", "capture")
        if not isinstance(item, dict) or not all(isinstance(item.get(key), str) and item[key].strip() for key in keys):
            raise ValueError(f"Reference {index} requires {', '.join(keys)}.")
        url = urlparse(item["url"])
        if url.scheme != "https" or not url.hostname or (
            url.hostname in {"localhost", "example.com", "example.org", "example.net"}
            or url.hostname.endswith((".invalid", ".example", ".test", ".localhost", ".local"))
        ):
            raise ValueError(f"Reference {index} requires a public HTTPS URL.")
        capture = preview_file(ui, item["capture"]).read_bytes()
        if not capture.startswith(b"\x89PNG\r\n\x1a\n") or len(capture) < 100:
            raise ValueError(f"Reference {index} capture must be a benchmark PNG.")
        urls.add(item["url"])
        captures.add(hashlib.sha256(capture).hexdigest())
    if min(len(urls), len(captures)) != len(references):
        raise ValueError("Benchmark URLs and captures must be distinct.")
    assertions = {"text", "count", "visible_count", "visible", "hidden"}
    actions = {"click", "fill", "select"}
    captures = set()
    for key in ("baseline", "journey"):
        for index, step in enumerate(plan[key], 1):
            if not isinstance(step, dict) or not isinstance(step.get("selector"), str) or not step["selector"].strip():
                raise ValueError(f"{key} step {index} needs a CSS selector.")
            action = step.get("action")
            allowed = assertions if key == "baseline" else assertions | actions | {"capture"}
            if not isinstance(action, str) or action not in allowed:
                raise ValueError(f"{key} step {index} has an unsupported action.")
            if action == "capture":
                label = step.get("value")
                if not isinstance(label, str) or not NAME.fullmatch(label) or label in captures | {"initial", "outcome"}:
                    raise ValueError("Capture steps require unique UI state slugs.")
                captures.add(label)
            if action in {"count", "visible_count"} and (type(step.get("value")) is not int or step["value"] < 0):
                raise ValueError(f"{key} step {index} needs a nonnegative integer value.")
            if action in {"text", "fill", "select"} and not isinstance(step.get("value"), str):
                raise ValueError(f"{key} step {index} needs a string value.")
    if not any(step["action"] in {"visible", "text"} or (step["action"] == "visible_count" and step["value"] > 0)
               for step in plan["baseline"]):
        raise ValueError("Baseline must establish visible task-essential content.")
    if not any(step["action"] in actions for step in plan["journey"]):
        raise ValueError("The journey needs a click, fill or selection.")
    primary = plan["primary"]
    if not all(isinstance(primary.get(key), str) and primary[key].strip() for key in ("selector", "before", "after")):
        raise ValueError("primary requires selector, before and after text.")
    if "record" in primary and (not isinstance(primary["record"], str) or not primary["record"].strip()):
        raise ValueError("primary.record must identify the stable task record.")
    if primary["before"] == primary["after"]:
        raise ValueError("The primary record must have different before and after text.")
    return plan


def check_preview(change: Path) -> dict:
    ui = change / "ui"
    plan = preview_plan(change)
    record = json.loads(preview_file(ui, "rendered/receipt.json").read_text(encoding="utf-8"))
    if record["inputs"] != preview_hashes(ui) or record["options"] != plan["options"]:
        raise ValueError("Preview evidence is stale. Render the current options again.")
    labels = [step["value"] for step in plan["journey"] if step["action"] == "capture"]
    expected = {
        f"rendered/option-{index}-{size}{suffix}.png": viewport
        for index in range(1, len(plan["options"]) + 1)
        for size, viewport in (("desktop", (1440, 1000)), ("mobile", (390, 844)))
        for suffix in ("", "-outcome", *("-" + label for label in labels))
    }
    if record["captures"].keys() != expected.keys():
        raise ValueError("Both desktop and mobile captures are required for every option.")
    for size in ("desktop", "mobile"):
        originals = {record["captures"][f"rendered/option-{index}-{size}.png"]
                     for index in range(1, len(plan["options"]) + 1)}
        if len(originals) != len(plan["options"]):
            raise ValueError(f"Visual options contain identical {size} renders.")
    for name, viewport in expected.items():
        png = preview_file(ui, name).read_bytes()
        if png[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR" or len(png) < 24 or struct.unpack(
            ">II", png[16:24]
        ) != viewport:
            raise ValueError(f"Unexpected preview dimensions: {name}")
        if hashlib.sha256(png).hexdigest() != record["captures"][name]:
            raise ValueError(f"Preview capture changed: {name}")
    return plan


def check_preview_quality(change: Path, option: str, plan: dict) -> None:
    if not design_quality_enabled(change):
        return
    check_direction(change)
    review = json.loads(completed_text(change / PREVIEW_REVIEW))
    receipt_path = preview_file(change / "ui", "rendered/receipt.json")
    receipt = hashlib.sha256(receipt_path.read_bytes()).hexdigest()
    if (not isinstance(review, dict) or review.get("receipt") != receipt
            or not isinstance(review.get("reviewer"), str) or not review["reviewer"].strip()
            or not isinstance(review.get("session"), str) or not review["session"].strip()
            or set(review) != {"receipt", "reviewer", "session", "options"}
            or not isinstance(review.get("options"), dict) or option not in review["options"]):
        raise ValueError("Record the independent design reviewer, current preview receipt and selected option scorecard.")
    notes = completed_text(change / "ui.md")
    if f"Visual reviewer: {review['reviewer']}" not in notes.splitlines():
        raise ValueError("Match the independent reviewer in ui.md and preview-design-review.json.")
    index = plan["options"].index(option) + 1
    rendered = json.loads(receipt_path.read_text(encoding="utf-8"))["captures"]
    evidence = {size: {name for name in rendered if name.startswith(f"rendered/option-{index}-{size}")}
                for size in ("desktop", "mobile")}
    check_scorecard(review["options"][option], evidence)


def require_visual_decision(change: Path) -> None:
    state = visual_state(change)
    impact = visual_impact(completed_text(change / "spec.md"))
    if not state and impact != "required":
        return
    mode = state.get("mode")
    if mode == "none" and impact == "required":
        raise ValueError("Visual impact is required. Select a verified preview or record explicit deferral.")
    if impact == "none" and mode in {"selected", "deferred"}:
        raise ValueError("The recorded preview contradicts Visual impact: none.")
    if mode == "none":
        return
    if mode == "deferred" and state.get("value", "").strip():
        return
    if mode == "selected":
        content = completed_text(change / "ui.md")
        if "Visual review: pass" not in content.splitlines():
            raise ValueError("Record an independent visual review in ui.md before approval.")
        plan = check_preview(change)
        receipt = hashlib.sha256(preview_file(change / "ui", "rendered/receipt.json").read_bytes()).hexdigest()
        if f"Visual receipt: {receipt}" not in content.splitlines():
            raise ValueError("The visual review must identify the current receipt. Run rigel visual <id> links.")
        if not any(line.startswith("Visual reviewer: ") and line.partition(":")[2].strip() for line in content.splitlines()):
            raise ValueError("Record the independent Visual reviewer in ui.md.")
        if state["value"] in plan["options"]:
            check_preview_quality(change, state["value"], plan)
            states = visual_states(completed_text(change / "spec.md"))
            captured = {step["value"] for step in plan["journey"] if step["action"] == "capture"}
            if missing := states - captured - {"initial", "outcome"}:
                raise ValueError("Capture the approved intermediate UI states: " + ", ".join(sorted(missing)))
            return
    raise ValueError("A visual decision is pending. Run /rgx-ui before final approval.")


def visual(root: Path, identifier: str, action: str, value: str | None, kit: Path | None, kind: str | None) -> int:
    change = change_path(root, identifier)
    if not state_path(root, "project.json").is_file() and not product_workspace(root):
        raise ValueError("Initialize the draft with /rgx-init before opening /rgx-ui.")
    if not (change / "spec.md").is_file():
        raise ValueError("Open the change first.")
    ui = change / "ui"
    file = change / "visual-state.json"
    current = visual_state(change)
    if action == "quality":
        plan = check_preview(change)
        options = [value] if value else plan["options"]
        for option in options:
            if option not in plan["options"]:
                raise ValueError("Check an option listed in the verified preview plan.")
            check_preview_quality(change, option, plan)
        print(f"Visual quality pass: {', '.join(options)}")
        return 0
    if action == "links":
        for option in check_preview(change)["options"]:
            print(preview_file(ui, option))
        receipt_hash = hashlib.sha256(preview_file(ui, "rendered/receipt.json").read_bytes()).hexdigest()
        print(f"Visual receipt: {receipt_hash}")
        return 0
    if action in {"render", "command"}:
        if action == "render" and design_quality_enabled(change):
            check_direction(change)
        default = Path.home() / ".local/share/rigel-preview/node_modules/playwright"
        kit = kit or Path(os.environ.get("RIGEL_PLAYWRIGHT", str(default)))
        args = ("visual", identifier, "render", "--root", str(root.resolve()), "--playwright", str(kit.resolve()))
        if os.name == "nt":
            command = "rigel.cmd " + " ".join("'" + arg.replace("'", "''") + "'" for arg in args)
        else:
            runner = "rigel" if os.environ.get("RIGEL_NPM_LAUNCHER") else str(ROOT / "bin/rigel")
            command = shlex.join((runner, *args))
        if action == "command":
            print(command)
            return 0
        if not (kit / "package.json").is_file():
            raise ValueError("Install the isolated Playwright toolkit or pass its module path. Run rigel preview-guide.")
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
            if isinstance(error, subprocess.CalledProcessError) and error.returncode == 3:
                raise ValueError(f"Chromium could not launch. See the browser error. In a trusted local terminal run:\n{command}") from error
            raise ValueError("Preview rendering failed. See the browser output and rerun after fixing it.") from error
        if inputs != preview_hashes(ui):
            raise ValueError("Preview inputs changed during rendering.")
        captures = {file.relative_to(ui).as_posix(): hashlib.sha256(file.read_bytes()).hexdigest()
                    for file in rendered.glob("option-*.png") if file.is_file() and not file.is_symlink()}
        receipt.write_text(json.dumps({"inputs": inputs, "options": plan["options"], "captures": captures}) + "\n",
                           encoding="utf-8")
        check_preview(change)
        print(f"Verified captures: {rendered}")
        print(f"Visual receipt: {hashlib.sha256(receipt.read_bytes()).hexdigest()}")
        return 0
    impact = visual_impact(completed_text(change / "spec.md"))
    if (action == "none" and impact == "required") or (action in {"selected", "deferred"} and impact == "none"):
        raise ValueError(f"Visual decision '{action}' contradicts the specification's Visual impact.")
    if action == "selected":
        plan = check_preview(change)
        if value not in plan["options"]:
            raise ValueError("Select an option listed in the verified preview plan.")
        check_preview_quality(change, value, plan)
    if action == "deferred" and not (value or "").strip():
        raise ValueError("Record the reason the user explicitly approved deferring a preview.")
    state = {"mode": action, "kind": kind or current.get("kind", "scoped")}
    if value:
        state["value"] = value
    file.write_text(json.dumps(state) + "\n", encoding="utf-8")
    print(f"Visual decision: {action}")
    return 0
