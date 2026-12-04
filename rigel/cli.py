"""Command-line entry points for the shared Rigel tools."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tomllib

from .catalog import ROOT, catalog
from .project import NAME, adopt, create, write_new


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
    print(f"Project: {root.resolve()}")
    print(f"Settings: {config.relative_to(root)}" if config.is_file() else "Settings are pending.")
    changes = sorted(path for path in (state / "changes").iterdir() if path.is_dir()) if (state / "changes").is_dir() else []
    for path in changes:
        progress = [
            stage for stage, name in (
                ("spec", "spec.md"), ("plan", "tasks.md"),
                ("verification", "verification.md"), ("review", "review.md"), ("acceptance", "acceptance.md"),
            ) if (path / name).is_file()
        ]
        print(f"  {path.name}: {', '.join(progress) or 'draft'}")
    if not changes:
        print("No proposed changes.")
    return 0


def one_change(root: Path, identifier: str) -> Path:
    if not NAME.fullmatch(identifier):
        raise ValueError("Use a lowercase change slug, for example add-export.")
    root = root.resolve()
    path = (root / ".rigel" / "changes" / identifier).resolve()
    if not path.is_relative_to(root) or path.parent != root / ".rigel" / "changes":
        raise ValueError("The change directory must remain inside this project.")
    return path


def add_change(root: Path, identifier: str) -> int:
    path = one_change(root, identifier)
    if not (root / ".rigel").is_dir():
        raise ValueError("Initialize or adopt the project before opening a change.")
    path.mkdir(exist_ok=False, parents=True)
    write_new(path / "spec.md", "# Proposed change\n\n## Requirements\n\n## Acceptance scenarios\n")
    print(path)
    return 0


def fingerprint(path: Path) -> str:
    sources = [path / "spec.md"]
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
    return checksum.hexdigest()


def approval(root: Path, identifier: str, approved_digest: str | None, check: bool) -> int:
    path = one_change(root, identifier)
    digest = fingerprint(path)
    stamp = path / "approved.sha256"
    if stamp.is_symlink():
        raise ValueError("Approval must be a regular file.")
    if check:
        if not stamp.is_file() or stamp.read_text(encoding="utf-8").strip() != digest:
            raise ValueError("The current specification and visual references require user approval.")
        print(f"Approved inputs: {digest}")
    elif approved_digest is None:
        print(digest)
    else:
        if approved_digest != digest:
            raise ValueError("The reviewed inputs changed. Show the current version to the user.")
        stamp.write_text(digest + "\n", encoding="utf-8")
        print(f"Recorded user-approved inputs: {digest}")
    return 0


def install_skills(destination: Path) -> int:
    entries = sorted((ROOT / "skills").glob("*/SKILL.md"))
    for source in entries:
        target = destination / source.parent.name / "SKILL.md"
        if target.is_symlink() or target.parent.is_symlink():
            raise ValueError(f"Skill path uses a symlink: {target}")
        if target.exists() and target.read_bytes() != source.read_bytes():
            raise ValueError(f"An existing skill differs: {target}")
    for source in entries:
        write_new(destination / source.parent.name / "SKILL.md", source.read_text(encoding="utf-8"))
    print(f"Installed {len(entries)} skills in {destination.resolve()}")
    return 0


def check_docs(root: Path) -> int:
    required = ("README.md", "CONTRIBUTING.md", "LICENSE", "docs/user-guide.md", "docs/development.md")
    missing = [file for file in required if not (root / file).is_file()]
    if missing:
        raise ValueError(f"Missing documentation: {', '.join(missing)}")
    print("Repository documentation entry points are present.")
    return 0


def parser() -> argparse.ArgumentParser:
    args = argparse.ArgumentParser(prog="rigel", description=__doc__)
    commands = args.add_subparsers(dest="command", required=True)
    commands.add_parser("profiles", help="List stack profiles")
    commands.add_parser("validate-catalog", help="Validate stack manifests")
    commands.add_parser("doctor", help="Check shared tooling")
    self_scan = commands.add_parser("self-check", help="Check the dependency scope of the Rigel runner")
    self_scan.add_argument("mode", choices=("cve", "licenses"))
    init = commands.add_parser("init", help="Create a project with an upstream generator")
    init.add_argument("profile")
    init.add_argument("destination", type=Path)
    onboard = commands.add_parser("onboard", help="Prepare Rigel files in an existing project")
    onboard.add_argument("root", type=Path, nargs="?", default=Path.cwd())
    for name in ("status", "check-docs"):
        command = commands.add_parser(name)
        command.add_argument("root", type=Path, nargs="?", default=Path.cwd())
    change = commands.add_parser("change", help="Open a proposed change")
    change.add_argument("id")
    change.add_argument("--root", type=Path, default=Path.cwd())
    approve = commands.add_parser("approval", help="Inspect or record approved specification inputs")
    approve.add_argument("id")
    approve.add_argument("--root", type=Path, default=Path.cwd())
    options = approve.add_mutually_exclusive_group()
    options.add_argument("--record", metavar="REVIEWED_DIGEST")
    options.add_argument("--check", action="store_true")
    install = commands.add_parser("install-skills", help="Copy skills into an agent's skill directory")
    install.add_argument("destination", type=Path)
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
        case "self-check":
            return self_check(args.mode)
        case "status":
            return status(args.root)
        case "check-docs":
            return check_docs(args.root)
        case "change":
            return add_change(args.root, args.id)
        case "approval":
            return approval(args.root, args.id, args.record, args.check)
        case "install-skills":
            return install_skills(args.destination)
        case "onboard":
            adopt(args.root)
            return 0
        case "init":
            profiles = catalog()
            if args.profile not in profiles:
                raise ValueError(f"Unknown stack: {args.profile}. Run rigel profiles.")
            create(args.destination, profiles[args.profile])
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
