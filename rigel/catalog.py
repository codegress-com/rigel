"""Discover and validate stack manifests."""

from __future__ import annotations

import json
from pathlib import Path
import re

from .project_runner import node_runtime_requirements

ROOT = Path(__file__).resolve().parent.parent
PROFILE_ID = re.compile(r"(web|mobile|desktop)/[a-z][a-z0-9-]*")
TASK_ID = re.compile(r"[a-z][a-z0-9-]*")


def argv(value: object, label: str) -> list[str]:
    if not isinstance(value, list) or not value or not all(isinstance(part, str) and part for part in value):
        raise ValueError(f"{label} must contain a nonempty argument list.")
    return value


def profile_rule_paths(profile_root: Path, data: dict) -> list[Path]:
    names = data.get("rule_files", [])
    if not isinstance(names, list) or not all(
        isinstance(name, str) and re.fullmatch(r"[a-z][a-z0-9-]*\.md", name) for name in names
    ) or len(names) != len(set(names)):
        raise ValueError(f"Invalid rule_files in {profile_root / 'manifest.json'}")
    paths = [profile_root / "rules" / name for name in names]
    for path in paths:
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"Missing regular stack rule: {path}")
    return paths


def catalog(root: Path = ROOT) -> dict[str, dict]:
    profiles = {}
    for manifest in sorted((root / "stacks").glob("*/*/manifest.json")):
        data = json.loads(manifest.read_text(encoding="utf-8"))
        identifier = manifest.parent.relative_to(root / "stacks").as_posix()
        if not PROFILE_ID.fullmatch(identifier) or data["id"] != identifier:
            raise ValueError(f"Invalid profile identity: {manifest}")
        if not isinstance(data["description"], str) or not data["description"].strip():
            raise ValueError(f"Missing profile description: {identifier}")
        generator = argv(data["generator"], f"{identifier} generator")
        if generator.count("{name}") != 1:
            raise ValueError(f"The generator must consume one project name: {identifier}")
        config_env = data.get("generator_config_env", [])
        if not isinstance(config_env, list) or not all(
            isinstance(key, str) and re.fullmatch(r"[A-Z][A-Z0-9_]*CONFIG_DIR", key)
            for key in config_env
        ):
            raise ValueError(f"Invalid generator configuration directory variables: {identifier}")
        argv(data["requirements"], f"{identifier} requirements")
        try:
            node_runtime_requirements(data)
        except ValueError as error:
            raise ValueError(f"{identifier}: {error}") from error
        if data.get("lockfiles") == []:
            reason = data.get("dependency_free")
            if not isinstance(reason, str) or not reason.strip():
                raise ValueError(f"{identifier} must declare why it has no dependency inventory.")
        else:
            argv(data["lockfiles"], f"{identifier} lockfiles")
            if "dependency_free" in data:
                raise ValueError(f"{identifier} cannot combine lockfiles with dependency_free.")
        if "{starter}" in generator and (
            generator.count("{starter}") != 1 or not (manifest.parent / "starter.mjs").is_file()
            or (manifest.parent / "starter.mjs").is_symlink()
        ):
            raise ValueError(f"Missing regular local starter for {identifier}.")
        for lock in data["lockfiles"]:
            if Path(lock).is_absolute() or ".." in Path(lock).parts:
                raise ValueError(f"Unsafe lockfile path: {identifier}")
        commands = data["commands"]
        if not {"run", "build", "test", "lint"} <= commands.keys():
            raise ValueError(f"Missing standard targets: {identifier}")
        for target, command in commands.items():
            if not TASK_ID.fullmatch(target):
                raise ValueError(f"Invalid target: {target}")
            argv(command, target)
        for filename in ("AGENTS.md", "guide.md"):
            if not (manifest.parent / filename).is_file():
                raise ValueError(f"Missing stack guidance: {identifier}/{filename}")
        profile_rule_paths(manifest.parent.resolve(), data)
        profiles[identifier] = data
    if not profiles:
        raise ValueError("The stack catalog is empty.")
    return profiles
