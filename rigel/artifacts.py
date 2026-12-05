"""Create workflow documents from the checked-in templates."""

import hashlib
from pathlib import Path
import re

from .catalog import ROOT

NAME = re.compile(r"[a-z][a-z0-9-]{0,62}")

CHANGE_FILES = {
    "spec": ("spec.md",),
    "ui": ("ui.md",),
    "plan": ("design.md", "tasks.md"),
    "implement": ("implementation.md",),
    "verify": ("verification.md",),
    "review": ("review.md",),
    "accept": ("acceptance.md", "baseline.md"),
    "handoff": ("handoff.md",),
}


def state_path(root: Path, *parts: str) -> Path:
    path = root.resolve().joinpath(".rigel", *parts)
    if path.resolve() != path or path.is_symlink():
        raise ValueError(f"Workflow paths must be local and use regular files: {path}")
    return path


def template_text(group: str, name: str) -> str:
    return (ROOT / "templates" / group / name).read_text(encoding="utf-8")


def copy_template(group: str, path: Path) -> bool:
    if path.is_symlink():
        raise ValueError(f"Workflow templates require a regular destination: {path}")
    if path.exists():
        if not path.is_file():
            raise ValueError(f"Expected a workflow document: {path}")
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as file:
        file.write(template_text(group, path.name))
    return True


def draft_path(root: Path, identifier: str, name: str) -> Path:
    if not NAME.fullmatch(identifier):
        raise ValueError("Use a lowercase project slug, for example sample-app.")
    return state_path(root, "drafts", identifier, name)


def prepare(root: Path, kind: str, identifier: str | None) -> int:
    if kind == "draft":
        if not identifier:
            raise ValueError("Supply the project slug for the draft.")
        documents = [
            (group, draft_path(root, identifier, name))
            for group, name in (("draft", "brief.md"), ("change", "spec.md"), ("project", "brand.md"))
        ]
    elif kind in {"brand", "onboarding"}:
        if identifier or not state_path(root, "project.json").is_file():
            raise ValueError("Prepare project documents from a configured project without a change ID.")
        names = ("brand.md",) if kind == "brand" else ("onboarding.md", "onboarding-baseline.md")
        documents = [("project", state_path(root, name)) for name in names]
    else:
        if not identifier or not NAME.fullmatch(identifier):
            raise ValueError("Supply a valid change ID.")
        path = state_path(root, "changes", identifier)
        if kind == "ui" and not state_path(root, "project.json").is_file():
            raise ValueError("Initialize the draft with /rgx-init before opening /rgx-ui.")
        if not (path / "spec.md").is_file():
            raise ValueError(f"Open the change first: rigel change {identifier}")
        documents = [("change", state_path(root, "changes", identifier, name))
                     for name in CHANGE_FILES[kind]]

    for group, path in documents:
        result = "Created" if copy_template(group, path) else "Existing"
        print(f"{result}: {path.relative_to(root.resolve())}")
    if kind == "review":
        note = state_path(root, "changes", identifier, "review.md")
        content = note.read_bytes()
        if b"<!-- rigel:required" not in content and content.strip():
            digest = hashlib.sha256(content).hexdigest()
            archived = state_path(root, "changes", identifier, "review-history", f"{digest}.md")
            archived.parent.mkdir(exist_ok=True)
            try:
                with archived.open("xb") as file:
                    file.write(content)
            except FileExistsError:
                pass
    if kind == "ui":
        state_path(root, "changes", identifier, "ui").mkdir(exist_ok=True)
        for name in ("preview-plan.json", "preview-guide.md"):
            copy_template("ui", state_path(root, "changes", identifier, "ui", name))
    return 0


def completed_text(path: Path) -> str:
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Missing regular workflow document: {path.name}")
    content = path.read_text(encoding="utf-8")
    if not content.strip() or "<!-- rigel:required" in content:
        raise ValueError(f"Complete the required fields in {path.name}.")
    return content
