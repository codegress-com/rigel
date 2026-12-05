"""Run both dependency checks and summarize only current evidence."""

import json
import os
from pathlib import Path
import subprocess

from .artifacts import state_path
from .evidence import scan_evidence
from .project_runner import read_config, report_sources
from .verification import digest_file, write_report

TARGETS = ("cve", "licenses")


def dependency_inputs(root: Path, config: dict) -> dict:
    manifests = {root / name for name in ("package.json", "src-tauri/Cargo.toml", "Cargo.toml", "pyproject.toml")
                 if (root / name).is_file()}
    return {
        "allowed_licenses": config["allowed_licenses"],
        "dependency_free": config.get("dependency_free"),
        "inputs_sha256": {path.relative_to(root).as_posix(): digest_file(path)
                          for path in sorted(report_sources(root, config) | manifests)},
    }


def readiness_result(root: Path) -> tuple[str, bool]:
    root = root.resolve()
    reports = state_path(root, "reports", "readiness")
    record = reports / "result.json"
    if (reports / ".lock").exists():
        return "Checks are in progress. Wait for readiness to finish.", False
    config = read_config(root)
    try:
        current = dependency_inputs(root, config)
    except ValueError as error:
        return str(error), False
    if not record.is_file():
        return "Run rigel readiness for this inventory and policy.", False
    snapshot = json.loads(record.read_text(encoding="utf-8"))
    if snapshot.get("inputs") != current:
        return "The dependencies or license policy changed. Run rigel readiness.", False
    checks = snapshot.get("checks", {})
    failed = [mode for mode in TARGETS if checks.get(mode) != 0]
    if failed:
        return "Blocked by " + ", ".join(failed) + ". See .rigel/reports/readiness/.", False
    if config["lockfiles"]:
        hashes = snapshot.get("scan_sha256", {})
        for mode in TARGETS:
            name = f"{mode}.json"
            path = reports / name
            if not path.is_file() or hashes.get(name) != digest_file(path):
                return f"Missing or changed {name}. Run rigel readiness.", False
    return "Passed for the configured inventories and policy.", True


def readiness_status(root: Path) -> str:
    return readiness_result(root)[0]


def readiness(root: Path, check: bool = False) -> int:
    root = root.resolve()
    if check:
        summary, passed = readiness_result(root)
        print(summary)
        return int(not passed)
    reports = state_path(root, "reports", "readiness")
    reports.mkdir(parents=True, exist_ok=True)
    record = reports / "result.json"
    lock = reports / ".lock"
    try:
        lock.mkdir()
    except FileExistsError as error:
        raise ValueError("A dependency readiness check is already running.") from error
    try:
        record.unlink(missing_ok=True)
        config = read_config(root)
        inputs = dependency_inputs(root, config)
        env = {**os.environ, "RIGEL_SCAN_REPORT_DIR": str(reports)}
        checks = {}
        hashes = {}
        for target in TARGETS:
            name = f"{target}.json"
            report = reports / name
            report.unlink(missing_ok=True)
            checks[target] = subprocess.run(("make", target), cwd=root, env=env, check=False).returncode
            if checks[target] == 0:
                try:
                    print(scan_evidence(root, config, reports, name))
                    if config["lockfiles"]:
                        hashes[name] = digest_file(report)
                except (OSError, ValueError, KeyError, TypeError) as error:
                    print(error)
                    checks[target] = 1
        if inputs != dependency_inputs(root, read_config(root)):
            raise ValueError("Dependency inventories or policy changed during the scan. Rerun readiness.")
        write_report(record, {"inputs": inputs, "checks": checks, "scan_sha256": hashes})
    finally:
        lock.rmdir()
    print(readiness_status(root))
    print(f"Dependency readiness evidence: {reports.relative_to(root)}")
    return int(any(checks.values()))
