"""Command-line entry points for the shared Rigel tools."""

from __future__ import annotations

import argparse
import contextlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tomllib

from .artifacts import CHANGE_FILES, DIRECTION_ID, NAME, completed_text, prepare, state_path, template_text
from .blocked import PhaseBlocked, blocked_result
from .catalog import ROOT, catalog
from .change import add_change, approval, one_change
from .coverage import requires_coverage, run_scenario, scenario_results, scenarios
from .decisions import ACCESS_MODES, CATEGORIES, STATUSES, edit_decisions
from .progress import STATES, progress, task_progress
from .preflight import profile_preflight
from . import product
from .readiness import readiness, readiness_status
from .visual import visual, visual_impact
from .project import adopt, create
from .project_runner import doctor as project_doctor, read_config
from .context import draft_action, print_context, source_recovery
from .skills_install import install_skills
from .storage import run_storage
from .verification import check_verification, git, revision, run_verification
from .workflow import (STAGES, baseline, checkpoint, needs_implementation, next_action,
                       present_acceptance, require_adopted_baseline, review_context)


WORKFLOW_CONTRACT = 2


def doctor() -> int:
    missing = False
    for tool in ("git", "make"):
        state = "ready" if shutil.which(tool) else "missing"
        missing |= state == "missing"
        print(f"{state}: {tool}")
    print(f"ready: Python {sys.version_info.major}.{sys.version_info.minor}")
    for tool in ("node", "pnpm", "osv-scanner", "cargo"):
        state = "ready" if shutil.which(tool) else "optional until required by a profile"
        print(f"{state}: {tool}")
    return int(missing)


def self_check(mode: str) -> int:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    if project["project"]["dependencies"] or project["project"].get("optional-dependencies"):
        raise ValueError(f"{mode}: declare a lockfile and scanner before adding runtime dependencies.")
    print(f"{mode}: the Rigel runner declares zero third-party Python runtime dependencies. Generated projects have their own checks.")
    return 0


def status(root: Path) -> int:
    state = root / ".rigel"
    if not state.is_dir():
        print("No Rigel state. Use /rgx-init for a new app or /rgx-onboard for existing code.")
        return 0
    config = state / "project.json"
    if product.managed(root):
        return product_status(root, config)
    if not config.is_file():
        drafts = state / "drafts"
        for path in sorted(drafts.iterdir()) if drafts.is_dir() else ():
            if path.is_dir() and (path / "brief.md").is_file():
                print(f"Draft {path.name}: {draft_action(path)} (before final approval)")
        return 0
    print(f"Project: {root.resolve()}")
    print(f"Profile: {json.loads(config.read_text(encoding='utf-8'))['profile']}")
    print(f"Dependency readiness: {readiness_status(root)}")
    try:
        if Path(git(root, "rev-parse", "--show-toplevel")).resolve() != root.resolve():
            print("Source revision: the app needs its own Git root before verification.")
        else:
            git(root, "rev-parse", "--verify", "HEAD")
    except ValueError:
        print("Source revision: create the first local application commit before verification.")
    try:
        require_adopted_baseline(root)
    except ValueError as error:
        print(error)
        return 0
    changes = sorted(path for path in (state / "changes").iterdir() if path.is_dir() and (path / "spec.md").is_file()) if (state / "changes").is_dir() else []
    for path in changes:
        print(f"  {path.name}: {next_action(root, path.name)}")
        if (path / "tasks.md").is_file():
            try:
                progress_states = task_progress(path)
            except ValueError:
                continue
            print("    Tasks: " + ", ".join(
                f"{sum(current == name for current in progress_states.values())} {name}" for name in STATES
            ))
    if not changes:
        print("No proposed changes.")
    return 0


