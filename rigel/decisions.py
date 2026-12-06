"""Track the choices that must be resolved before approving a specification."""

import json
from pathlib import Path

from .artifacts import NAME

CATEGORIES = {"access", "privacy", "product"}
STATUSES = {"open", "assumed", "confirmed", "not-applicable"}


def applicable_decisions(change: Path) -> list[dict]:
    product = change.parent.parent / "product" / "decisions.json"
    local = change / "decisions.json"
    files = (product, local) if change.parent.name == "changes" else (local,)
    applicable = []
    identifiers = set()
    for path in files:
        if path.resolve() != path:
            raise ValueError(f"Decisions must use a regular workflow file: {path.name}.")
        if not path.is_file():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or data.keys() != {"decisions"} or not isinstance(data["decisions"], list):
            raise ValueError("The decision ledger must contain a decisions array.")
        for item in data["decisions"]:
            required = {"id", "category", "status", "statement"}
            if not isinstance(item, dict) or not required <= item.keys() or item.keys() - required - {"applies_to"}:
                raise ValueError("Every decision requires id, category, status and statement.")
            identifier, category, status, statement = (item[key] for key in ("id", "category", "status", "statement"))
            scope = item.get("applies_to", [])
            if (not isinstance(identifier, str) or not NAME.fullmatch(identifier) or identifier in identifiers
                    or not isinstance(category, str) or category not in CATEGORIES
                    or not isinstance(status, str) or status not in STATUSES
                    or not isinstance(statement, str) or not statement.strip()
                    or not isinstance(scope, list) or any(not isinstance(key, str) or not NAME.fullmatch(key) for key in scope)):
                raise ValueError("Use unique decision slugs, supported categories and states, and a concise statement.")
            identifiers.add(identifier)
            if not scope or change.name in scope:
                applicable.append(item)
    return sorted(applicable, key=lambda item: item["id"])


def require_decisions(change: Path) -> None:
    unresolved = [item["id"] for item in applicable_decisions(change)
                  if item["category"] in {"access", "privacy"} and item["status"] in {"open", "assumed"}]
    if unresolved:
        raise ValueError(f"Resolve and confirm access or privacy decisions before approval: {', '.join(unresolved)}.")
