"""Require a separate visual quality judgment tied to rendered evidence."""

from pathlib import Path
import re
import statistics

from .artifacts import completed_text

MARKER = "design-quality-v1"
BRIEF = "design-direction.md"
PREVIEW_REVIEW = "preview-design-review.json"
DIMENSIONS = ("hierarchy", "layout", "typography", "components", "interaction", "responsive")
SECTIONS = ("Task and layout", "Components and states", "Responsive behavior", "Brand and tokens")


def enabled(scope: Path) -> bool:
    marker = scope / MARKER
    if marker.is_symlink():
        raise ValueError("The design quality marker must be a regular file.")
    return marker.is_file()


def check_direction(scope: Path) -> None:
    content = completed_text(scope / BRIEF)
    points = {}
    current = None
    for line in content.splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
            if current in points:
                raise ValueError(f"Duplicate design direction section: {current}.")
            points[current] = []
        elif current and line.strip() and not line.lstrip().startswith("<!--"):
            points[current].append(line.strip())
    for name in SECTIONS:
        if not points.get(name):
            raise ValueError(f"Complete the {name} section of {BRIEF}.")


def check_scorecard(review: object, evidence: dict[str, set[str]]) -> None:
    if not isinstance(review, dict) or set(review) != {"scores", "findings"}:
        raise ValueError("Record an independent visual scorecard and its findings.")
    scores = review["scores"]
    if not isinstance(scores, dict) or set(scores) != set(DIMENSIONS):
        raise ValueError("Rate every visual dimension: " + ", ".join(DIMENSIONS) + ".")
    ratings = []
    observed = set()
    allowed = set().union(*evidence.values())
    for name, row in scores.items():
        if (not isinstance(row, dict) or set(row) != {"score", "observation", "evidence"}
                or type(row["score"]) not in {int, float}
                or not 1 <= row["score"] <= 5
                or not isinstance(row["observation"], str) or not row["observation"].strip()
                or not isinstance(row["evidence"], list) or not row["evidence"]
                or any(not isinstance(path, str) or path not in allowed for path in row["evidence"])):
            raise ValueError(f"Record a 1–5 score, a specific observation, and actual rendered evidence for {name}.")
        ratings.append(row["score"])
        observed.update(row["evidence"])
    for label, paths in evidence.items():
        if not paths & observed:
            raise ValueError(f"The visual scorecard needs rendered evidence for {label}.")
    findings = review["findings"]
    if not isinstance(findings, list):
        raise ValueError("Record the visual findings as a list.")
    ids = set()
    for finding in findings:
        if (not isinstance(finding, dict) or set(finding) != {"id", "priority", "evidence", "summary", "status", "resolution"}
                or not isinstance(finding["id"], str) or not re.fullmatch(r"DQ-[1-9][0-9]*", finding["id"])
                or finding["id"] in ids or finding["priority"] not in ("P0", "P1", "P2", "P3")
                or not isinstance(finding["evidence"], str) or finding["evidence"] not in allowed
                or finding["status"] not in ("open", "resolved")
                or any(not isinstance(finding[key], str) or not finding[key].strip() for key in ("summary", "resolution"))):
            raise ValueError("Each design finding needs a unique ID, priority, evidence, status and concrete resolution.")
        ids.add(finding["id"])
        if finding["status"] == "open" and finding["priority"] != "P3":
            raise ValueError(f"Resolve visual finding {finding['id']} before proceeding: {finding['summary']}")
    if min(ratings) < 4.5 or statistics.mean(ratings) < 4.7:
        raise ValueError("Visual quality needs rework. Each dimension must reach 4.5/5 and the average 4.7/5.")