def product_status(root: Path, config: Path) -> int:
    print(f"Project: {root.resolve()}")
    if config.is_file():
        print(f"Profile: {json.loads(config.read_text(encoding='utf-8'))['profile']}")
        print(f"Dependency readiness: {readiness_status(root)}")
    next_step = product.product_next(root)
    if next_step != "/rgx-spec":
        print(f"Next: {next_step}")
        return 0
    active = []
    remaining = []
    for item in product.roadmap(root, check=True)["iterations"]:
        identifier = item["id"]
        closed = product.archive_receipt(root, identifier)
        if closed:
            print(f"  {identifier}: archived at {closed['revision']}")
        elif state_path(root, "changes", identifier, "spec.md").is_file():
            active.append(next_action(root, identifier))
            print(f"  {identifier}: {active[-1]}")
        else:
            remaining.append(identifier)
            print(f"  {identifier}: planned")
    if active or remaining:
        print("Next: " + (active[0] if len(active) == 1 else "/rgx-spec"))
        return 0
    try:
        product.checked_regression(root)
    except (OSError, ValueError, KeyError, TypeError):
        print("Next: /rgx-regression")
    else:
        try:
            product.product_handoff(root, None, check=True)
        except (OSError, ValueError, KeyError, TypeError):
            print("Next: /rgx-handoff")
        else:
            print("Product accepted and handed off.")
    return 0

def check_docs(root: Path) -> int:
    required = (
        "README.md", "CONTRIBUTING.md", "LICENSE",
        "docs/install.md", "docs/user-guide.md", "docs/development.md",
    )
    missing = [file for file in required if not (root / file).is_file()]
    if missing:
        raise ValueError(f"Missing documentation: {', '.join(missing)}")
    print("Repository documentation entry points are present.")
    return 0


