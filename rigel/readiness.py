"""Check the profile's actual dependency inventory before implementation."""

import json
import os
from pathlib import Path
import subprocess

from .artifacts import state_path
from .project_runner import read_config, report_sources
from .verification import digest_file, write_report


def dependency_inputs(root: Path) -> dict:
    config = read_config(root)
    return {
        "allowed_licenses": config["allowed_licenses"],
        "inventory_sha256": {path.relative_to(root).as_posix(): digest_file(path)
                             for path in sorted(report_sources(root, config))},
    }


def readiness_status(root: Path) -> str:
    record = state_path(root, "reports", "readiness", "result.json")
    if not record.is_file():
        return "Run make install and rigel readiness."
    snapshot = json.loads(record.read_text(encoding="utf-8"))
    try:
        current = dependency_inputs(root.resolve())
    except (OSError, ValueError):
        return "A dependency inventory is missing or unreadable. Run rigel readiness."
    if snapshot.get("inputs") != current:
        return "The dependencies or license policy changed. Run rigel readiness."
    failed = [mode for mode, code in snapshot["checks"].items() if code != 0]
    return "Blocked by " + ", ".join(failed) + "." if failed else "Passed for the configured inventories."


def readiness(root: Path) -> int:
    root = root.resolve()
    reports = state_path(root, "reports", "readiness")
    reports.mkdir(parents=True, exist_ok=True)
    record = reports / "result.json"
    try:
        lock = reports / ".lock"
        lock.mkdir()
    except FileExistsError as error:
        raise ValueError("A dependency readiness check is already running.") from error
    try:
        record.unlink(missing_ok=True)
        try:
            inputs = dependency_inputs(root)
        except ValueError as error:
            raise ValueError(f"{error} Run make install if the inventories have yet to be generated.") from error
        env = {**os.environ, "RIGEL_SCAN_REPORT_DIR": str(reports)}
        checks = {}
        for target in ("cve", "licenses"):
            (reports / f"{target}.json").unlink(missing_ok=True)
            checks[target] = subprocess.run(("make", target), cwd=root, env=env, check=False).returncode
        if inputs != dependency_inputs(root):
            raise ValueError("Dependency inventories or policy changed during the scan. Rerun readiness.")
        write_report(record, {"inputs": inputs, "checks": checks})
        print(readiness_status(root))
        print(f"Dependency readiness evidence: {reports.relative_to(root)}")
        return int(any(checks.values()))
    finally:
        lock.rmdir()
