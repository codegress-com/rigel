"""Print the current phase and its small set of working inputs."""

from pathlib import Path
import shlex

from .artifacts import CHANGE_FILES, completed_text, draft_path, product_workspace, state_path
from .blocked import PhaseBlocked
from .coverage import named_coverage, requires_coverage
from .design_quality import BRIEF, PREVIEW_REVIEW, enabled as design_quality_enabled
from .verification import revision
from .workflow import next_action, review_context


def draft_action(draft: Path) -> str:
    try:
        completed_text(draft / "spec.md")
    except ValueError:
        return "/rgx-spec"
    return "/rgx-init"


def print_context(root: Path, phase: str, identifier: str | None, *, details: dict | None = None) -> int:
    root = root.resolve()
    details = {} if details is None else details
    files = []
    details["files"] = files

    def show_path(path: Path, label: str = "") -> None:
        files.append(str(path))
        print(f"{label}{path}")
    if not state_path(root, "project.json").is_file() and not product_workspace(root):
        drafts = state_path(root, "drafts")
        if identifier is None or (phase == "ui" and not draft_path(root, identifier, "brief.md").is_file()):
            available = sorted(path.parent.name for path in drafts.glob("*/brief.md"))
            if len(available) != 1:
                if not available:
                    raise PhaseBlocked("/rgx-init", "Prepare a workspace before opening this phase.", "initialize")
                raise PhaseBlocked("/rgx-new", "Choose a draft ID or start a draft.", "select")
            identifier = available[0]
        brief = draft_path(root, identifier, "brief.md")
        if not brief.is_file():
            raise ValueError(f"No draft found: {identifier}. Use /rgx-new.")
        details.update(id=identifier, next=draft_action(brief.parent))
        print(f"Draft: {identifier}\nNext: {details['next']}")
        for name in ("brief.md", "spec.md", "brand.md"):
            show_path(brief.parent / name)
        return int(phase not in {"spec", "init"})
    if identifier is None:
        raise ValueError("Supply the project change ID.")
    scope = state_path(root, "changes", identifier)
    if not (scope / "spec.md").is_file():
        raise ValueError(f"Unknown change: {identifier}. Run rigel status.")
    details.update(id=identifier, next=next_action(root, identifier), coverage=requires_coverage(scope),
                   named_tests=named_coverage(scope))
    print(f"Change: {identifier}\nNext: {details['next']}")
    brief = root / ".rigel/brief.md"
    if brief.is_file():
        for line in brief.read_text(encoding="utf-8").splitlines():
            if line.startswith("Conversation language:"):
                print(line)
                break
    for name in dict.fromkeys(("spec.md", *CHANGE_FILES.get(phase, ()))):
        show_path(scope / name)
    if product_workspace(root):
        for sections in (("product", "detail.md"), ("product", "brand.md"),
                         ("product", "roadmap.json"), ("product", "direction", "ui.md"),
                         ("product", "decisions.json")):
            path = state_path(root, *sections)
            if path.is_file():
                show_path(path)
        item = scope / "roadmap-item.json"
        if item.is_file():
            show_path(item)
        for path in sorted(state_path(root, "specs", "changes").glob("*.md")):
            show_path(path)
    if design_quality_enabled(scope) and phase in {"ui", "review"}:
        show_path(scope / BRIEF)
        show_path(scope / PREVIEW_REVIEW)
    if details["coverage"]:
        if phase in {"plan", "implement", "verify", "review"}:
            show_path(scope / "plan-coverage.json")
        if phase in {"verify", "review"}:
            show_path(scope / "scenario-results")
        if phase == "review":
            show_path(scope / "review-result.json")
    if phase == "review":
        for key, value in review_context(root, identifier).items():
            print(f"{key}: {value}")
        show_path(scope / "verification.md")
        for name in ("verification.json", "verify.log", "cve.json", "licenses.json", "tests.json"):
            path = root / ".rigel/reports" / identifier / name
            if path.is_file():
                show_path(path)
        for path in sorted((scope / "implemented-ui").glob("*.png")):
            show_path(path, "Screenshot: ")
    if phase == "verify":
        revision(root)
    return 0


def source_recovery(root: Path, paths: list[str]) -> int:
    root = root.resolve()
    if not paths:
        raise ValueError("Supply the exact intended source paths from git status before asking for staging commands.")
    for name in paths:
        path = Path(name)
        if path.is_absolute() or path == Path(".") or not (root / path).resolve().is_relative_to(root):
            raise ValueError(f"Supply a specific project-relative path: {name}")
    prefix = ("git", "-C", str(root), "--literal-pathspecs")
    print(shlex.join((*prefix, "add", "--", *paths)))
    print(shlex.join((*prefix, "diff", "--cached", "--stat", "--", *paths)))
    print(shlex.join((*prefix, "commit", "-m", "Record application revision", "--", *paths)))
    return 0
