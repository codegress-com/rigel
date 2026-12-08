"""Validate traceability and capture individual executable scenario results."""

import hashlib
import os
import json
import re
import subprocess
import sys
import tempfile
from collections.abc import Callable, Collection
from pathlib import Path

from .artifacts import NAME, completed_text, state_path
from .catalog import ROOT

MARKER = "coverage-v1"
NAMED_MARKER = "coverage-v2"
SCENARIO = r"S[1-9][0-9]*"
TRACE_MARKER = "requirement-trace-v1"


def requires_trace(scope: Path) -> bool:
    marker = scope / TRACE_MARKER
    if marker.is_symlink():
        raise ValueError("Requirement trace marker must be a regular file.")
    return marker.is_file()


def requires_coverage(change: Path) -> bool:
    return bool(coverage_marker(change))


def coverage_marker(change: Path) -> str | None:
    for name in (NAMED_MARKER, MARKER):
        marker = change / name
        if marker.is_symlink():
            raise ValueError("Coverage must use a regular marker file.")
        if marker.is_file():
            return name
    return None


def named_coverage(change: Path) -> bool:
    return coverage_marker(change) == NAMED_MARKER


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
    if data_impact(specification):
        check_data_risks(specification, cases)
    return cases


def data_impact(specification: str) -> str | None:
    fields = [line.partition(":")[2].strip() for line in specification.splitlines()
              if line.startswith("Data impact:")]
    if not fields:
        return None
    if len(fields) != 1 or fields[0] not in {"none", "write", "update"}:
        raise ValueError("Record one Data impact: none, write or update.")
    return fields[0]


def check_data_risks(specification: str, cases: dict) -> dict:
    impact = data_impact(specification)
    required = {"write": {"invalid-input", "failed-write"}, "update": {"invalid-input", "failed-write", "stale-update"}}
    risks = {}
    for line in specification.splitlines():
        if line.startswith("- Risk "):
            match = re.fullmatch(rf"- Risk ([a-z-]+) ({SCENARIO})", line)
            if not match or match[1] in risks or match[2] not in cases:
                raise ValueError("Map each data risk to an approved scenario, for example '- Risk failed-write S2'.")
            risks[match[1]] = match[2]
    required_risks = required.get(impact, set())
    if set(risks) != required_risks or len(set(risks.values())) != len(risks):
        raise ValueError("Data impact requires a distinct scenario for each listed risk: " +
                         (", ".join(sorted(required_risks)) or "none"))
    return risks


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
    named = named_coverage(path.parent)
    for case, entry in mapping.items():
        if named and (not isinstance(entry, dict) or set(entry) != {"tasks", "test"}):
            raise ValueError(f"Map {case} to tasks and one named framework test.")
        ids = entry["tasks"] if named else entry
        if not isinstance(ids, list) or not ids or any(not isinstance(task, str) or task not in tasks for task in ids):
            raise ValueError(f"Map {case} to one or more valid task IDs.")
        if named:
            validate_test(entry["test"])
    if named and requires_trace(path.parent):
        risk_tests = check_data_risks(completed_text(path.parent / "spec.md"), cases)
        distinct = {tuple(mapping[case]["test"][key] for key in ("runner", "file", "name"))
                    for case in risk_tests.values()}
        if len(distinct) != len(risk_tests):
            raise ValueError("Assign each data risk its own named framework test.")
    return hashlib.sha256(raw).hexdigest()


def validate_test(test: object) -> None:
    if (not isinstance(test, dict) or set(test) != {"runner", "file", "name"}
            or any(not isinstance(value, str) or not value.strip() for value in test.values())):
        raise ValueError("A scenario test requires runner, file and name.")
    runner, filename, name = (test[key] for key in ("runner", "file", "name"))
    path = Path(filename)
    if path.is_absolute() or path.as_posix() != filename or ":" in filename or "\\" in filename or any(part in {"..", ".rigel", ".git"} for part in path.parts) or any(ord(ch) < 32 for ch in filename):
        raise ValueError("Use a project-relative test file.")
    if runner == "node" and path.suffix in {".js", ".cjs", ".mjs", ".ts"} and not any(ord(ch) < 32 for ch in name):
        return
    if runner == "unittest" and path.suffix == ".py" and re.fullmatch(r"[A-Za-z_]\w*\.test\w*", name):
        return
    if (runner == "cargo" and path.parent.name == "tests" and path.suffix == ".rs"
            and re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_-]*", path.stem) and re.fullmatch(r"\w+(?:::\w+)*", name)):
        return
    raise ValueError("Use a Node test, unittest Class.test_method, or Cargo integration test with its exact name.")


