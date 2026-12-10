"""Validate historical acceptance evidence without requiring its commit at HEAD."""

import json
from pathlib import Path

from .artifacts import state_path
from .blocked import ArchivedEvidenceError
from .coverage import TRACE_MARKER, coverage_marker, requires_trace
from .verification import digest_file
from .workflow import text_hash


def retained_evidence(root: Path, identifier: str, commit: str) -> dict:
    entries = {}
    change = ("changes", identifier)
    reports = ("reports", identifier)

    def verify(parts: tuple[str, ...], expected: str | None = None, *, text: bool = False) -> Path:
        label = "/".join((".rigel", *parts))
        try:
            path = state_path(root, *parts)
            if path.exists() and not path.is_file():
                raise ValueError("Archived evidence must be a regular file.")
            digest = text_hash(path.read_text(encoding="utf-8")) if text else digest_file(path)
        except FileNotFoundError as error:
            raise ArchivedEvidenceError(identifier, label, "missing") from error
        except (OSError, ValueError) as error:
            raise ArchivedEvidenceError(identifier, label, "invalid") from error
        if expected is not None and digest != expected:
            raise ArchivedEvidenceError(identifier, label, "changed")
        entries[label] = {"sha256": digest, "format": "text" if text else "bytes"}
        return path

    def receipt(parts: tuple[str, ...], expected: str | None = None) -> dict:
        path = verify(parts, expected)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("Expected an object.")
            return data
        except (OSError, ValueError) as error:
            raise ArchivedEvidenceError(identifier, path.relative_to(root.resolve()).as_posix(), "invalid") from error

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
