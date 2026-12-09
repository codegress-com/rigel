"""Create or adopt a project without overwriting existing project files."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from .artifacts import NAME, completed_text, copy_template, draft_path, template_text
from .catalog import ROOT, profile_rule_paths
from .project_runner import PACKAGE_LOCKS, node_runtime_status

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


def configure(root: Path, config: dict, guidance: str, adopted: bool, display_name: str | None = None) -> None:
    state = root / ".rigel"
    if state.exists() or state.is_symlink():
        raise ValueError("A Rigel project already exists here.")
    if (root / "docs").is_symlink():
        raise ValueError("The project documentation directory must be local.")
    state.mkdir()
    if not (root / "Makefile").exists():
        config = {**config, "target_evidence": True}
    write_new(state / "project.json", json.dumps(config, indent=2) + "\n")
    write_new(state / "tools" / "project.py", (ROOT / "rigel" / "project_runner.py").read_text(encoding="utf-8"))
    write_new(state / "tools" / "test-reporter.mjs", (ROOT / "scripts" / "test-reporter.mjs").read_text(encoding="utf-8"))
    write_new(state / "engineering.md", (ROOT / "policies" / "engineering.md").read_text(encoding="utf-8"))
    profile_root = ROOT / "stacks" / config["profile"]
    if (profile_root / "guide.md").is_file():
        write_new(state / "stack-guide.md", (profile_root / "guide.md").read_text(encoding="utf-8"))
    manifest = profile_root / "manifest.json"
    if manifest.is_file():
        for source in profile_rule_paths(profile_root, json.loads(manifest.read_text(encoding="utf-8"))):
            write_new(state / "stack-rules" / source.name, source.read_text(encoding="utf-8"))
    write_new(state / "specs" / "README.md", "# Accepted specifications\n\nEach accepted change records current behavior for its scope and identifies any earlier requirements it supersedes. Follow those links when reading the baseline.\n")
    write_new(state / "changes" / "README.md", "# Changes\n\nKeep proposals, approval, plans, verification and reviews by change ID.\n")
    write_new(state / "reports" / ".gitignore", "*\n!.gitignore\n")
    if (root / "Makefile").exists():
        write_new(state / "makefile-reference", makefile(set(config["commands"])))
        print("Existing Makefile preserved. Align its targets with .rigel/makefile-reference.")
    else:
        write_new(root / "Makefile", makefile(set(config["commands"])))
    agents = root / "AGENTS.md"
    instructions = (
        "Read the approved change and applicable project instructions before editing. "
        "Use .rigel/engineering.md for shared engineering rules and .rigel/stack-guide.md for stack setup and target checks. "
        "Keep requirements, code and observable evidence linked. Use the root Makefile for development and verification. "
        "Keep application docs up to date and report incomplete checks.\n\n"
        + guidance.rstrip() + "\n"
    )
    if not adopted and agents.is_file() and not agents.is_symlink():
        with agents.open("a", encoding="utf-8") as file:
            file.write("\n## Rigel workflow\n\n" + instructions)
    else:
        write_new(agents, "# Project instructions\n\n" + instructions)
    readme = f"""# {display_name or root.name}

Run these commands from this folder:

```sh
make doctor
make install
make run
```

Open the address or application window shown by the development command.
Use `make help` to see the development and verification targets.

See [Development](docs/development.md) and [Operations](docs/operations.md).
"""
    if adopted:
        write_new(root / "README.md", readme)
    else:
        if (root / "README.md").is_symlink():
            raise ValueError("The generated README must be a regular file.")
        (root / "README.md").write_text(readme, encoding="utf-8")
    for name in ("development.md", "operations.md"):
        write_new(root / "docs" / name, template_text("docs", name))
    if adopted:
        copy_template("project", state / "onboarding.md")
        copy_template("project", state / "onboarding-baseline.md")
    else:
        copy_template("project", state / "brand.md")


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


def create(dest: Path, profile: dict, draft_id: str | None = None, *, display_name: str | None = None) -> None:
    dest = dest.parent.resolve() / dest.name
    if not NAME.fullmatch(dest.name):
        raise ValueError("Use a lowercase project slug, for example sample-app.")
    if not dest.parent.is_dir():
        raise ValueError("The destination parent must exist.")
    if dest.exists() or dest.is_symlink():
        raise ValueError(f"Destination already exists: {dest}")
    node = node_runtime_status(profile)
    if node is not None and not node[0]:
        raise ValueError(node[1])
    if shutil.which(profile["generator"][0]) is None:
        raise ValueError(f"Generator prerequisite is missing: {profile['generator'][0]}")
    inputs = {}
    if draft_id:
        for name in ("brief.md", "spec.md", "brand.md"):
            inputs[name] = completed_text(draft_path(dest.parent, draft_id, name))
    with tempfile.TemporaryDirectory(prefix=".rigel-init-", dir=dest.parent) as temp:
        staging = Path(temp)
        profile_root = ROOT / "stacks" / profile["id"]
        replacements = {"{name}": dest.name, "{starter}": str(profile_root / "starter.mjs")}
        args = [replacements.get(arg, arg) for arg in profile["generator"]]
        preferences = staging / "generator-config"
        preferences.mkdir()
        environment = dict(os.environ)
        for key in profile.get("generator_config_env", []):
            environment[key] = str(preferences)
        try:
            subprocess.run(args, cwd=staging, env=environment, check=True, timeout=600)
        except subprocess.SubprocessError as error:
            raise ValueError(f"{profile['id']} generator failed. Your draft is intact. Check the generator output, then retry initialization.") from error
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
            **({"node_runtime": profile["node_runtime"]} if "node_runtime" in profile else {}),
            "allowed_licenses": LICENSES,
            **({"dependency_free": profile["dependency_free"]} if profile.get("dependency_free") else {}),
            **({"test_patterns": ["src-tauri/tests/*.rs"]} if profile["id"] == "desktop/tauri" else {}),
        }
        apply_scaffold_files(generated, profile_root, profile)
        package_file = generated / "package.json"
        if package_file.is_file():
            if package_file.is_symlink():
                raise ValueError("The package configuration must remain inside the project.")
            package = json.loads(package_file.read_text(encoding="utf-8"))
            if "test" not in package.setdefault("scripts", {}):
                package["scripts"]["test"] = "node --test"
                package_file.write_text(json.dumps(package, indent=2) + "\n", encoding="utf-8")
        guidance = (profile_root / "AGENTS.md").read_text(encoding="utf-8")
        display_name = next((line.removeprefix("Display name:").strip()
                             for line in inputs.get("brief.md", "").splitlines()
                             if line.startswith("Display name:")), display_name)
        configure(generated, config, guidance, adopted=False, display_name=display_name)
        if inputs:
            state = generated / ".rigel"
            write_new(state / "brief.md", inputs["brief.md"])
            write_new(state / "changes" / "initial-scope" / "spec.md", inputs["spec.md"])
            (state / "brand.md").write_text(inputs["brand.md"], encoding="utf-8")
            write_new(state / "changes" / "initial-scope" / "visual-state.json", '{"mode":"pending","kind":"first"}\n')
        subprocess.run(["git", "init", "--quiet"], cwd=generated, check=True)
        git_root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=generated, text=True)
        if Path(git_root.strip()).resolve() != generated.resolve():
            raise ValueError("Could not establish an independent application Git root.")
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
    config = {**detect(root), "adopted": True}
    configure(root, config, "Follow established project conventions and document any gaps discovered during onboarding.", adopted=True)