def parser() -> argparse.ArgumentParser:
    args = argparse.ArgumentParser(prog="rigel", description=__doc__)
    commands = args.add_subparsers(dest="command", required=True)
    contract = commands.add_parser("contract", help="Check that skills and the runner share a workflow contract")
    contract.add_argument("required", type=int, nargs="?")
    decisions = commands.add_parser("decisions", help="Read, validate, or update the decision ledger")
    decisions.add_argument("--root", type=Path, default=Path.cwd())
    decisions.add_argument("--scope")
    action = decisions.add_mutually_exclusive_group()
    action.add_argument("--check", action="store_true")
    action.add_argument("--set", dest="decision_id")
    decisions.add_argument("--category", choices=CATEGORIES)
    decisions.add_argument("--status", choices=STATUSES)
    decisions.add_argument("--statement")
    decisions.add_argument("--intent")
    decisions.add_argument("--access-mode", choices=ACCESS_MODES)
    decisions.add_argument("--applies-to", action="append")
    commands.add_parser("profiles", help="List stack profiles")
    guide = commands.add_parser("guide", help="Read the guide for one catalog profile")
    guide.add_argument("profile")
    commands.add_parser("validate-catalog", help="Validate stack manifests")
    tools = commands.add_parser("doctor", help="Check tooling and configured project runtime")
    tools.add_argument("--root", type=Path, default=Path.cwd())
    self_scan = commands.add_parser("self-check", help="Check the dependency scope of the Rigel runner")
    self_scan.add_argument("mode", choices=("cve", "licenses"))
    init = commands.add_parser("init", help="Prepare a workspace or scaffold an earlier draft")
    init.add_argument("profile", nargs="?", help="Legacy direct scaffold profile")
    init.add_argument("--root", type=Path, default=Path.cwd())
    init.add_argument("destination", type=Path, nargs="?")
    init.add_argument("--parent", type=Path, help="Create the app under this directory using the draft slug")
    init.add_argument("--draft", help="Import a project draft from the destination parent")
    starter = commands.add_parser("profile-preflight", help="Resolve and check a starter before roadmap approval")
    starter.add_argument("profile")
    starter.add_argument("--root", type=Path, default=Path.cwd())
    starter.add_argument("--allow-license", action="append", default=[], metavar="SPDX_ID")
    starter.add_argument("--reason")
    for name in ("product", "roadmap", "scaffold", "archive", "regression", "product-handoff"):
        command = commands.add_parser(name)
        command.add_argument("--root", type=Path, default=Path.cwd())
        if name == "product":
            command.add_argument("phase", choices=("new", "brief", "ui", "roadmap", "handoff"))
        elif name in {"scaffold", "archive"}:
            command.add_argument("id", nargs="?")
            if name == "archive":
                command.add_argument("--doc", action="append", default=[])
        else:
            options = command.add_mutually_exclusive_group()
            options.add_argument("--check", action="store_true")
            if name == "regression":
                options.add_argument("--record", action="store_true")
            else:
                options.add_argument("--record", metavar="REVIEWED_DIGEST")
    onboard = commands.add_parser("onboard", help="Prepare Rigel files in an existing project")
    onboard.add_argument("root", type=Path, nargs="?", default=Path.cwd())
    for name in ("status", "check-docs"):
        command = commands.add_parser(name)
        command.add_argument("root", type=Path, nargs="?", default=Path.cwd())
    change = commands.add_parser("change", help="Open a proposed change")
    change.add_argument("id")
    change.add_argument("--root", type=Path, default=Path.cwd())
    artifact = commands.add_parser("prepare", help="Create missing workflow documents from templates")
    artifact.add_argument("kind", choices=("draft", "brand", "onboarding", *CHANGE_FILES))
    artifact.add_argument("id", nargs="?")
    artifact.add_argument("--root", type=Path, default=Path.cwd())
    adopt_baseline = commands.add_parser("baseline", help="Inspect or record an approved onboarding baseline")
    adopt_baseline.add_argument("--root", type=Path, default=Path.cwd())
    options = adopt_baseline.add_mutually_exclusive_group()
    options.add_argument("--record", metavar="REVIEWED_DIGEST")
    options.add_argument("--check", action="store_true")
    phase = commands.add_parser("checkpoint", help="Check or record the current inputs to a completed phase")
    phase.add_argument("id", nargs="?")
    phase.add_argument("stage", choices=STAGES)
    phase.add_argument("--root", type=Path, default=Path.cwd())
    options = phase.add_mutually_exclusive_group(required=True)
    options.add_argument("--record", action="store_true")
    options.add_argument("--check", action="store_true")
    approve = commands.add_parser("approval", help="Inspect or record approved specification inputs")
    approve.add_argument("id", nargs="?")
    approve.add_argument("--root", type=Path, default=Path.cwd())
    approve.add_argument("--links", action="store_true")
    options = approve.add_mutually_exclusive_group()
    options.add_argument("--record", metavar="REVIEWED_DIGEST")
    options.add_argument("--check", action="store_true")
    ready = commands.add_parser("readiness", help="Check all configured dependency inventories against project policy")
    ready.add_argument("--root", type=Path, default=Path.cwd())
    ready.add_argument("--check", action="store_true", help="Check freshness without running the scanners")
    commands.add_parser("preview-guide", help="Show the local browser preview contract")
    for action in ("context", "present-acceptance", "source-recovery"):
        command = commands.add_parser(action)
        command.add_argument("--root", type=Path, default=Path.cwd())
        if action == "context":
            command.add_argument("phase", choices=(*CHANGE_FILES, "init", "new", "brief", "roadmap", "regression"))
            command.add_argument("--json", action="store_true")
            command.add_argument("id", nargs="?")
        elif action == "present-acceptance":
            command.add_argument("id", nargs="?")
        else:
            command.add_argument("paths", nargs="+")
    task = commands.add_parser("progress", help="Read or update progress without editing the plan")
    task.add_argument("id", nargs="?")
    task.add_argument("--root", type=Path, default=Path.cwd())
    task.add_argument("--set", nargs=2, metavar=("TASK", "STATE"))
    view = commands.add_parser("visual", help="Render, link, or record the visual decision")
    view.add_argument("id")
    view.add_argument("action", choices=("pending", "none", "deferred", "selected", "render", "links", "quality", "command"))
    view.add_argument("value", nargs="?")
    view.add_argument("--root", type=Path, default=Path.cwd())
    view.add_argument("--kind", choices=("first", "scoped"))
    view.add_argument("--playwright", type=Path)
    storage = commands.add_parser("storage-check", help="Run the browser-local persistence contract")
    storage.add_argument("id")
    storage.add_argument("url")
    storage.add_argument("adapter", type=Path)
    storage.add_argument("--root", type=Path, default=Path.cwd())
    storage.add_argument("--playwright", type=Path)
    verify = commands.add_parser("verify", help="Run or check verification for an approved change")
    verify.add_argument("id", nargs="?")
    verify.add_argument("--root", type=Path, default=Path.cwd())
    verify.add_argument("--check", action="store_true")
    scenario = commands.add_parser("scenario-run", help="Run and record an approved scenario against the current verification receipt")
    scenario.add_argument("scope")
    scenario.add_argument("scenario")
    scenario.add_argument("--root", type=Path, default=Path.cwd())
    scenario.add_argument("--command", dest="executable", nargs=argparse.REMAINDER, default=[])
    install = commands.add_parser("install-skills", help="Copy skills into an agent's skill directory")
    install.add_argument("destination", type=Path)
    install.add_argument("--dry-run", action="store_true")
    return args


