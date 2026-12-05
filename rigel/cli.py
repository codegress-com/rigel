"""Command-line entry points for the shared Rigel tools."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tomllib

from .artifacts import CHANGE_FILES, NAME, prepare, template_text
from .catalog import ROOT, catalog
from .change import add_change, approval
from .progress import STATES, progress, task_progress
from .readiness import readiness, readiness_status
from .visual import visual
from .project import adopt, create
from .context import draft_action, print_context, source_recovery
from .skills_install import install_skills
from .storage import run_storage
from .verification import check_verification, git, revision, run_verification
from .workflow import STAGES, baseline, checkpoint, next_action, present_acceptance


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
        print("No Rigel state. Use the new-project or onboarding skill.")
        return 0
    config = state / "project.json"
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
    if (state / "onboarding-baseline.md").is_file() and not (state / "specs" / "adopted-baseline.md").is_file():
        print("Onboarding baseline needs approval: /rgx-onboard")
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
    commands.add_parser("profiles", help="List stack profiles")
    guide = commands.add_parser("guide", help="Read the guide for one catalog profile")
    guide.add_argument("profile")
    commands.add_parser("validate-catalog", help="Validate stack manifests")
    commands.add_parser("doctor", help="Check shared tooling")
    self_scan = commands.add_parser("self-check", help="Check the dependency scope of the Rigel runner")
    self_scan.add_argument("mode", choices=("cve", "licenses"))
    init = commands.add_parser("init", help="Create a project with an upstream generator")
    init.add_argument("profile")
    init.add_argument("destination", type=Path, nargs="?")
    init.add_argument("--parent", type=Path, help="Create the app under this directory using the draft slug")
    init.add_argument("--draft", help="Import a project draft from the destination parent")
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
    phase.add_argument("id")
    phase.add_argument("stage", choices=STAGES)
    phase.add_argument("--root", type=Path, default=Path.cwd())
    options = phase.add_mutually_exclusive_group(required=True)
    options.add_argument("--record", action="store_true")
    options.add_argument("--check", action="store_true")
    approve = commands.add_parser("approval", help="Inspect or record approved specification inputs")
    approve.add_argument("id")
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
            command.add_argument("phase", choices=(*CHANGE_FILES, "init"))
            command.add_argument("id", nargs="?")
        elif action == "present-acceptance":
            command.add_argument("id")
        else:
            command.add_argument("paths", nargs="+")
    task = commands.add_parser("progress", help="Read or update progress without editing the plan")
    task.add_argument("id")
    task.add_argument("--root", type=Path, default=Path.cwd())
    task.add_argument("--set", nargs=2, metavar=("TASK", "STATE"))
    view = commands.add_parser("visual", help="Render, link, or record the visual decision")
    view.add_argument("id")
    view.add_argument("action", choices=("pending", "none", "deferred", "selected", "render", "links", "command"))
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
    verify.add_argument("id")
    verify.add_argument("--root", type=Path, default=Path.cwd())
    verify.add_argument("--check", action="store_true")
    install = commands.add_parser("install-skills", help="Copy skills into an agent's skill directory")
    install.add_argument("destination", type=Path)
    install.add_argument("--dry-run", action="store_true")
    return args


def run(args: argparse.Namespace) -> int:
    match args.command:
        case "profiles" | "validate-catalog":
            profiles = catalog()
            for name, profile in profiles.items():
                print(f"{name}: {profile['description']}")
            return 0
        case "doctor":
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
            return add_change(args.root, args.id)
        case "prepare":
            if args.kind == "verify":
                revision(args.root.resolve())
            return prepare(args.root, args.kind, args.id)
        case "baseline":
            return baseline(args.root, args.record, args.check)
        case "checkpoint":
            return checkpoint(args.root, args.id, args.stage, args.record)
        case "approval":
            return approval(args.root, args.id, args.record, args.check, args.links)
        case "readiness":
            return readiness(args.root, args.check)
        case "context":
            return print_context(args.root, args.phase, args.id)
        case "present-acceptance":
            return present_acceptance(args.root, args.id)
        case "source-recovery":
            return source_recovery(args.root, args.paths)
        case "preview-guide":
            print(template_text("ui", "preview-guide.md"), end="")
            return 0
        case "progress":
            return progress(args.root, args.id, *(args.set or (None, None)))
        case "visual":
            return visual(args.root, args.id, args.action, args.value, args.playwright, args.kind)
        case "storage-check":
            return run_storage(args.root, args.id, args.url, args.adapter, args.playwright)
        case "verify":
            return check_verification(args.root, args.id) if args.check else run_verification(args.root, args.id)
        case "install-skills":
            return install_skills(args.destination, args.dry_run)
        case "onboard":
            adopt(args.root)
            return 0
        case "init":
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
