"""Manage the structured product and iteration decision ledgers."""

import json
from pathlib import Path

from .artifacts import NAME, state_path

CATEGORIES = ("access", "privacy", "product")
STATUSES = ("open", "assumed", "confirmed", "not-applicable")
ACCESS_MODES = ("local-only", "restricted", "public")


def read_decisions(path: Path) -> list[dict]:
    if path.resolve() != path or path.is_symlink():
        raise ValueError(f"Decisions must use a regular workflow file: {path.name}.")
    if not path.is_file():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.keys() != {"decisions"} or not isinstance(data["decisions"], list):
        raise ValueError("The decision ledger must contain a decisions array.")
    seen = set()
    for item in data["decisions"]:
        validate_decision(item)
        if item["id"] in seen:
            raise ValueError("Use unique decision slugs.")
        seen.add(item["id"])
    return data["decisions"]


def validate_decision(item: object) -> None:
    required = {"id", "category", "status", "statement"}
    if not isinstance(item, dict) or not required <= item.keys() or item.keys() - required - {"applies_to", "intent", "access_mode"}:
        raise ValueError("Every decision requires id, category, status and statement.")
    identifier, category, status, statement = (item[key] for key in ("id", "category", "status", "statement"))
    scope = item.get("applies_to", [])
    intent = item.get("intent", statement)
    if (not isinstance(identifier, str) or not NAME.fullmatch(identifier)
            or category not in CATEGORIES or status not in STATUSES
            or not isinstance(statement, str) or not statement.strip()
            or not isinstance(intent, str) or not intent.strip()
            or not isinstance(scope, list) or any(not isinstance(key, str) or not NAME.fullmatch(key) for key in scope)):
        raise ValueError("Use decision slugs, supported categories and states, and a concise statement.")
    if identifier in {"access-audience", "access-method"} and category != "access":
        raise ValueError("Access audience and method belong to the access category.")
    if "access_mode" in item and (
        identifier != "access-audience" or category != "access" or item["access_mode"] not in ACCESS_MODES
    ):
        raise ValueError("Set the access mode on the access-audience decision.")


def edit_decisions(root: Path, scope: str | None, entry: dict | None) -> int:
    from .verification import write_report

    if scope and not NAME.fullmatch(scope):
        raise ValueError("Use an existing iteration ID.")
    directory = state_path(root, "changes", scope) if scope else state_path(root, "product")
    prerequisite = directory / ("spec.md" if scope else "workspace.json")
    if not prerequisite.is_file():
        raise ValueError("Open the project or iteration before writing decisions.")
    path = directory / "decisions.json"
    if entry is not None:
        validate_decision(entry)
        lock = directory / ".decisions.lock"
        try:
            lock.mkdir()
        except FileExistsError as error:
            raise ValueError("The decision ledger is being updated. Retry shortly.") from error
        try:
            records = {record["id"]: record for record in read_decisions(path)}
            previous = records.get(entry["id"], {})
            if previous.get("category", entry["category"]) != entry["category"]:
                raise ValueError("Keep the category of this decision or use a new ID.")
            if "intent" not in entry and "intent" in previous:
                entry["intent"] = previous["intent"]
            if "access_mode" not in entry and "access_mode" in previous:
                entry["access_mode"] = previous["access_mode"]
            if entry["id"] == "access-audience" and entry["status"] == "confirmed" and not entry.get("access_mode"):
                raise ValueError("Choose local-only, restricted or public with --access-mode when confirming the audience.")
            if "applies_to" not in entry and "applies_to" in previous:
                entry["applies_to"] = previous["applies_to"]
            if entry["category"] in {"access", "privacy"} and not entry.get("intent"):
                raise ValueError("Supply the user's words with --intent for an access or privacy decision.")
            records[entry["id"]] = entry
            if (entry.get("access_mode") == "restricted" and entry["status"] == "confirmed"
                    and "access-method" not in records):
                method = {"id": "access-method", "category": "access", "status": "open",
                          "statement": "Confirm how allowed users prove their identity and receive access.",
                          "intent": entry["intent"]}
                if entry.get("applies_to"):
                    method["applies_to"] = entry["applies_to"]
                records["access-method"] = method
            write_report(path, {"decisions": list(records.values())})
        finally:
            lock.rmdir()
    records = read_decisions(path)
    if scope:
        applicable_decisions(directory)
    print(json.dumps({"decisions": records}, ensure_ascii=False))
    return 0


def applicable_decisions(change: Path) -> list[dict]:
    product = change.parent.parent / "product" / "decisions.json"
    local = change / "decisions.json"
    files = (product, local) if change.parent.name == "changes" else (local,)
    applicable = []
    identifiers = set()
    for path in files:
        for item in read_decisions(path):
            identifier = item["id"]
            if identifier in identifiers:
                raise ValueError("Use unique decision slugs across the project and iteration.")
            identifiers.add(identifier)
            if not item.get("applies_to") or change.name in item["applies_to"]:
                applicable.append(item)
    return sorted(applicable, key=lambda item: item["id"])


def require_decisions(change: Path) -> None:
    decisions = {item["id"]: item for item in applicable_decisions(change)}
    unresolved = {item["id"] for item in decisions.values()
                  if item["category"] in {"access", "privacy"} and item["status"] in {"open", "assumed"}}
    audience = decisions.get("access-audience", {})
    if audience.get("access_mode") == "restricted" and decisions.get("access-method", {}).get("status") != "confirmed":
        unresolved.add("access-method")
    if unresolved:
        raise ValueError(f"Resolve and confirm access or privacy decisions before approval: {', '.join(sorted(unresolved))}.")