def iteration_id(root: Path, identifier: str | None) -> str:
    require_adopted_baseline(root)
    if product.managed(root):
        return product.select_iteration(root, identifier)
    if identifier is not None:
        return identifier
    changes = [path.parent.name for path in state_path(root, "changes").glob("*/spec.md")]
    if len(changes) == 1:
        return changes[0]
    raise ValueError("Choose an existing change by name; run rigel status to see its ID.")


def open_context(root: Path, phase: str, identifier: str | None, *, structured: bool = False) -> int:
    details = {}

    def open_phase() -> tuple[int, str | None]:
        nonlocal identifier
        try:
            require_adopted_baseline(root)
        except ValueError as error:
            raise PhaseBlocked("/rgx-onboard", "Approve the observed baseline.", "onboard") from error
        if phase in {"new", "brief", "roadmap"}:
            return product.prepare_product(root, phase, details=details), None
        if product.managed(root):
            if phase == "regression":
                product.regression_inputs(root)
                return 0, "/rgx-regression"
            if phase == "handoff":
                return product.prepare_product(root, "handoff", details=details), "/rgx-handoff"
            if phase == "ui" and (identifier == DIRECTION_ID or (identifier is None and product.defaults_to_project_ui(root))):
                identifier = DIRECTION_ID
                return product.prepare_product(root, "ui", details=details), product.product_next(root)
            identifier = product.select_iteration(root, identifier, open_new=phase == "spec")
            gate(root, identifier, phase)
        elif state_path(root, "project.json").is_file():
            if phase == "spec" and identifier and not one_change(root, identifier).is_dir():
                add_change(root, identifier)
            identifier = iteration_id(root, identifier)
            gate(root, identifier, phase)
        return print_context(root, phase, identifier, details=details), details.get("next")

    if not structured:
        return open_phase()[0]
    output = io.StringIO()
    result = {"phase": phase}
    with contextlib.redirect_stdout(output):
        try:
            code, next_command = open_phase()
            result.update(status="ready" if code == 0 else "blocked", next=next_command)
        except (OSError, ValueError, KeyError, TypeError) as error:
            code = 2
            result.update(blocked_result(root, error, f"/rgx-{phase}"))
    result.update(id=details.get("id", identifier), files=details.get("files", []),
                  coverage=details.get("coverage", False), named_tests=details.get("named_tests", False), context=output.getvalue().splitlines())
    if "discovery" in details:
        result["discovery"] = details["discovery"]
    print(json.dumps(result))
    return code


