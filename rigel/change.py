"""Manage change directories and approved specification inputs."""

import hashlib
import json
import re
from pathlib import Path

from .artifacts import NAME, completed_text, copy_template, product_workspace, state_path
from .coverage import (
    NAMED_MARKER, TRACE_MARKER, check_superseded, coverage_marker, data_impact, requires_coverage, requires_trace, scenarios,
)
from .design_quality import BRIEF, MARKER as DESIGN_MARKER, PREVIEW_REVIEW, enabled as design_quality_enabled
from .decisions import applicable_decisions, require_decisions
from .visual import require_visual_decision, ui_targets, visual_impact, visual_state, visual_states


def one_change(root: Path, identifier: str) -> Path:
    if not NAME.fullmatch(identifier):
        raise ValueError("Use a lowercase change slug, for example add-export.")
    return state_path(root, "changes", identifier)


def add_change(root: Path, identifier: str, *, strict: bool = True) -> int:
    path = one_change(root, identifier)
    if not state_path(root, "project.json").is_file() and not product_workspace(root):
        raise ValueError("Initialize or adopt the project before opening a change.")
    path.mkdir(exist_ok=False, parents=True)
    if strict:
        (path / NAMED_MARKER).touch()
        (path / DESIGN_MARKER).touch()
        (path / TRACE_MARKER).touch()
    if strict and not product_workspace(root):
        from .verification import git, write_report

        try:
            commit = git(root.resolve(), "rev-parse", "--verify", "HEAD")
        except ValueError:
            pass
        else:
            write_report(path / "start-revision.json", {"revision": commit})
    copy_template("change", path / "spec.md")
    (path / "visual-state.json").write_text('{"mode":"pending","kind":"scoped"}\n', encoding="utf-8")
    print(path)
    return 0


def fingerprint(path: Path) -> str:
    sources = [path / "spec.md"]
    if marker := coverage_marker(path):
        sources.append(path / marker)
    if requires_trace(path):
        sources.append(path / TRACE_MARKER)
    if design_quality_enabled(path):
        sources.append(path / DESIGN_MARKER)
        sources.extend(path / name for name in (BRIEF, PREVIEW_REVIEW) if (path / name).is_file())
    if (path / "visual-state.json").is_file():
        sources.append(path / "visual-state.json")
    visual = path / "ui.md"
    if visual.is_file():
        sources.append(visual)
    assets = path / "ui"
    if assets.is_dir():
        sources.extend(sorted(file for file in assets.rglob("*") if file.is_file()))
    checksum = hashlib.sha256()
    for file in sources:
        if not file.resolve().is_relative_to(path) or file.is_symlink():
            raise ValueError("Approval inputs must remain inside the change.")
        checksum.update(file.relative_to(path).as_posix().encode() + b"\0")
        checksum.update(hashlib.sha256(file.read_bytes()).digest())
    decisions = applicable_decisions(path)
    if decisions:
        checksum.update(b"applicable-decisions\0")
        checksum.update(json.dumps(decisions, sort_keys=True).encode())
    return checksum.hexdigest()


def approval(root: Path, identifier: str, approved_digest: str | None, check: bool, links: bool = False) -> int:
    path = one_change(root, identifier)
    if not state_path(root, "project.json").is_file() and not product_workspace(root):
        raise ValueError("Initialize or adopt the project before final approval.")
    if check:
        print(f"Approved inputs: {approved_fingerprint(path)}")
        return 0
    validate_proposal(path)
    if requires_coverage(path) and product_workspace(root):
        check_superseded(root, identifier, completed_text(path / "spec.md"))
    digest = fingerprint(path)
    stamp = state_path(root, "changes", identifier, "approved.sha256")
    presented = state_path(root, "changes", identifier, "presented.sha256")
    if approved_digest is None:
        presented.write_text(digest + "\n", encoding="utf-8")
        print(digest)
        if links:
            print(f"Specification: {path / 'spec.md'}")
            decision = visual_state(path)
            if decision.get("mode") == "selected":
                print(f"Selected preview: {path / 'ui' / decision['value']}")
    else:
        if not presented.is_file() or presented.read_text(encoding="utf-8").strip() != approved_digest or approved_digest != digest:
            raise ValueError("The reviewed inputs changed or were never presented. Show the current version to the user.")
        stamp.write_text(digest + "\n", encoding="utf-8")
        print(f"Recorded user-approved inputs: {digest}")
    return 0


def validate_proposal(path: Path) -> None:
    content = completed_text(path / "spec.md")
    if requires_coverage(path):
        scenarios(content)
    if requires_trace(path) and data_impact(content) is None:
        raise ValueError("Record Data impact: none, write or update before approval.")
    ui_targets(content)
    if visual_impact(content) == "required":
        visual_states(content)
    require_decisions(path)
    if visual_state(path).get("mode") == "selected":
        stale = re.search(r"\b(no visual reference has been selected|visual direction (is |remains )?pending)\b", content, re.I)
        commands = re.findall(r"/rgx-ui[ \t]+([a-z][a-z0-9-]+)", content)
        if stale or any(identifier != path.name for identifier in commands):
            raise ValueError("Remove the draft visual decision or old draft ID from spec.md before presentation.")
    if (path / "ui.md").exists():
        completed_text(path / "ui.md")
    require_visual_decision(path)


def approved_fingerprint(path: Path) -> str:
    validate_proposal(path)
    digest = fingerprint(path)
    stamp = path / "approved.sha256"
    if stamp.is_symlink() or not stamp.is_file() or stamp.read_text(encoding="utf-8").strip() != digest:
        raise ValueError("The current specification and visual references require user approval.")
    return digest
