"""Validate the evidence produced by project Make targets."""

import json
import os
from pathlib import Path

from .project_runner import TARGET_REPORTS, report_sources

SCAN_NAMES = ("cve.json", "licenses.json")
TEST_NAME = "tests.json"
TEST_GLOBS = ("*.test.*", "*.spec.*")
EXCLUDED_DIRS = {".git", ".rigel", ".next", "node_modules", "dist", "build", "target", "coverage", ".venv", "vendor"}
TEST_SUFFIXES = {".js", ".cjs", ".mjs", ".ts", ".cts", ".mts", ".tsx", ".jsx"}


def test_files(root: Path, config: dict) -> set[str]:
    patterns = config.get("test_patterns", [])
    if not isinstance(patterns, list) or not all(isinstance(item, str) and item for item in patterns):
        raise ValueError("test_patterns must list nonempty test path patterns.")
    expected = set()
    for folder, dirs, names in os.walk(root):
        dirs[:] = [name for name in dirs if name not in EXCLUDED_DIRS and not name.startswith(".")]
        for name in names:
            path = Path(folder, name).relative_to(root)
            javascript = path.suffix in TEST_SUFFIXES and (
                "__tests__" in path.parts[:-1] or any(path.match(glob) for glob in TEST_GLOBS)
            )
            if javascript or any(path.match(glob) for glob in patterns):
                expected.add(path.as_posix())
    excluded = config.get("test_exclusions", {})
    if not isinstance(excluded, dict) or any(not isinstance(reason, str) or not reason.strip() for reason in excluded.values()):
        raise ValueError("test_exclusions must map project-relative test paths to reasons.")
    if set(excluded) - expected:
        raise ValueError("A test exclusion does not match a discovered test file.")
    return expected - excluded.keys()


def read_evidence(path: Path) -> dict:
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Missing evidence: {path.name}. See the project Makefile evidence contract.")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected an evidence object in {path.name}.")
    return data


def scan_evidence(root: Path, config: dict, directory: Path, name: str) -> str:
    sources = report_sources(root, config)
    if not sources:
        return "No third-party dependencies declared: " + config["dependency_free"]
    result = read_evidence(directory / name)
    inventories = {}
    for item in result.get("results", []):
        path = (root / item["source"]["path"]).resolve()
        packages = item["packages"]
        if path not in sources or path in inventories or not isinstance(packages, list) or not packages:
            raise ValueError(f"Unexpected or empty inventory in {name}: {path}")
        inventories[path] = packages
    if inventories.keys() != sources:
        raise ValueError(f"{name} does not cover every declared inventory.")
    findings = []
    for path, packages in sorted(inventories.items()):
        for record in packages:
            if name == "cve.json":
                values = [item["id"] for item in record.get("vulnerabilities", [])]
            else:
                licenses = record.get("licenses") or ["UNKNOWN"]
                values = record.get("license_violations", []) or (["UNKNOWN"] if "UNKNOWN" in licenses else [])
            if values:
                package = record["package"]
                findings.append(f"{path.relative_to(root)}: {package['name']}@{package['version']} ({', '.join(values)})")
    if findings:
        raise ValueError(f"{name}: {len(findings)} package finding(s)\n" + "\n".join(findings))
    return f"{name}: {sum(map(len, inventories.values()))} package records across {len(inventories)} inventories"


def target_evidence(config: dict, directory: Path) -> dict:
    result = {}
    kinds = {"docs": {"entry-points-only"}, "build": {"syntax-only", "command"}, "lint": {"syntax-only", "command"}}
    for target, name in TARGET_REPORTS.items():
        path = directory / name
        if not path.exists() and not path.is_symlink() and config.get("target_evidence") is not True:
            result[target] = {"kind": "unreported"}
            continue
        data = read_evidence(path)
        command = [] if target == "docs" else config.get("commands", {}).get(target)
        if (data.get("target") != target or data.get("kind") not in kinds[target]
                or type(data.get("exit_code")) is not int or data["exit_code"] != 0
                or data.get("command") != command or not isinstance(data.get("paths"), list)
                or any(not isinstance(value, str) or not value.strip() for value in data["paths"])):
            raise ValueError(f"{name} must describe the successful configured {target} target.")
        result[target] = data
    return result


def checked_artifacts(root: Path, config: dict, directory: Path, quiet: bool = False) -> list[str]:
    names = []
    for name in SCAN_NAMES:
        summary = scan_evidence(root, config, directory, name)
        if not quiet:
            print(summary)
        if config["lockfiles"]:
            names.append(name)
    expected = test_files(root, config)
    if not expected and config.get("generator"):
        raise ValueError("No application tests were found. Add tests or configure test_patterns for this stack.")
    if expected:
        collected = read_evidence(directory / TEST_NAME).get("files")
        if not isinstance(collected, list) or not all(isinstance(item, str) for item in collected):
            raise ValueError("tests.json must list the collected files.")
        missing = expected - set(collected)
        if missing:
            raise ValueError("Test files were not collected: " + ", ".join(sorted(missing)))
        if not quiet:
            print("Collected test files: " + ", ".join(sorted(expected)))
        names.append(TEST_NAME)
    return names