def gate(root: Path, identifier: str, phase: str) -> None:
    scope = one_change(root, identifier)
    if not (scope / "spec.md").is_file():
        raise PhaseBlocked(f"/rgx-spec {identifier}", "The iteration has not been opened.", "scope")
    if phase == "handoff" and product.managed(root):
        raise ValueError("Use /rgx-handoff for the product after /rgx-regression.")
    if phase == "ui":
        if (product.managed(root) or requires_coverage(scope)) and visual_impact(completed_text(scope / "spec.md")) != "required":
            raise PhaseBlocked(f"/rgx-spec {identifier}", "Record a required visual impact before opening UI.", "scope")
    elif phase in {"plan", "implement", "verify", "review", "accept", "handoff"}:
        prerequisite = {"plan": "spec", "implement": "plan", "verify": "implement", "review": "implement",
                        "accept": "review", "handoff": "accept"}[phase]
        if prerequisite == "implement" and not needs_implementation(root, scope):
            prerequisite = "plan"
        try:
            if prerequisite == "spec":
                approval(root, identifier, None, True)
            else:
                checkpoint(root, identifier, prerequisite, False)
        except (OSError, ValueError, KeyError) as error:
            code = {"spec": "scope", "plan": "plan", "implement": "implementation",
                    "review": "review", "accept": "acceptance"}[prerequisite]
            raise PhaseBlocked(f"/rgx-{prerequisite} {identifier}", str(error), code) from error
        if phase in {"verify", "review", "accept"}:
            try:
                revision(root.resolve())
            except ValueError as error:
                raise PhaseBlocked(f"/rgx-implement {identifier}", str(error), "implementation") from error
        if phase == "review":
            try:
                context = review_context(root, identifier)
                completed_text(scope / "verification.md")
                if requires_coverage(scope):
                    scenario_results(root, identifier, scenarios(completed_text(scope / "spec.md")),
                                     context["Verification receipt"])
            except (OSError, ValueError, KeyError) as error:
                raise PhaseBlocked(f"/rgx-verify {identifier}", str(error), "verification") from error


def record_scenario(root: Path, scope: str, case: str, executable: list[str]) -> int:
    if scope == product.REGRESSION_ID:
        cases = product.regression_scenarios(root)

        def binding():
            return product.current_regression(root)[1]
    else:
        scope = iteration_id(root, scope)
        gate(root, scope, "verify")
        cases = scenarios(completed_text(one_change(root, scope) / "spec.md"))

        def binding():
            return review_context(root, scope)["Verification receipt"]
    if case not in cases:
        raise ValueError(f"Unknown approved scenario: {case}.")
    return run_scenario(root, scope, case, executable, binding)


