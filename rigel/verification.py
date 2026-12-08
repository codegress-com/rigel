"""Bind a Makefile verification run to committed code and approved inputs."""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from .artifacts import state_path
from .change import approved_fingerprint, one_change
from .coverage import requires_coverage
from .evidence import SCAN_NAMES, TEST_NAME, checked_artifacts, target_evidence
from .project_runner import TARGET_REPORTS

COMMAND = ("make", "verify")
SCAN_OUTPUTS = (*SCAN_NAMES, TEST_NAME, *TARGET_REPORTS.values())
# Workflow records and generated reports can be written without changing the app.
SOURCE_SCOPE = (
    ".",
    ":(top,exclude,glob).rigel/specs/**",
    ":(top,exclude,glob).rigel/changes/**",
    ":(top,exclude,glob).rigel/reports/**",
    ":(top,exclude,glob).rigel/product/**",
    ":(top,exclude,glob).rigel/archive/**",
    ":(top,exclude).rigel/brief.md",
)


def git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ("git", *args), cwd=root, capture_output=True, check=False, text=True,
    )
    if result.returncode:
        raise ValueError(f"Git could not establish the verification revision: {result.stderr.strip()}")
    return result.stdout.strip()


def revision(root: Path) -> str:
    if Path(git(root, "rev-parse", "--show-toplevel")).resolve() != root:
        raise ValueError("Verification must run at the root of the application's Git repository.")
    try:
        commit = git(root, "rev-parse", "--verify", "HEAD")
    except ValueError as error:
        raise ValueError("Create the first local application commit with git add and git commit before verification.") from error
    if git(root, "status", "--porcelain=v1", "--untracked-files=all", "--ignore-submodules=none", "--", *SOURCE_SCOPE):
        raise ValueError("Commit or set aside application changes before verifying a revision.")
    return commit


def report_paths(root: Path, identifier: str) -> tuple[Path, Path, Path]:
    reports = root / ".rigel" / "reports"
    evidence = reports / identifier
    if evidence.resolve() != evidence:
        raise ValueError("Verification reports must use their own project directory.")
    return evidence / "verification.json", evidence / "verify.log", reports / ".verify.lock"


def digest_file(path: Path) -> str:
    if path.is_symlink():
        raise ValueError("Verification artifacts must be regular files.")
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def write_report(destination: Path, data: dict) -> None:
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=destination.parent, delete=False) as file:
        temporary = Path(file.name)
        try:
            file.write(json.dumps(data, indent=2) + "\n")
            file.close()
            temporary.replace(destination)
        finally:
            temporary.unlink(missing_ok=True)


def implementation_binding(root: Path, identifier: str, custom_inputs: bool) -> dict:
    if custom_inputs or not requires_coverage(one_change(root, identifier)):
        return {}
    checkpoint = state_path(root, "changes", identifier, "implement.json")
    if not checkpoint.is_file():
        raise ValueError("Record the implementation checkpoint before verification.")
    return {"implementation_sha256": digest_file(checkpoint)}


def run_verification(root: Path, identifier: str, inputs: Callable[[], str] | None = None) -> int:
    root = root.resolve()
    current_inputs = inputs or (lambda: approved_fingerprint(one_change(root, identifier)))
    commit = revision(root)
    specification = current_inputs()
    implementation = implementation_binding(root, identifier, inputs is not None)
    report, log, lock = report_paths(root, identifier)
    report.parent.mkdir(parents=True, exist_ok=True)
    try:
        lock.mkdir()
    except FileExistsError as error:
        raise ValueError("A verification lock is present. Wait for the active run before retrying.") from error
    try:
        if report.is_file():
            history = report.parent / "history"
            if history.resolve() != history:
                raise ValueError("Verification history must remain inside the report directory.")
            history.mkdir(exist_ok=True)
            archived = Path(tempfile.mkdtemp(prefix="run-", dir=history))
            for artifact in (report, log, *(report.parent / name for name in SCAN_OUTPUTS)):
                if artifact.is_file() and not artifact.is_symlink():
                    shutil.copyfile(artifact, archived / artifact.name)
        config_file = root / ".rigel" / "project.json"
        config = json.loads(config_file.read_text(encoding="utf-8")) if config_file.is_file() else {}
        report.unlink(missing_ok=True)
        log.unlink(missing_ok=True)
        for name in SCAN_OUTPUTS:
            (report.parent / name).unlink(missing_ok=True)
        environment = {**os.environ, "RIGEL_SCAN_REPORT_DIR": str(report.parent)}
        with log.open("xb") as output:
            result = subprocess.run(
                COMMAND, cwd=root, env=environment, stdout=output, stderr=subprocess.STDOUT, check=False,
            )
        try:
            unchanged = (revision(root) == commit and current_inputs() == specification
                         and implementation_binding(root, identifier, inputs is not None) == implementation)
        except ValueError:
            unchanged = False
        exit_code = result.returncode
        problems = None
        targets = {}
        if exit_code == 0 and unchanged:
            try:
                checked_artifacts(root, config, report.parent)
                targets = target_evidence(config, report.parent)
                print_target_coverage(targets)
            except (OSError, ValueError, KeyError, TypeError) as error:
                problems = str(error)
                print(problems)
        passed = exit_code == 0 and unchanged and problems is None
        write_report(report, {
            "schema": 1,
            "change": identifier,
            "commit": commit,
            "approved_spec_sha256": specification,
            **implementation,
            "command": list(COMMAND),
            "exit_code": exit_code,
            "passed": passed,
            "source_unchanged": unchanged,
            "evidence_error": problems,
            "log_sha256": digest_file(log),
            "dependency_policy": {
                "lockfiles": config.get("lockfiles", []),
                "allowed_licenses": config.get("allowed_licenses", []),
            },
            "scan_sha256": {
                name: digest_file(report.parent / name)
                for name in SCAN_NAMES if (report.parent / name).is_file()
            },
            "target_coverage": targets,
            "target_sha256": {
                name: digest_file(report.parent / name)
                for name in TARGET_REPORTS.values() if (report.parent / name).is_file()
            },
            "test_sha256": digest_file(report.parent / TEST_NAME) if (report.parent / TEST_NAME).is_file() else None,
            "recorded_at": datetime.now(timezone.utc).isoformat(),
        })
        print(f"Verification {'passed' if passed else 'failed'}: {report.relative_to(root)}")
        print(f"Makefile output: {log.relative_to(root)}")
        return 0 if passed else 1
    finally:
        lock.rmdir()


