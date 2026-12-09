"""Manage the product roadmap, iteration selection, and final delivery."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile

from .archive import retained_evidence
from .artifacts import DIRECTION_ID, NAME, completed_text, copy_template, product_workspace as managed, state_path
from .blocked import ArchivedEvidenceError, PhaseBlocked
from .catalog import catalog
from .preflight import checked_preflight, copy_approved_inventory, preflight_dir, scaffold_name
from .change import add_change, fingerprint, one_change
from .coverage import MARKER, NAMED_MARKER, planned_test, product_journeys, scenario_results, scenarios, superseded_scenarios
from .design_quality import MARKER as DESIGN_MARKER
from .decisions import read_decisions
from .verification import digest_file, git, revision, run_verification, verification_snapshot, write_report
from .visual import require_visual_decision, visual_impact, visual_state
from .workflow import check_record, field, phase_inputs

REGRESSION_ID = "_product"
PRODUCT_FILES = ("detail.md", "brand.md", "roadmap.json")



def workspace(root: Path) -> int:
    root = root.resolve()
    if not root.is_dir():
        raise ValueError("Open the folder where you want to build the app.")
    if not managed(root):
        if state_path(root).exists():
            raise ValueError("This folder already has Rigel state. Run rigel status to resume it.")
        if any(path.name not in {".git", ".agents", ".claude", ".DS_Store"} for path in root.iterdir()):
            raise ValueError("Choose an empty app folder, or use /rgx-onboard for an existing project.")
        marker = state_path(root, "product", "workspace.json")
        marker.parent.mkdir(parents=True, exist_ok=True)
        write_report(marker, {"schema": 1, "design_quality": True})
    copy_template("draft", state_path(root, "brief.md"))
    copy_template("product", state_path(root, "product", "decisions.json"))
    print(f"Workspace: {root}")
    return 0


def prepare_product(root: Path, phase: str, *, details: dict | None = None) -> int:
    def show_paths(*paths: Path) -> None:
        if details is not None:
            details.setdefault("files", []).extend(map(str, paths))
        print(*paths, sep="\n")

    if not managed(root):
        raise PhaseBlocked("/rgx-init", "Start this project with /rgx-init.", "initialize")
    if phase == "handoff":
        try:
            report, receipt = checked_regression(root)
        except (OSError, ValueError, KeyError) as error:
            if isinstance(error, (PhaseBlocked, ArchivedEvidenceError)):
                raise
            raise PhaseBlocked("/rgx-regression", str(error), "regression") from error
        print(f"Current product regression: {report['commit']}\nRegression receipt: {receipt}")
        target = state_path(root, "product", "handoff.md")
        copy_template("product", target)
        show_paths(target)
        return 0
    brief = state_path(root, "brief.md")
    decisions = state_path(root, "product", "decisions.json")
    copy_template("product", decisions)
    try:
        ledger = read_decisions(decisions)
    except ValueError as error:
        raise PhaseBlocked("/rgx-new" if phase == "new" else "/rgx-brief", str(error), "decisions") from error
    if details is not None and phase in {"new", "brief"}:
        text = brief.read_text(encoding="utf-8")
        details["discovery"] = {"brief": text if len(text) <= 5000 else None, "decisions": ledger}
    if phase == "new":
        show_paths(brief, decisions)
        return 0
    try:
        completed_text(brief)
    except ValueError as error:
        raise PhaseBlocked("/rgx-new", str(error), "first_brief") from error
    detail = state_path(root, "product", "detail.md")
    brand = state_path(root, "product", "brand.md")
    if phase == "brief":
        copy_template("product", detail)
        copy_template("project", brand)
        show_paths(brief, detail, brand, decisions)
        return 0
    try:
        completed_text(detail)
        completed_text(brand)
    except ValueError as error:
        raise PhaseBlocked("/rgx-brief", str(error), "detail") from error
    direction = state_path(root, "product", "direction")
    if phase == "ui":
        if field(completed_text(detail), "Product UI") != "required":
            raise PhaseBlocked("/rgx-brief", "The current brief has no project UI requirement.", "detail")
        scope = state_path(root, "product", "direction", "spec.md")
        config = state_path(root, "product", "workspace.json")
        if not scope.is_file() and json.loads(config.read_text(encoding="utf-8")).get("design_quality") is True:
            direction.mkdir(exist_ok=True)
            state_path(root, "product", "direction", DESIGN_MARKER).touch()
        copy_template("product", scope)
        show_paths(detail, brand, scope)
        current = visual_state(direction)
        if current:
            print(f"Project visual decision: {current['mode']} {current.get('value', '')}".rstrip())
        return 0
    try:
        require_direction(root)
    except (OSError, ValueError, KeyError) as error:
        command = "/rgx-brief" if "Product UI" in str(error) else "/rgx-ui"
        raise PhaseBlocked(command, str(error), "detail" if command == "/rgx-brief" else "direction") from error
    target = state_path(root, "product", "roadmap.json")
    copy_template("product", target)
    show_paths(detail, brand, direction, target)
    return 0


def require_direction(root: Path) -> Path:
    direction = state_path(root, "product", "direction")
    detail = completed_text(state_path(root, "product", "detail.md"))
    mode = field(detail, "Product UI")
    if mode not in {"required", "none"}:
        raise ValueError("Record Product UI: required or Product UI: none in detail.md.")
    if mode == "required":
        scope = state_path(root, "product", "direction", "spec.md")
        if not scope.is_file() or visual_impact(completed_text(scope)) != "required":
            raise ValueError("Choose a project visual direction with /rgx-ui before the roadmap.")
        require_visual_decision(direction)
    return direction


def roadmap_inputs(root: Path) -> tuple[dict, str]:
    direction = require_direction(root)
    read_decisions(state_path(root, "product", "decisions.json"))
    files = [state_path(root, "brief.md"), *(state_path(root, "product", name) for name in PRODUCT_FILES)]
    for path in files:
        completed_text(path)
    roadmap = json.loads(files[-1].read_text(encoding="utf-8"))
    if not isinstance(roadmap, dict) or set(roadmap) != {"profile", "iterations"}:
        raise ValueError("The roadmap must contain a profile and an ordered list of iterations.")
    profiles = catalog()
    if roadmap["profile"] not in profiles:
        raise ValueError("Choose a supported profile with rigel profiles.")
    iterations = roadmap["iterations"]
    if not isinstance(iterations, list) or not iterations:
        raise ValueError("Add at least one usable iteration to the roadmap.")
    seen = set()
    for item in iterations:
        if not isinstance(item, dict) or set(item) != {"id", "title", "outcome", "depends_on"}:
            raise ValueError("Each roadmap item requires id, title, outcome, and depends_on.")
        identifier = item["id"]
        if not isinstance(identifier, str) or not NAME.fullmatch(identifier) or identifier in seen or identifier == DIRECTION_ID:
            raise ValueError(f"Use a unique iteration slug: {identifier}.")
        if any(not isinstance(item[key], str) or not item[key].strip() for key in ("title", "outcome")):
            raise ValueError(f"Describe the title and observable outcome for {identifier}.")
        dependencies = item["depends_on"]
        if (not isinstance(dependencies, list) or any(not isinstance(dep, str) or dep not in seen for dep in dependencies)
                or len(set(dependencies)) != len(dependencies)):
            raise ValueError(f"List unique dependencies before {identifier} in roadmap order.")
        seen.add(identifier)
    config_path = state_path(root, "project.json")
    if config_path.is_file():
        config = json.loads(config_path.read_text(encoding="utf-8"))
        if config["profile"] != roadmap["profile"]:
            raise ValueError("The roadmap profile must match the configured stack.")
    for path in state_path(root, "changes").glob("*/roadmap-item.json"):
        saved = json.loads(state_path(root, "changes", path.parent.name, path.name).read_text(encoding="utf-8"))
        if saved not in iterations:
            raise ValueError(f"Keep the opened iteration {path.parent.name} in the roadmap with its original outcome and dependencies.")
    values = [digest_file(path) for path in files]
    starter = preflight_dir(root, roadmap["profile"]) / "result.json"
    if not config_path.is_file():
        checked, digest = checked_preflight(root, profiles[roadmap["profile"]])
        if checked["app_name"] != scaffold_name(root.resolve()):
            raise ValueError("The starter name changed. Recheck the starter in this folder before approval.")
        values.append(digest)
    elif starter.is_file():
        values.append(digest_file(starter))
    if field(completed_text(files[1]), "Product UI") == "required":
        values.append(fingerprint(direction))
    return roadmap, hashlib.sha256("\n".join(values).encode()).hexdigest()


def roadmap(root: Path, record: str | None = None, check: bool = False) -> dict:
    data, digest = roadmap_inputs(root)
    presented = state_path(root, "product", "roadmap-presented.json")
    approved = state_path(root, "product", "roadmap-approved.json")
    receipt = {"schema": 1, "sha256": digest}
    if check:
        if not approved.is_file() or json.loads(approved.read_text(encoding="utf-8")) != receipt:
            raise ValueError("Approve the current ordered roadmap with /rgx-roadmap.")
        return data
    if record is None:
        starter = preflight_dir(root, data["profile"]) / "result.json"
        if starter.is_file():
            policy = json.loads(starter.read_text(encoding="utf-8"))
            print(f"Starter license policy: {', '.join(policy['allowed_licenses'])}")
            if policy["additions"]:
                print(f"Project-only proposal: {', '.join(policy['additions'])} ({policy['rationale']})")
        write_report(presented, receipt)
    else:
        if record != digest or not presented.is_file() or json.loads(presented.read_text(encoding="utf-8")) != receipt:
            raise ValueError("The roadmap changed or was never presented. Show the current version again.")
        write_report(approved, receipt)
    print(f"Roadmap: {digest}")
    return data


def defaults_to_project_ui(root: Path) -> bool:
    for scope in state_path(root, "changes").glob("*/spec.md"):
        if not archive_receipt(root, scope.parent.name):
            return False
    return True



def product_next(root: Path) -> str:
    for name, command in (("brief.md", "/rgx-new"), ("product/detail.md", "/rgx-brief"),
                          ("product/brand.md", "/rgx-brief")):
        try:
            completed_text(state_path(root, *name.split("/")))
        except ValueError:
            return command
    try:
        require_direction(root)
    except ValueError as error:
        return "/rgx-brief" if "Product UI:" in str(error) else "/rgx-ui"
    try:
        roadmap(root, check=True)
    except (OSError, ValueError, KeyError, TypeError):
        return "/rgx-roadmap"
    return "/rgx-spec"


def archive_receipt(root: Path, identifier: str) -> dict | None:
    marker = state_path(root, "archive", identifier + ".json")
    if not marker.is_file():
        return None
    marker_name = marker.relative_to(root.resolve()).as_posix()
    try:
        archived = json.loads(marker.read_text(encoding="utf-8"))
        if not isinstance(archived, dict) or archived.get("id") != identifier or archived.get("schema") not in {1, 2}:
            raise ValueError("Invalid archive receipt.")
    except (OSError, ValueError, TypeError) as error:
        raise ArchivedEvidenceError(identifier, marker_name, "invalid") from error
    files = {"baseline": ("specs", "changes", identifier + ".md"),
             "acceptance": ("changes", identifier, "accept.json")}
    for key, parts in files.items():
        name = "/".join((".rigel", *parts))
        try:
            actual = digest_file(state_path(root, *parts))
        except FileNotFoundError as error:
            raise ArchivedEvidenceError(identifier, name, "missing") from error
        except (OSError, ValueError) as error:
            raise ArchivedEvidenceError(identifier, name, "invalid") from error
        if archived.get(key) != actual:
            raise ArchivedEvidenceError(identifier, name, "changed")
    return archived


def select_iteration(root: Path, identifier: str | None, *, open_new: bool = False) -> str:
    try:
        items = roadmap(root, check=True)["iterations"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        command = product_next(root)
        code = {"/rgx-new": "first_brief", "/rgx-brief": "detail", "/rgx-ui": "direction"}.get(command, "roadmap")
        if "starter" in str(error).lower() and code == "roadmap":
            code = "starter"
        raise PhaseBlocked(command, str(error), code) from error
    indexed = {item["id"]: item for item in items}
    archived = {key for key in indexed if archive_receipt(root, key)}
    active = [key for key in indexed if key not in archived and (one_change(root, key) / "spec.md").is_file()]
    if identifier is None:
        if len(active) > 1:
            raise PhaseBlocked("/rgx-spec", "Choose an active iteration by name: " + ", ".join(
                f"{key} ({indexed[key]['title']})" for key in active), "select")
        if active:
            return active[0]
        if not open_new:
            raise PhaseBlocked("/rgx-spec", "There is no active iteration.", "scope")
        identifier = next((key for key, item in indexed.items() if key not in archived
                           and set(item["depends_on"]) <= archived), None)
        if identifier is None:
            raise PhaseBlocked("/rgx-regression", "The agreed iterations are archived.", "regression")
    if identifier not in indexed:
        raise PhaseBlocked("/rgx-roadmap", f"Unknown roadmap iteration: {identifier}.", "roadmap")
    if identifier in archived:
        raise PhaseBlocked("/rgx-roadmap", f"Iteration {identifier} is archived.", "archived")
    missing = [key for key in indexed[identifier]["depends_on"] if key not in archived]
    if missing:
        raise PhaseBlocked(f"/rgx-spec {missing[0]}", f"Archive the prerequisite iterations first: {', '.join(missing)}.", "dependency")
    path = one_change(root, identifier)
    if not (path / "spec.md").is_file():
        if not open_new:
            raise PhaseBlocked(f"/rgx-spec {identifier}", "This iteration has not been opened.", "scope")
        try:
            add_change(root, identifier)
            if state_path(root, "project.json").is_file():
                try:
                    commit = git(root.resolve(), "rev-parse", "--verify", "HEAD")
                except ValueError:
                    commit = None
                if commit:
                    write_report(path / "start-revision.json", {"revision": commit})
        except FileExistsError:
            if not (path / "spec.md").is_file():
                raise
    saved = path / "roadmap-item.json"
    if not saved.is_file():
        write_report(saved, indexed[identifier])
    return identifier


def receipt_path(root: Path, name: str) -> Path:
    return state_path(root, "product", name)


def archive(root: Path, identifier: str, docs: list[str]) -> int:
    if archive_receipt(root, identifier):
        print(f"Archived: {identifier}")
        return 0
    select_iteration(root, identifier)
    root = root.resolve()
    commit = revision(root)
    accepted = check_record(root, identifier, "accept", phase_inputs(root, identifier, "accept"))
    if not docs:
        raise ValueError("Supply the updated project documentation with --doc docs/<file>.")
    for name in docs:
        path = root / name
        if Path(name).is_absolute() or path.resolve() != path or not path.is_relative_to(root / "docs"):
            raise ValueError(f"Use a regular project documentation file under docs/: {name}.")
        completed_text(path)
        git(root, "cat-file", "-e", f"{commit}:{path.relative_to(root).as_posix()}")
    marker = state_path(root, "archive", identifier + ".json")
    marker.parent.mkdir(exist_ok=True)
    data = {"schema": 2, "id": identifier, "revision": commit, "documentation": docs,
            "evidence": retained_evidence(root, identifier, commit),
            "acceptance": hashlib.sha256(accepted).hexdigest(),
            "baseline": digest_file(state_path(root, "specs", "changes", identifier + ".md"))}
    lock = marker.with_suffix(".lock")
    try:
        lock.mkdir()
    except FileExistsError as error:
        raise ValueError(f"{identifier} is being archived. Retry when the active command finishes.") from error
    try:
        if not archive_receipt(root, identifier):
            write_report(marker, data)
    finally:
        lock.rmdir()
    print(f"Archived: {identifier} at {commit}")
    return 0


def regression_inputs(root: Path) -> str:
    items = roadmap(root, check=True)["iterations"]
    digests = []
    for item in items:
        identifier = item["id"]
        archive = archive_receipt(root, identifier)
        if not archive:
            scope = one_change(root, identifier)
            command = f"/rgx-archive {identifier}" if (scope / "accept.json").is_file() else f"/rgx-spec {identifier}"
            raise PhaseBlocked(command, f"Archive {identifier} before final regression.", "archive")
        evidence = retained_evidence(root, identifier, archive["revision"])
        if archive["schema"] == 2 and archive.get("evidence") != evidence:
            saved = archive.get("evidence")
            if not isinstance(saved, dict):
                raise ArchivedEvidenceError(identifier, f".rigel/archive/{identifier}.json", "invalid")
            path = next(name for name in sorted(saved.keys() | evidence.keys()) if saved.get(name) != evidence.get(name))
            raise ArchivedEvidenceError(identifier, path, "changed")
        digests.append(digest_file(state_path(root, "archive", identifier + ".json")))
    journeys = product_journeys(root)
    detail = completed_text(receipt_path(root, "detail.md"))
    if "Cross-iteration regression: required" in detail.splitlines() and not journeys:
        raise PhaseBlocked("/rgx-regression", "Record at least one named journey in regression-plan.json.", "regression")
    if journeys:
        digests.append(digest_file(receipt_path(root, "regression-plan.json")))
    approved = digest_file(receipt_path(root, "roadmap-approved.json"))
    return hashlib.sha256("\n".join([approved, *digests]).encode()).hexdigest()


def current_regression(root: Path) -> tuple[dict, str]:
    evidence, raw = verification_snapshot(root, REGRESSION_ID, lambda: regression_inputs(root))
    return evidence, hashlib.sha256(raw).hexdigest()


def regression(root: Path, check: bool, record: bool = False) -> int:
    if check or record:
        evidence, digest = current_regression(root)
        print(f"Current product regression: {evidence['commit']}\nRegression receipt: {digest}")
        notes = receipt_path(root, "regression.md")
        if record:
            data = regression_evidence(root, digest)
            write_report(receipt_path(root, "regression-reviewed.json"), data)
        print(f"Product scenario notes: {notes}")
        for case in regression_scenarios(root):
            method = "" if planned_test(root, REGRESSION_ID, case) else " (earlier coverage requires --command)"
            print(f"Required scenario: {case}{method}")
        return 0
    status = run_verification(root, REGRESSION_ID, lambda: regression_inputs(root))
    if status == 0:
        copy_template("product", receipt_path(root, "regression.md"))
        regression(root, check=True)
    return status


def regression_scenarios(root: Path) -> list[str]:
    cases, superseded = set(), set()
    for item in roadmap(root, check=True)["iterations"]:
        scope = item["id"]
        archive = archive_receipt(root, scope)
        if not archive:
            raise ValueError(f"Archive {scope} before final regression.")
        path = one_change(root, scope)
        relative = path.relative_to(root.resolve())
        manifest = archive.get("evidence", {})
        if any((relative / marker).as_posix() in manifest for marker in (MARKER, NAMED_MARKER)):
            spec = completed_text(path / "spec.md")
            cases.update(f"{scope}/{case}" for case in scenarios(spec))
            superseded.update(superseded_scenarios(spec))
    return sorted((cases - superseded) | product_journeys(root).keys())


def regression_evidence(root: Path, receipt: str) -> dict:
    notes = receipt_path(root, "regression.md")
    content = completed_text(notes)
    field(content, "Regression receipt", receipt)
    field(content, "Target coverage")
    field(content, "Decision", "pass")
    record = {"schema": 1, "receipt": receipt, "notes": digest_file(notes)}
    cases = regression_scenarios(root)
    if cases:
        record["scenario_results"] = scenario_results(root, REGRESSION_ID, cases, receipt)
    return record


def checked_regression(root: Path) -> tuple[dict, str]:
    report, receipt = current_regression(root)
    stamp = receipt_path(root, "regression-reviewed.json")
    if not stamp.is_file() or json.loads(stamp.read_text(encoding="utf-8")) != regression_evidence(root, receipt):
        raise ValueError("Record the current product scenario results with /rgx-regression before handoff.")
    return report, receipt


def product_handoff(root: Path, record: str | None, check: bool) -> int:
    report, receipt = checked_regression(root)
    note = receipt_path(root, "handoff.md")
    content = completed_text(note)
    field(content, "Regression receipt", receipt)
    field(content, "Target coverage")
    data = {"schema": 1, "revision": report["commit"], "regression": receipt,
            "regression_notes": digest_file(receipt_path(root, "regression.md")), "handoff": digest_file(note)}
    scenario_evidence = regression_evidence(root, receipt).get("scenario_results")
    if scenario_evidence:
        data["scenario_results"] = scenario_evidence
    digest = hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()
    presented = receipt_path(root, "handoff-presented.json")
    accepted = receipt_path(root, "handoff-accepted.json")
    if check:
        if not accepted.is_file() or json.loads(accepted.read_text(encoding="utf-8")) != data:
            raise ValueError("Present the current product evidence and record explicit final acceptance.")
    elif record is None:
        write_report(presented, data)
    elif digest != record or not presented.is_file() or json.loads(presented.read_text(encoding="utf-8")) != data:
        raise ValueError("The handoff changed or was never presented. Present it again before acceptance.")
    else:
        write_report(accepted, data)
    print(f"Revision: {report['commit']}\nHandoff: {note}\nPresentation: {digest}")
    return 0


def scaffold(root: Path, identifier: str) -> int:
    from .project import create

    root = root.resolve()
    select_iteration(root, identifier)
    check_record(root, identifier, "plan", phase_inputs(root, identifier, "plan"))
    if state_path(root, "project.json").is_file():
        return 0
    if any(path.name not in {".rigel", ".git", ".agents", ".claude", ".DS_Store"} for path in root.iterdir()):
        raise ValueError("The project folder contains application files. Move conflicting files or onboard the existing project.")
    name = scaffold_name(root)
    profile = catalog()[roadmap(root, check=True)["profile"]]
    starter, _ = checked_preflight(root, profile)
    with tempfile.TemporaryDirectory(prefix=".rigel-build-", dir=root.parent) as temp:
        generated = Path(temp) / name
        display_name = field(completed_text(state_path(root, "brief.md")), "Display name")
        create(generated, profile, display_name=display_name)
        copy_approved_inventory(root, generated, profile, starter)
        sources = [(child, root / child.name) for child in generated.iterdir() if child.name != ".rigel"
                   and (child.name != ".git" or not (root / ".git").exists())]
        sources.extend((child, state_path(root, child.name)) for child in (generated / ".rigel").iterdir()
                       if child.name not in {"changes", "brand.md", "specs", "reports"})
        sources.extend((child, state_path(root, folder, child.name))
                       for folder in ("changes", "specs", "reports")
                       for child in (generated / ".rigel" / folder).iterdir())
        for _, destination in sources:
            if destination.exists() or destination.is_symlink():
                raise ValueError(f"Scaffold would overwrite an existing path: {destination}.")
        moved = []
        try:
            for source, destination in sources:
                destination.parent.mkdir(exist_ok=True, parents=True)
                source.rename(destination)
                moved.append((source, destination))
        except OSError:
            for source, destination in reversed(moved):
                destination.rename(source)
            raise
    print(f"Scaffolded {profile['id']} in {root}")
    return 0
