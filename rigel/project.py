"""Create or adopt a project without overwriting existing project files."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from .catalog import ROOT
from .project_runner import PACKAGE_LOCKS

NAME = re.compile(r"[a-z][a-z0-9-]{0,62}")
LICENSES = ["Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "MIT"]
BASE_TARGETS = ("doctor", "install", "run", "build", "lint", "test", "docs", "cve", "licenses")


def write_new(path: Path, content: str) -> None:
    if path.exists() or path.is_symlink():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as file:
        file.write(content)


def makefile(extra_targets: set[str]) -> str:
    targets = " ".join((*BASE_TARGETS, *sorted(extra_targets - set(BASE_TARGETS))))
    return f"""PYTHON ?= $(shell for python in python3 python3.15 python3.14 python3.13 python3.12 python3.11; do if "$$python" -c 'import sys; sys.exit(sys.version_info < (3, 11))' >/dev/null 2>&1; then printf '%s' "$$python"; break; fi; done)
ifeq ($(strip $(PYTHON)),)
$(error Python 3.11 or newer is required. Set PYTHON to its executable.)
endif
RIGEL_TASK := $(PYTHON) .rigel/tools/project.py

.DEFAULT_GOAL := help
.PHONY: help dev start check-cve check-licenses verify {targets}

help:
	@echo "Development: make {targets} verify"

{targets}:
	@$(RIGEL_TASK) $@

dev start: run

check-cve: cve

check-licenses: licenses