def verification_snapshot(root: Path, identifier: str, inputs: Callable[[], str] | None = None) -> tuple[dict, bytes]:
    root = root.resolve()
    current_inputs = inputs or (lambda: approved_fingerprint(one_change(root, identifier)))
    report, log, lock = report_paths(root, identifier)
    if lock.exists():
        raise ValueError("A verification run is still in progress. Check again after it completes.")
    if report.is_symlink() or not report.is_file():
        raise ValueError("No current verification record. Run verification first.")
    recorded = report.read_bytes()
    data = json.loads(recorded)
    if not isinstance(data, dict) or data.get("schema") != 1 or data.get("change") != identifier or data.get("command") != list(COMMAND):
        raise ValueError("The verification record is invalid. Run verification again.")
    if data.get("passed") is not True or data.get("exit_code") != 0 or data.get("source_unchanged") is not True:
        raise ValueError(data.get("evidence_error") or "The last verification did not pass. Review the Makefile output.")
    if data.get("commit") != revision(root) or data.get("approved_spec_sha256") != current_inputs():
        raise ValueError("Verification is stale for this revision or specification. Run verification again.")
    if any(data.get(key) != value for key, value in implementation_binding(root, identifier, inputs is not None).items()):
        raise ValueError("The implementation checkpoint changed. Run verification again.")
    if not log.is_file() or data.get("log_sha256") != digest_file(log):
        raise ValueError("The recorded Makefile output is missing or changed. Run verification again.")
    scans = data.get("scan_sha256", {})
    if not isinstance(scans, dict) or not scans.keys() <= set(SCAN_NAMES):
        raise ValueError("The recorded scan inventory is invalid. Run verification again.")
    config = json.loads((root / ".rigel/project.json").read_text(encoding="utf-8"))
    required = checked_artifacts(root, config, report.parent, quiet=True)
    targets = target_evidence(config, report.parent)
    artifacts = data.get("target_sha256", {})
    expected_targets = {TARGET_REPORTS[target] for target, details in targets.items()
                        if details["kind"] != "unreported"}
    if (not isinstance(artifacts, dict) or set(artifacts) != expected_targets
            or ("target_coverage" in data and data["target_coverage"] != targets)
            or (expected_targets and "target_coverage" not in data)):
        raise ValueError("The recorded build, lint or docs coverage changed. Run verification again.")
    bound = {**scans, **artifacts}
    if data.get("test_sha256") is not None:
        bound[TEST_NAME] = data["test_sha256"]
    if not set(required) <= bound.keys():
        raise ValueError("Required scan or test evidence was not bound to this run.")
    for name, digest in bound.items():
        path = report.parent / name
        if not path.is_file() or digest_file(path) != digest:
            raise ValueError(f"The recorded evidence changed: {name}. Run verification again.")
    if lock.exists() or report.read_bytes() != recorded:
        raise ValueError("The verification run changed. Check again after it completes.")
    return data, recorded


def print_target_coverage(targets: dict) -> None:
    for target, details in targets.items():
        paths = ", ".join(details.get("paths", []))
        print(f"{target} coverage: {details['kind']}" + (f" ({paths})" if paths else ""))


def check_verification(root: Path, identifier: str) -> int:
    data, _ = verification_snapshot(root, identifier)
    print(f"Current verification: {data['commit']} (.rigel/reports/{identifier}/verification.json)")
    print_target_coverage(data.get("target_coverage", {target: {"kind": "unreported"} for target in TARGET_REPORTS}))
    return 0