JOURNEY_PREFIX = "journey/"


def product_journeys(root: Path) -> dict:
    path = state_path(root, "product", "regression-plan.json")
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not data:
        raise ValueError("Map each cross-iteration journey to its outcome and named test in regression-plan.json.")
    for identifier, item in data.items():
        if (not NAME.fullmatch(identifier) or not isinstance(item, dict) or set(item) != {"outcome", "test"}
                or not isinstance(item["outcome"], str) or not item["outcome"].strip()):
            raise ValueError(f"Invalid cross-iteration journey: {identifier}.")
        validate_test(item["test"])
    return {f"{JOURNEY_PREFIX}{identifier}": item for identifier, item in data.items()}


def planned_test(root: Path, scope: str, case: str) -> dict | None:
    if scope == "_product" and case.startswith(JOURNEY_PREFIX):
        journey = product_journeys(root).get(case)
        if journey:
            return journey["test"]
    change, name = case.split("/") if scope == "_product" else (scope, case)
    directory = state_path(root, "changes", change)
    if not named_coverage(directory):
        return None
    path = state_path(root, "changes", change, "plan-coverage.json")
    test = json.loads(path.read_text(encoding="utf-8"))[name]["test"]
    validate_test(test)
    return test


def test_command(root: Path, test: dict, report: Path) -> list[str]:
    from .verification import git

    filename, name = test["file"], test["name"]
    path = root / filename
    if path.resolve() != path or not path.is_file():
        raise ValueError(f"Commit the planned test file before verification: {filename}.")
    saved = git(root, "rev-parse", "--verify", "HEAD:" + filename)
    if git(root, "hash-object", "--path=" + filename, "--", filename) != saved:
        raise ValueError(f"The planned test differs from its committed revision: {filename}.")
    if test["runner"] == "node":
        pattern = re.sub(r"([.\^$*+?{}\[\]\\|()])", r"\\\1", name)
        return ["node", "--test", f"--test-name-pattern=^{pattern}$",
                f"--test-reporter={(ROOT / 'scripts/test-reporter.mjs').as_uri()}", filename]
    if test["runner"] == "unittest":
        return [sys.executable, "-B", str(Path(__file__).with_name("scenario_python.py")), filename, name, str(report)]
    manifest = path.parent.parent / "Cargo.toml"
    if not manifest.is_file():
        raise ValueError(f"Missing Cargo.toml for integration test {filename}.")
    return ["cargo", "test", "--manifest-path", str(manifest), "--test", path.stem, "--", name, "--exact"]


def test_passed(test: dict, report: Path, log: Path) -> bool:
    if test["runner"] == "cargo":
        lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
        return lines.count("running 1 test") == 1 and lines.count(f"test {test['name']} ... ok") == 1
    if not report.is_file():
        return False
    data = json.loads(report.read_text(encoding="utf-8"))
    return data["tests"].count({"file": test["file"], "name": test["name"]}) == 1


def result_paths(root: Path, scope: str, case: str) -> tuple[Path, Path]:
    directory = ("product",) if scope == "_product" else ("changes", scope)
    parts = (*directory, "scenario-results", *case.split("/"))
    return (state_path(root, *parts[:-1], parts[-1] + ".json"),
            state_path(root, *parts[:-1], parts[-1] + ".log"))


