"""Validate historical acceptance evidence without requiring its commit at HEAD."""

import json
from pathlib import Path

from .artifacts import state_path
from .coverage import TRACE_MARKER, coverage_marker, requires_trace
from .verification import digest_file
from .workflow import text_hash


def retained_evidence(root: Path, identifier: str, commit: str) -> dict:
    entries = {}
    change = ("changes", identifier)
    reports = ("reports", identifier)

    def verify(parts: tuple[str, ...], expected: str | None = None, *, text: bool = False) -> Path:
        path = state_path(root, *parts)
        label = path.relative_to(root.resolve()).as_posix()
        if not path.is_file():
            raise ValueError(f"Archived evidence is missing for {identifier}: {label}. Recover the original evidence.")
        digest = text_hash(path.read_text(encoding="utf-8")) if text else digest_file(path)
        if expected is not None and digest != expected:
            raise ValueError(f"Archived evidence changed for {identifier}: {label}. Recover the original evidence.")
        entries[label] = {"sha256": digest, "format": "text" if text else "bytes"}
        return path

    def receipt(parts: tuple[str, ...], expected: str | None = None) -> dict:
        return json.loads(verify(parts, expected).read_text(encoding="utf-8"))

    def notes(record: dict) -> None:
        for name, digest in record["documents"].items():
            verify((*change, name), digest, text=True)

    acceptance = receipt((*change, "accept.json"))
    notes(acceptance)
    review = receipt((*change, "review.json"), acceptance["inputs"]["review_sha256"])
    notes(review)
    verification = receipt((*reports, "verification.json"), review["inputs"]["verification_sha256"])
    if verification["commit"] != commit or verification.get("passed") is not True:
        raise ValueError(f"The archived verification is not a pass for {identifier} at {commit}.")
    verify((*reports, "verify.log"), verification["log_sha256"])
    for name, digest in verification["scan_sha256"].items():
        verify((*reports, name), digest)
    for name, digest in verification.get("target_sha256", {}).items():
        verify((*reports, name), digest)
    if verification.get("test_sha256"):
        verify((*reports, "tests.json"), verification["test_sha256"])
    plan = receipt((*change, "plan.json"), review["inputs"]["plan_sha256"])
    notes(plan)
    for name, digest in plan["inputs"].get("design_sha256", {}).items():
        verify((*change, *name.split("/")), digest)
    if review["inputs"].get("implementation_sha256"):
        implementation = receipt((*change, "implement.json"), review["inputs"]["implementation_sha256"])
        notes(implementation)
    for name, digest in review["inputs"]["implemented_ui_sha256"].items():
        verify((*change, "implemented-ui", *name.split("/")), digest)
    if plan["inputs"].get("plan_coverage_sha256"):
        verify((*change, "plan-coverage.json"), plan["inputs"]["plan_coverage_sha256"])
    if review["inputs"].get("review_result_sha256"):
        marker = coverage_marker(state_path(root, *change))
        if marker is None:
            raise ValueError(f"Archived coverage marker is missing for {identifier}.")
        verify((*change, marker))
        if requires_trace(state_path(root, *change)):
            verify((*change, TRACE_MARKER))
        verify((*change, "review-result.json"), review["inputs"]["review_result_sha256"])
        for case, digests in review["inputs"]["scenario_results"].items():
            verify((*change, "scenario-results", case + ".json"), digests["result"])
            verify((*change, "scenario-results", case + ".log"), digests["log"])
    verify((*change, "spec.md"), text=True)
    return entries