verify: doctor build lint test docs cve licenses
"""


def configure(root: Path, config: dict, guidance: str, adopted: bool) -> None:
    state = root / ".rigel"
    if state.exists() or state.is_symlink():
        raise ValueError("A Rigel project already exists here.")
    if (root / "docs").is_symlink():
        raise ValueError("The project documentation directory must be local.")
    state.mkdir()
    write_new(state / "project.json", json.dumps(config, indent=2) + "\n")
    write_new(state / "tools" / "project.py", (ROOT / "rigel" / "project_runner.py").read_text(encoding="utf-8"))
    write_new(state / "engineering.md", (ROOT / "policies" / "engineering.md").read_text(encoding="utf-8"))
    write_new(state / "specs" / "README.md", "# Accepted specifications\n\nRecord accepted behavior here after user approval.\n")
    write_new(state / "changes" / "README.md", "# Changes\n\nKeep proposals, approval, plans, verification and reviews by change ID.\n")
    if (root / "Makefile").exists():
        write_new(state / "makefile-reference", makefile(set(config["commands"])))
        print("Existing Makefile preserved. Align its targets with .rigel/makefile-reference.")
    else:
        write_new(root / "Makefile", makefile(set(config["commands"])))
    agents = root / "AGENTS.md"
    instructions = (
        "Read .rigel/specs and the approved change before editing. "
        "Use the project Makefile for development and verification. Read .rigel/engineering.md for domain boundaries and UI composition. "
        "Keep application docs up to date and report incomplete checks.\n\n"
        + guidance.rstrip() + "\n"
    )
    if not adopted and agents.is_file() and not agents.is_symlink():
        with agents.open("a", encoding="utf-8") as file:
            file.write("\n## Rigel workflow\n\n" + instructions)
    else:
        write_new(agents, "# Project instructions\n\n" + instructions)
    write_new(root / "README.md", f"# {root.name}\n\nSee [Development](docs/development.md) to start.\n")
    write_new(root / "docs" / "development.md", (
        "# Development\n\nRun `make doctor`, `make install`, and `make run` from the repository root. "
        "Run `make verify` for the configured verification tasks. See the project configuration for target-specific commands.\n"
    ))
    write_new(root / "docs" / "operations.md", (
        "# Operations\n\nUse the accepted source revision and build instructions in the handoff. "
        "Record application-specific runtime settings, data setup, and recovery steps before handoff.\n"
    ))
    if adopted:
        write_new(state / "onboarding.md", (
            "# Repository onboarding\n\n"
            f"Detected profile: {config['profile']}\n\n"
            "Review code, tests, documentation, and CI. Record evidenced behavior and open questions, "
            "then obtain approval of the baseline. Verify the Makefile contract and dependency coverage.\n"
        ))


def apply_scaffold_files(root: Path, profile_root: Path, profile: dict) -> None:
    for mapping in profile.get("scaffold_files", []):
        template = (profile_root / mapping["source"]).resolve()
        target = root / mapping["target"]
        if not template.is_relative_to(profile_root) or not target.resolve().is_relative_to(root):
            raise ValueError("A scaffold file path is outside its owning directory.")
        expected = mapping.get("previous_sha256")
        if expected is not None:
            current = hashlib.sha256(target.read_bytes()).hexdigest()
            if current != expected:
                raise ValueError(f"The generator changed {mapping['target']}; review the profile adaptation.")
            target.write_bytes(template.read_bytes())
        else:
            if target.exists() or target.is_symlink():
                raise ValueError(f"The generator already provides {mapping['target']}.")
            write_new(target, template.read_text(encoding="utf-8"))
    packages = profile.get("dev_dependencies", {})
    if packages:
        package_file = root / "package.json"
        if not package_file.resolve().is_relative_to(root):
            raise ValueError("The package configuration must remain inside the project.")
        package = json.loads(package_file.read_text(encoding="utf-8"))
        dependencies = package.setdefault("devDependencies", {})
        for name, version in packages.items():
            current = dependencies.setdefault(name, version)
            if current != version:
                raise ValueError(f"The generator declared a different version of {name}.")
        package_file.write_text(json.dumps(package, indent=2) + "\n", encoding="utf-8")


def create(dest: Path, profile: dict) -> None:
    dest = dest.resolve()
    if not NAME.fullmatch(dest.name):
        raise ValueError("Use a lowercase project slug, for example sample-app.")
    if not dest.parent.is_dir():
        raise ValueError("The destination parent must exist.")
    if dest.exists():
        raise ValueError(f"Destination already exists: {dest}")
    if shutil.which(profile["generator"][0]) is None:
        raise ValueError(f"Generator prerequisite is missing: {profile['generator'][0]}")
    with tempfile.TemporaryDirectory(prefix=".rigel-init-", dir=dest.parent) as temp:
        staging = Path(temp)
        args = [dest.name if arg == "{name}" else arg for arg in profile["generator"]]
        subprocess.run(args, cwd=staging, check=True, timeout=600)
        generated = staging / dest.name
        if not generated.is_dir() or generated.is_symlink():
            raise ValueError("The generator did not create the expected project directory.")
        config = {
            "schema": 1,
            "profile": profile["id"],
            "generator": profile["generator"],
            "requirements": profile["requirements"],
            "lockfiles": profile["lockfiles"],
            "commands": profile["commands"],
            "allowed_licenses": LICENSES,
        }
        profile_root = ROOT / "stacks" / profile["id"]
        apply_scaffold_files(generated, profile_root, profile)
        guidance = (profile_root / "AGENTS.md").read_text(encoding="utf-8")
        configure(generated, config, guidance, adopted=False)
        dest.mkdir()
        try:
            for child in generated.iterdir():
                child.rename(dest / child.name)
        except OSError:
            print(f"Review the incomplete project before continuing: {dest}")
            raise


def detect(root: Path) -> dict:
    locks = [lock for lock in (*PACKAGE_LOCKS, "Cargo.lock", "src-tauri/Cargo.lock") if (root / lock).is_file()]
    commands = {}
    requirements = []
    package = root / "package.json"
    if package.is_file():
        data = json.loads(package.read_text(encoding="utf-8"))
        manager = next((PACKAGE_LOCKS[lock][0] for lock in locks if lock in PACKAGE_LOCKS), None)
        if manager:
            requirements = ["node", manager]
            scripts = data.get("scripts", {})
            for target, script in (("run", "dev"), ("build", "build"), ("test", "test"), ("lint", "lint")):
                if script in scripts:
                    commands[target] = [manager, "run", script]
        deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
        if "next" in deps:
            profile = "web/nextjs"
        elif "expo" in deps:
            profile = "mobile/expo"
        elif (root / "src-tauri" / "Cargo.toml").is_file():
            profile = "desktop/tauri"
            requirements.extend(["cargo", "rustc"])
        else:
            profile = "existing/custom"
    else:
        profile = "existing/custom"
    return {
        "schema": 1,
        "profile": profile,
        "requirements": requirements,
        "lockfiles": locks,
        "commands": commands,
        "allowed_licenses": LICENSES,
        "generator": None,
    }


def adopt(root: Path) -> None:
    root = root.resolve()
    if not root.is_dir() or not any(root.iterdir()):
        raise ValueError("Choose an existing, nonempty project directory.")
    configure(root, detect(root), "Follow established project conventions and document any gaps discovered during onboarding.", adopted=True)
