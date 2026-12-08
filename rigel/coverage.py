"""Validate traceability and capture individual executable scenario results."""

import hashlib
import json
import re
import subprocess
from collections.abc import Callable, Collection
from pathlib import Path

from .artifacts import completed_text, state_path

MARKER = "coverage-v1"
SCENARIO = r"S[1-9][0-9]*"


def requires_coverage(change: Path) -> bool:
    marker = change / MARKER
    if marker.is_symlink():
        raise ValueError("Coverage must use a regular marker file.")
    return marker.is_file()


def scenarios(specification: str) -> dict[str, set[str]]:
    requirements = set()
    cases = {}
    for line in specification.splitlines():
        requirement = re.fullmatch(r"- (R[1-9][0-9]*) (\S.*)", line)
        case = re.fullmatch(rf"- ({SCENARIO}) \[(R[1-9][0-9]*(?:, *R[1-9][0-9]*)*)\] (\S.*)", line)
        if requirement:
            identifier = requirement[1]
            if identifier in requirements:
                raise ValueError(f"Duplicate requirement: {identifier}.")
            requirements.add(identifier)
        if case:
            identifier = case[1]
            if identifier in cases:
                raise ValueError(f"Duplicate scenario: {identifier}.")
            cases[identifier] = set(case[2].replace(" ", "").split(","))
        if re.match(r"- [RS][0-9]+\b", line) and not (requirement or case):
            raise ValueError(f"Malformed requirement or scenario: {line}")
    if not requirements or not cases:
        raise ValueError("spec.md needs requirements such as '- R1 ...' and scenarios such as '- S1 [R1] ...'.")
    covered = set().union(*cases.values())
    if covered - requirements:
        raise ValueError("Unknown scenario requirements: " + ", ".join(sorted(covered - requirements)))
    if requirements - covered:
        raise ValueError("Requirements without scenarios: " + ", ".join(sorted(requirements - covered)))
    return cases


def superseded_scenarios(specification: str) -> set[str]:
    return set(re.findall(rf"^- Supersedes ([a-z][a-z0-9-]{{0,62}}/{SCENARIO})$", specification, re.M))


def check_superseded(root: Path, scope: str, specification: str) -> None:
    for case in sorted(superseded_scenarios(specification)):
        previous, identifier = case.split("/")
        old_spec = state_path(root, "changes", previous, "spec.md")
        if (previous == scope or not state_path(root, "archive", previous + ".json").is_file()
                or not requires_coverage(old_spec.parent) or identifier not in scenarios(completed_text(old_spec))):
            raise ValueError(f"Supersede only previously archived scenarios: {case}.")


def plan_coverage(root: Path, scope: str, cases: dict, tasks: dict) -> str:
    path = state_path(root, "changes", scope, "plan-coverage.json")
    if not path.is_file():
        raise ValueError("Record scenario-to-task mappings in plan-coverage.json.")
    raw = path.read_bytes()
    mapping = json.loads(raw)
    if not isinstance(mapping, dict) or set(mapping) != set(cases):
        raise ValueError("plan-coverage.json must map every approved scenario.")
    for case, ids in mapping.items():
        if not isinstance(ids, list) or not ids or any(not isinstance(task, str) or task not in tasks for task in ids):
            raise ValueError(f"Map {case} to one or more valid task IDs.")
    return hashlib.sha256(raw).hexdigest()


def result_paths(root: Path, scope: str, case: str) -> tuple[Path, Path]:
    directory = ("product",) if scope == "_product" else ("changes", scope)
    parts = (*directory, "scenario-results", *case.split("/"))
    return (state_path(root, *parts[:-1], parts[-1] + ".json"),
            state_path(root, *parts[:-1], parts[-1] + ".log"))


def run_scenario(root: Path, scope: str, case: str, command: list[str], binding: Callable[[], str]) -> int:
    from .verification import digest_file, write_report

    if not command:
        raise ValueError("Supply the scenario test executable and arguments after --command.")
    before = binding()
    stamp, log = result_paths(root, scope, case)
    stamp.parent.mkdir(parents=True, exist_ok=True)
    lock = stamp.with_suffix(".lock")
    try:
        lock.mkdir()
    except FileExistsError as error:
        raise ValueError(f"A result for {case} is already being recorded.") from error
    try:
        stamp.unlink(missing_ok=True)
        with log.open("wb") as output:
            result = subprocess.run(command, cwd=root, stdout=output, stderr=subprocess.STDOUT, timeout=300)
        if binding() != before:
            raise ValueError("Verification inputs changed while the scenario was running.")
        write_report(stamp, {"receipt": before, "scenario": case, "command": command,
                             "exit_code": result.returncode, "log_sha256": digest_file(log)})
    finally:
        lock.rmdir()
    print(f"{case}: {'pass' if result.returncode == 0 else 'fail'} ({log})")
    return int(result.returncode != 0)


def scenario_results(root: Path, scope: str, cases: Collection[str], receipt: str) -> dict:
    from .verification import digest_file

    results = {}
    for case in sorted(cases):
        stamp, log = result_paths(root, scope, case)
        if not stamp.is_file() or not log.is_file():
            raise ValueError(f"Run the executable check for {case} before proceeding.")
        raw = stamp.read_bytes()
        result = json.loads(raw)
        digest = digest_file(log)
        if (not isinstance(result, dict) or result.get("receipt") != receipt or result.get("scenario") != case
                or type(result.get("exit_code")) is not int or result["exit_code"] != 0
                or not result.get("command") or result.get("log_sha256") != digest):
            raise ValueError(f"Refresh the passing executable evidence for {case}.")
        results[case] = {"result": hashlib.sha256(raw).hexdigest(), "log": digest}
    return results


def review_coverage(root: Path, scope: str, reviewer: str, receipt: str, results: dict) -> str:
    path = state_path(root, "changes", scope, "review-result.json")
    if not path.is_file():
        raise ValueError("Record the independent review in review-result.json.")
    raw = path.read_bytes()
    report = json.loads(raw)
    if (not isinstance(report, dict) or report.get("reviewer") != reviewer or report.get("verification_receipt") != receipt
            or not isinstance(report.get("review_session"), str) or not report["review_session"].strip()
            or report.get("scenarios") != {case: result["result"] for case, result in results.items()}):
        raise ValueError("The independent review must identify its session and reference every current passing scenario result.")
    checks = report.get("checks")
    if not isinstance(checks, dict) or set(checks) != {"implementation", "engineering_rules", "dependencies"} or any(
        not isinstance(note, str) or not note.strip() for note in checks.values()
    ):
        raise ValueError("Report independent observations on implementation, engineering rules, and dependencies.")
    findings = report.get("findings")
    if not isinstance(findings, list):
        raise ValueError("Record the independent review findings as a list.")
    for finding in findings:
        if (not isinstance(finding, dict) or not isinstance(finding.get("summary"), str)
                or not finding["summary"].strip() or type(finding.get("blocking")) is not bool):
            raise ValueError("Review findings need a summary and a blocking decision.")
        if finding["blocking"]:
            raise ValueError(f"Independent review is blocked: {finding['summary']}")
    return hashlib.sha256(raw).hexdigest()