def run_scenario(root: Path, scope: str, case: str, command: list[str], binding: Callable[[], str]) -> int:
    from .verification import digest_file, write_report

    root = root.resolve()
    test = planned_test(root, scope, case)
    if test and command:
        raise ValueError("This scenario uses its planned named test. Run scenario-run without --command.")
    if not test and not command:
        raise ValueError("This existing scenario requires its test executable and arguments after --command.")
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
        with tempfile.TemporaryDirectory(prefix="rigel-scenario-") as directory, log.open("wb") as output:
            report = Path(directory) / "tests.json"
            if test:
                command = test_command(root, test, report)
            environment = {**os.environ, "RIGEL_SCAN_REPORT_DIR": directory, "PYTHONDONTWRITEBYTECODE": "1"}
            result = subprocess.run(command, cwd=root, env=environment, stdout=output,
                                    stderr=subprocess.STDOUT, timeout=300)
            passed = result.returncode == 0 and (not test or test_passed(test, report, log))
        if binding() != before:
            raise ValueError("Verification inputs changed while the scenario was running.")
        evidence = {"receipt": before, "scenario": case, "command": command,
                    "exit_code": result.returncode, "log_sha256": digest_file(log)}
        if test:
            evidence.update(test=test, test_passed=passed)
        write_report(stamp, evidence)
        if test and not passed:
            print("The planned named test did not report a passing result. Open the scenario log for details.")
    finally:
        lock.rmdir()
    print(f"{case}: {'pass' if passed else 'fail'} ({log})")
    return int(not passed)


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
        test = planned_test(root, scope, case)
        if test and (result.get("test") != test or result.get("test_passed") is not True):
            raise ValueError(f"The planned named test did not pass for {case}.")
        results[case] = {"result": hashlib.sha256(raw).hexdigest(), "log": digest}
    return results


def committed_source(root: Path, filename: object) -> None:
    from .verification import git

    if not isinstance(filename, str) or not filename:
        raise ValueError("Review trace locations must name project source files.")
    path = Path(filename)
    if (path.is_absolute() or path.as_posix() != filename or ":" in filename or "\\" in filename
            or any(part in {"..", ".git", ".rigel"} for part in path.parts)
            or any(ord(char) < 32 for char in filename)
            or (root / path).resolve() != root / path or not (root / path).is_file()):
        raise ValueError(f"Review trace needs a regular project source file: {filename}.")
    if git(root, "cat-file", "-t", "HEAD:" + filename) != "blob":
        raise ValueError(f"Review trace needs a committed source file: {filename}.")


def review_trace(root: Path, scope: str, specification: str, traces: object) -> None:
    cases = scenarios(specification)
    requirements = set().union(*cases.values())
    if not isinstance(traces, dict) or set(traces) != requirements:
        raise ValueError("Review trace must map every approved requirement to its source and scenarios.")
    risk_cases = set(check_data_risks(specification, cases).values())
    for identifier, item in traces.items():
        covered = sorted(case for case, ids in cases.items() if identifier in ids)
        if (not isinstance(item, dict) or set(item) != {"entry", "rule", "write", "scenarios", "observation"}
                or item["scenarios"] != covered or not isinstance(item["observation"], str) or not item["observation"].strip()
                or (item["write"] is None and risk_cases.intersection(covered))):
            raise ValueError(f"Trace {identifier} through entry, rule, write boundary and its reviewed scenarios.")
        for role in ("entry", "rule", "write"):
            if role != "write" or item[role] is not None:
                committed_source(root, item[role])
        for case in covered:
            test = planned_test(root, scope, case)
            if not test:
                raise ValueError(f"Trace {identifier} to the named test for {case}.")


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
    if named_coverage(path.parent):
        specification = completed_text(path.parent / "spec.md")
        if data_impact(specification):
            review_trace(root, scope, specification, report.get("requirement_trace"))
        from .design_quality import check_scorecard, enabled
        from .visual import compare_visual_evidence, visual_impact

        spec = specification
        comparisons = report.get("visual")
        compare_visual_evidence(path.parent, spec, comparisons)
        if enabled(path.parent) and visual_impact(spec) == "required":
            captures = {target: {item["implemented"] for item in states.values()}
                        for target, states in comparisons.items()}
            check_scorecard(report.get("visual_quality"), captures)
    for finding in findings:
        if (not isinstance(finding, dict) or not isinstance(finding.get("summary"), str)
                or not finding["summary"].strip() or type(finding.get("blocking")) is not bool):
            raise ValueError("Review findings need a summary and a blocking decision.")
        if finding["blocking"]:
            raise ValueError(f"Independent review is blocked: {finding['summary']}")
    return hashlib.sha256(raw).hexdigest()
