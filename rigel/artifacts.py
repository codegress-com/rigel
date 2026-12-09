"""Create workflow documents from the checked-in templates."""

import hashlib
from pathlib import Path
import re

from .catalog import ROOT

NAME = re.compile(r"[a-z][a-z0-9-]{0,62}")
DIRECTION_ID = "project-direction"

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
    state = root.resolve() / ".rigel"
    path = state.joinpath(*parts)
    if not path.is_relative_to(state) or path.resolve() != path or path.is_symlink():
        raise ValueError(f"Workflow paths must be local and use regular files: {path}")
    return path


def product_workspace(root: Path) -> bool:
    return state_path(root, "product", "workspace.json").is_file()


def change_path(root: Path, identifier: str) -> Path:
    if identifier == DIRECTION_ID and product_workspace(root):
        return state_path(root, "product", "direction")
    return state_path(root, "changes", identifier)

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
        path = change_path(root, identifier)
        if kind == "ui" and not (state_path(root, "project.json").is_file() or product_workspace(root)):
            raise ValueError("Initialize the draft with /rgx-init before opening /rgx-ui.")
        if not (path / "spec.md").is_file():
            raise ValueError(f"Open the change first: rigel change {identifier}")
        documents = [("change", path / name) for name in CHANGE_FILES[kind]]

    for group, document in documents:
        result = "Created" if copy_template(group, document) else "Existing"
        print(f"{result}: {document.relative_to(root.resolve())}")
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
        from .design_quality import BRIEF, enabled

        if enabled(path):
            copy_template("change", path / BRIEF)
        ui = path / "ui"
        if ui.resolve() != ui:
            raise ValueError("The preview directory must stay inside the workflow scope.")
        ui.mkdir(exist_ok=True)
        for name in ("preview-plan.json", "preview-guide.md"):
            copy_template("ui", ui / name)
    return 0


def completed_text(path: Path) -> str:
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Missing regular workflow document: {path.name}")
    content = path.read_text(encoding="utf-8")
    if not content.strip() or "<!-- rigel:required" in content:
        raise ValueError(f"Complete the required fields in {path.name}.")
    return content
