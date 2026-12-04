"""Check phase records against their current inputs."""

import hashlib
import json
from pathlib import Path

from .artifacts import completed_text, state_path
from .change import approved_fingerprint, one_change
from .verification import digest_file, revision, verification_snapshot, write_report
from .visual import visual_state

STAGES = ("plan", "review", "accept", "handoff")
DOCUMENTS = {
    "plan": ("design.md", "tasks.md"),
    "review": ("verification.md", "review.md"),
    "accept": ("acceptance.md", "baseline.md"),
    "handoff": ("handoff.md",),
}
DECISIONS = {"review.md": "pass", "acceptance.md": "accepted"}


def text_hash(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def publish(path: Path, content: str) -> None:
    if path.exists():
        if path.read_text(encoding="utf-8") != content:
            raise ValueError(f"An accepted specification already differs: {path.name}")
        return
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open("x", encoding="utf-8") as file:
        file.write(content)


def baseline(root: Path, reviewed_digest: str | None, check: bool) -> int:
    source = state_path(root, "onboarding-baseline.md")
    accepted = state_path(root, "specs", "adopted-baseline.md")
    content = completed_text(source)
    digest = text_hash(content)
    if check:
        if not accepted.is_file() or accepted.read_text(encoding="utf-8") != content:
            raise ValueError("The onboarding baseline requires explicit user approval.")
    elif reviewed_digest is not None:
        if digest != reviewed_digest:
            raise ValueError("The onboarding draft changed. Present it again for approval.")
        publish(accepted, content)
    print(f"Onboarding baseline: {digest}")
    return 0


def check_record(root: Path, identifier: str, stage: str, expected: dict) -> bytes:
    path = state_path(root, "changes", identifier, f"{stage}.json")
    if not path.is_file():
        raise ValueError(f"The {stage} checkpoint is missing.")
    recorded = path.read_bytes()
    if json.loads(recorded) != expected:
        raise ValueError(f"The {stage} checkpoint is stale.")
    if stage == "accept":
        target = state_path(root, "specs", "changes", identifier + ".md")
        if not target.is_file() or text_hash(completed_text(target)) != expected["documents"]["baseline.md"]:
            raise ValueError("The accepted specification is missing or changed.")
    return recorded


def phase_inputs(root: Path, identifier: str, stage: str) -> dict:
    change = one_change(root, identifier)

    def inputs_for(current: str) -> dict:
        if current == "plan":
            completed_text(state_path(root, "changes", identifier, "spec.md"))
            visual = state_path(root, "changes", identifier, "ui.md")
            if visual.is_file():
                completed_text(visual)
            inputs = {"approved_spec_sha256": approved_fingerprint(change)}
        elif current == "review":
            _, snapshot = verification_snapshot(root, identifier)
            visuals = state_path(root, "changes", identifier, "implemented-ui")
            if "Persistence: browser-local" in completed_text(change / "spec.md").splitlines():
                storage = state_path(root, "changes", identifier, "implemented-ui", "storage-evidence.json")
                if not storage.is_file():
                    raise ValueError("Record browser storage recovery and concurrent-write tests before review.")
                evidence = json.loads(storage.read_text(encoding="utf-8"))
                for scenario in ("reopen", "malformed", "overlapping_write"):
                    entry = evidence.get(scenario, {})
                    artifact_name = entry.get("artifact", "")
                    artifact = visuals / artifact_name
                    if (entry.get("passed") is not True or not entry.get("command", "").strip()
                            or not artifact_name or artifact.resolve() != artifact
                            or not artifact.is_relative_to(visuals) or not artifact.is_file()):
                        raise ValueError(f"Missing executable browser storage evidence: {scenario}.")
            visual_hashes = {
                file.relative_to(visuals).as_posix(): digest_file(file)
                for file in sorted(visuals.rglob("*")) if file.is_file()
            }
            inputs = {
                "plan_sha256": prior_record("plan"),
                "verification_sha256": hashlib.sha256(snapshot).hexdigest(),
                "implemented_ui_sha256": visual_hashes,
            }
        else:
            previous = "review" if current == "accept" else "accept"
            inputs = {f"{previous}_sha256": prior_record(previous)}

        documents = {}
        for name in DOCUMENTS[current]:
            content = completed_text(state_path(root, "changes", identifier, name))
            if name in DECISIONS:
                required = f"Decision: {DECISIONS[name]}"
                if [line for line in content.splitlines() if line.startswith("Decision:")] != [required]:
                    raise ValueError(f"{name} must record '{required}'.")
            documents[name] = text_hash(content)
        return {"schema": 1, "change": identifier, "stage": current, "inputs": inputs, "documents": documents}

    def prior_record(previous: str) -> str:
        recorded = check_record(root, identifier, previous, inputs_for(previous))
        return hashlib.sha256(recorded).hexdigest()

    return inputs_for(stage)


def checkpoint(root: Path, identifier: str, stage: str, record: bool) -> int:
    expected = phase_inputs(root, identifier, stage)
    path = state_path(root, "changes", identifier, f"{stage}.json")
    if record:
        if stage == "accept":
            source = state_path(root, "changes", identifier, "baseline.md")
            content = completed_text(source)
            if text_hash(content) != expected["documents"]["baseline.md"]:
                raise ValueError("The baseline changed while recording acceptance.")
            publish(state_path(root, "specs", "changes", identifier + ".md"), content)
        write_report(path, expected)
    check_record(root, identifier, stage, expected)
    print(f"Current {stage} checkpoint: {path.relative_to(root.resolve())}")
    return 0


def next_action(root: Path, identifier: str) -> str:
    change = one_change(root, identifier)
    for stage, action in (("approval", "/rgx-spec"), ("plan", "/rgx-plan"),
                          ("verification", "/rgx-verify"), ("review", "/rgx-review"),
                          ("accept", "/rgx-accept"), ("handoff", "/rgx-handoff")):
        try:
            if stage == "approval":
                approved_fingerprint(change)
            elif stage == "verification":
                revision(root.resolve())
                verification_snapshot(root, identifier)
            else:
                check_record(root, identifier, stage, phase_inputs(root, identifier, stage))
        except (OSError, ValueError, KeyError) as error:
            if stage == "approval":
                try:
                    spec = completed_text(change / "spec.md")
                    visual = visual_state(change)
                except (OSError, ValueError):
                    return f"{action} ({error})"
                if visual.get("mode") == "pending":
                    if "Visual impact: none" in spec.splitlines():
                        return f"/rgx-spec {identifier} (record the nonvisual decision)"
                    if visual.get("kind") == "first" or "Visual impact: required" in spec.splitlines():
                        return f"/rgx-ui {identifier} (choose a visual direction)"
                    return f"/rgx-spec {identifier} (record the visual impact)"
            if stage == "review":
                note = change / "review.md"
                if note.is_file() and not note.is_symlink():
                    record, _ = verification_snapshot(root, identifier)
                    lines = note.read_text(encoding="utf-8").splitlines()
                    spec_line = f"Approved specification: {record['approved_spec_sha256']}"
                    if [line for line in lines if line.startswith("Decision:")] == ["Decision: changes-requested"] and (
                        f"Revision: {record['commit']}" in lines and spec_line in lines
                    ):
                        return "/rgx-implement (review requests changes)"
            if stage == "verification":
                if state_path(root, "changes", identifier, "handoff.json").is_file():
                    return f"handoff previously recorded; checkout or reverify its source for a current check ({error})"
                return f"/rgx-implement or {action} ({error})"
            return f"{action} ({error})"
    return "handoff recorded"