def run(args: argparse.Namespace) -> int:
    match args.command:
        case "contract":
            if args.required is not None and args.required != WORKFLOW_CONTRACT:
                raise ValueError("Runner and skills use different workflow contracts. Run setup from the same installation source.")
            print(f"Rigel workflow contract: {WORKFLOW_CONTRACT}")
            return 0
        case "decisions":
            if args.decision_id is None and any((args.category, args.status, args.statement, args.intent, args.applies_to, args.access_mode)):
                raise ValueError("Use --set <id> to supply decision fields.")
            entry = None
            if args.decision_id is not None:
                entry = {"id": args.decision_id, "category": args.category,
                         "status": args.status, "statement": args.statement}
                if args.intent is not None:
                    entry["intent"] = args.intent
                if args.access_mode is not None:
                    entry["access_mode"] = args.access_mode
                if args.applies_to is not None:
                    entry["applies_to"] = args.applies_to
            if args.scope:
                args.scope = iteration_id(args.root, args.scope)
            return edit_decisions(args.root, args.scope, entry)
        case "profiles" | "validate-catalog":
            profiles = catalog()
            for name, profile in profiles.items():
                print(f"{name}: {profile['description']}")
            return 0
        case "doctor":
            if state_path(args.root, "project.json").is_file():
                return project_doctor(read_config(args.root))
            return doctor()
        case "guide":
            if args.profile not in catalog():
                raise ValueError(f"Unknown stack: {args.profile}. Run rigel profiles.")
            print((ROOT / "stacks" / args.profile / "guide.md").read_text(encoding="utf-8"), end="")
            return 0
        case "self-check":
            return self_check(args.mode)
        case "status":
            return status(args.root)
        case "check-docs":
            return check_docs(args.root)
        case "change":
            if product.managed(args.root):
                print(product.select_iteration(args.root, args.id, open_new=True))
                return 0
            require_adopted_baseline(args.root)
            return add_change(args.root, args.id)
        case "product":
            return product.prepare_product(args.root, args.phase)
        case "profile-preflight":
            return profile_preflight(args.root, args.profile, args.allow_license, args.reason)
        case "roadmap":
            product.roadmap(args.root, args.record, args.check)
            return 0
        case "scaffold":
            if not product.managed(args.root):
                raise ValueError("Scaffold is for a new workspace prepared with /rgx-init.")
            return product.scaffold(args.root, iteration_id(args.root, args.id))
        case "archive":
            identifier = args.id if args.id is not None else iteration_id(args.root, None)
            return product.archive(args.root, identifier, args.doc)
        case "regression":
            return product.regression(args.root, args.check, args.record)
        case "product-handoff":
            return product.product_handoff(args.root, args.record, args.check)
        case "prepare":
            if args.kind in CHANGE_FILES:
                if product.managed(args.root) and args.kind == "ui" and args.id == DIRECTION_ID:
                    product.prepare_product(args.root, "ui")
                else:
                    args.id = iteration_id(args.root, args.id)
                    gate(args.root, args.id, args.kind)
            if args.kind == "verify":
                revision(args.root.resolve())
            return prepare(args.root, args.kind, args.id)
        case "baseline":
            return baseline(args.root, args.record, args.check)
        case "checkpoint":
            return checkpoint(args.root, iteration_id(args.root, args.id), args.stage, args.record)
        case "approval":
            return approval(args.root, iteration_id(args.root, args.id), args.record, args.check, args.links)
        case "readiness":
            return readiness(args.root, args.check)
        case "context":
            return open_context(args.root, args.phase, args.id, structured=args.json)
        case "present-acceptance":
            return present_acceptance(args.root, iteration_id(args.root, args.id))
        case "source-recovery":
            return source_recovery(args.root, args.paths)
        case "preview-guide":
            print(template_text("ui", "preview-guide.md"), end="")
            return 0
        case "progress":
            return progress(args.root, iteration_id(args.root, args.id), *(args.set or (None, None)))
        case "visual":
            require_adopted_baseline(args.root)
            if args.id != DIRECTION_ID and (product.managed(args.root) or requires_coverage(one_change(args.root, args.id))):
                identifier = iteration_id(args.root, args.id)
                if args.action != "none":
                    gate(args.root, identifier, "ui")
            return visual(args.root, args.id, args.action, args.value, args.playwright, args.kind)
        case "storage-check":
            return run_storage(args.root, iteration_id(args.root, args.id), args.url, args.adapter, args.playwright)
        case "verify":
            identifier = iteration_id(args.root, args.id)
            gate(args.root, identifier, "verify")
            if args.check:
                if requires_coverage(one_change(args.root, identifier)):
                    gate(args.root, identifier, "review")
                return check_verification(args.root, identifier)
            return run_verification(args.root, identifier)
        case "scenario-run":
            return record_scenario(args.root, args.scope, args.scenario, args.executable)
        case "install-skills":
            return install_skills(args.destination, args.dry_run)
        case "onboard":
            adopt(args.root)
            return 0
        case "init":
            if args.profile is None:
                if args.parent or args.draft:
                    raise ValueError("A legacy draft import needs the stack profile.")
                if product.managed(args.root):
                    return status(args.root)
                result = product.workspace(args.root)
                print("Next: /rgx-new")
                return result
            profiles = catalog()
            if args.profile not in profiles:
                raise ValueError(f"Unknown stack: {args.profile}. Run rigel profiles.")
            if args.destination is not None and args.parent is not None:
                raise ValueError("Choose either an explicit destination or --parent.")
            destination = args.destination
            if destination is None:
                if not args.draft or not NAME.fullmatch(args.draft):
                    raise ValueError("Supply a destination or a valid --draft slug with optional --parent.")
                destination = (args.parent or Path.cwd()) / args.draft
            create(destination, profiles[args.profile], args.draft)
            print(f"Project: {destination.resolve()}")
            if args.draft:
                print_context(destination, "spec", "initial-scope")
                for host in (".agents", ".claude"):
                    parent_skills = destination.parent / host / "skills"
                    if (parent_skills / "rgx-spec/SKILL.md").is_file():
                        import shlex
                        print("For project-scoped skills in a fresh session: " + shlex.join(
                            ("rigel", "install-skills", str((destination / host / "skills").resolve()))
                        ))
            return 0
    raise ValueError(f"Unknown command: {args.command}")


def main(argv: list[str] | None = None) -> int:
    try:
        return run(parser().parse_args(argv))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print(f"Rigel: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
