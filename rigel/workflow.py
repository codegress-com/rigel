"""Check phase records against their current inputs."""

import hashlib
import json
from pathlib import Path

from .artifacts import completed_text, product_workspace, state_path
from .change import approved_fingerprint, one_change
from .design_quality import BRIEF, MARKER as DESIGN_MARKER, PREVIEW_REVIEW, enabled as design_quality_enabled
from .coverage import named_coverage, plan_coverage, requires_coverage, review_coverage, scenario_results, scenarios
from .verification import digest_file, revision, verification_snapshot, write_report
from .visual import require_implemented_ui, require_visual_decision, visual_impact, visual_state
from .storage import STORAGE_CASES
from .progress import task_progress

STAGES = ("plan", "implement", "review", "accept", "handoff")
DOCUMENTS = {
    "plan": ("design.md", "tasks.md"),
    "implement": ("implementation.md",),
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


def require_adopted_baseline(root: Path) -> None:
    draft = state_path(root, "onboarding-baseline.md")
    configuration = state_path(root, "project.json")
    adopted = configuration.is_file() and json.loads(configuration.read_text(encoding="utf-8")).get("adopted") is True
    if adopted or draft.is_file() or state_path(root, "onboarding.md").is_file():
        accepted = state_path(root, "specs", "adopted-baseline.md")
        if not draft.is_file() or not accepted.is_file() or draft.read_text(encoding="utf-8") != accepted.read_text(encoding="utf-8"):
            raise ValueError("Finish /rgx-onboard and approve the onboarding baseline first.")


def needs_implementation(root: Path, change: Path) -> bool:
    return product_workspace(root) or requires_coverage(change)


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


def field(content: str, name: str, expected: str | None = None) -> str:
    values = [line.partition(":")[2].strip() for line in content.splitlines() if line.startswith(name + ":")]
    if len(values) > 1:
        raise ValueError(f"{name} must appear once. Remove duplicate fields.")
    if not values or not values[0] or (expected is not None and values[0] != expected):
        suffix = f" with current value '{expected}'" if expected is not None else ""
        raise ValueError(f"Record {name}{suffix}.")
    return values[0]


def review_context(root: Path, identifier: str) -> dict:
    report, raw = verification_snapshot(root, identifier)
    return {
        "Revision": report["commit"],
        "Approved specification": report["approved_spec_sha256"],
        "Verification receipt": hashlib.sha256(raw).hexdigest(),
    }


def needs_visual_acceptance(change: Path) -> bool:
    return design_quality_enabled(change) and visual_impact(completed_text(change / "spec.md")) == "required"


def present_acceptance(root: Path, identifier: str) -> int:
    reviewed = check_record(root, identifier, "review", phase_inputs(root, identifier, "review"))
    context = review_context(root, identifier)
    context["Review receipt"] = hashlib.sha256(reviewed).hexdigest()
    digest = text_hash(json.dumps(context, sort_keys=True))
    write_report(state_path(root, "changes", identifier, "accept-presented.json"), {**context, "Presentation": digest})
    for key, value in context.items():
        print(f"{key}: {value}")
    print(f"Presentation: {digest}")
    print(state_path(root, "changes", identifier, "verification.md"))
    change = one_change(root, identifier)
    if needs_visual_acceptance(change):
        print("Visual decision: explicit user approval required")
        visuals = change / "implemented-ui"
        if named_coverage(change):
            report = json.loads((change / "review-result.json").read_text(encoding="utf-8"))
            for target, states in sorted(report["visual"].items()):
                for state, entry in sorted(states.items()):
                    print(f"Implemented UI ({target}/{state}): {visuals / entry['implemented']}")
        else:
            captures = json.loads((visuals / "coverage.json").read_text(encoding="utf-8"))
            for target, name in sorted(captures.items()):
                print(f"Implemented UI ({target}): {visuals / name}")
    return 0


def phase_inputs(root: Path, identifier: str, stage: str) -> dict:
    change = one_change(root, identifier)

    def inputs_for(current: str) -> dict:
        if current == "plan":
            specification = completed_text(change / "spec.md")
            visual = state_path(root, "changes", identifier, "ui.md")
            if visual.is_file():
                completed_text(visual)
            inputs = {"approved_spec_sha256": approved_fingerprint(change)}
            if design_quality_enabled(change) and visual_state(change).get("mode") == "selected":
                inputs["design_sha256"] = {
                    name: digest_file(change / name)
                    for name in (DESIGN_MARKER, BRIEF, PREVIEW_REVIEW, "ui/rendered/receipt.json")
                }
            if requires_coverage(change):
                inputs["plan_coverage_sha256"] = plan_coverage(
                    root, identifier, scenarios(specification), task_progress(change)
                )
        elif current == "implement":
            commit = revision(root.resolve())
            baseline = state_path(root, "changes", identifier, "start-revision.json")
            if baseline.is_file() and json.loads(baseline.read_text(encoding="utf-8"))["revision"] == commit:
                raise ValueError("Commit the iteration's implementation before recording it.")
            inputs = {"plan_sha256": prior_record("plan"), "revision": commit}
            if needs_implementation(root, change):
                incomplete = [task for task, status in task_progress(change).items() if status != "complete"]
                if incomplete:
                    raise ValueError(f"Complete the planned tasks first: {', '.join(incomplete)}.")
        elif current == "review":
            context = review_context(root, identifier)
            visuals = state_path(root, "changes", identifier, "implemented-ui")
            specification = completed_text(change / "spec.md")
            require_implemented_ui(change, specification)
            if "Persistence: browser-local" in specification.splitlines():
                storage = state_path(root, "changes", identifier, "implemented-ui", "storage-evidence.json")
                if not storage.is_file():
                    raise ValueError("Record browser storage recovery and concurrent-write tests before review.")
                evidence = json.loads(storage.read_text(encoding="utf-8"))
                for scenario in STORAGE_CASES:
                    entry = evidence.get(scenario, {})
                    artifact_name = entry.get("artifact", "")
                    artifact = visuals / artifact_name
                    if (evidence.get("revision") != context["Revision"]
                            or evidence.get("approved_spec_sha256") != context["Approved specification"]
                            or entry.get("passed") is not True
                            or not entry.get("command", "").strip()
                            or not artifact_name or artifact.resolve() != artifact
                            or not artifact.is_relative_to(visuals) or not artifact.is_file()
                            or entry.get("sha256") != digest_file(artifact)):
                        raise ValueError(f"Missing executable browser storage evidence: {scenario}.")
            visual_hashes = {
                file.relative_to(visuals).as_posix(): digest_file(file)
                for file in sorted(visuals.rglob("*")) if file.is_file()
            }
            inputs = {
                "plan_sha256": prior_record("plan"),
                "verification_sha256": context["Verification receipt"],
                "implemented_ui_sha256": visual_hashes,
            }
            if needs_implementation(root, change):
                inputs["implementation_sha256"] = prior_record("implement")
        else:
            previous = "review" if current == "accept" else "accept"
            inputs = {f"{previous}_sha256": prior_record(previous)}

        documents = {}
        for name in DOCUMENTS[current]:
            content = completed_text(state_path(root, "changes", identifier, name))
            if name in DECISIONS:
                field(content, "Decision", DECISIONS[name])
            if name == "review.md":
                for key, value in context.items():
                    field(content, key, value)
                reviewer = field(content, "Reviewer")
                if requires_coverage(change):
                    receipt = context["Verification receipt"]
                    results = scenario_results(root, identifier, scenarios(specification), receipt)
                    inputs["scenario_results"] = results
                    inputs["review_result_sha256"] = review_coverage(root, identifier, reviewer, receipt, results)
            if name == "acceptance.md":
                context = review_context(root, identifier)
                context["Review receipt"] = inputs["review_sha256"]
                digest = text_hash(json.dumps(context, sort_keys=True))
                presentation = state_path(root, "changes", identifier, "accept-presented.json")
                expected = {**context, "Presentation": digest}
                if not presentation.is_file() or json.loads(presentation.read_text(encoding="utf-8")) != expected:
                    raise ValueError("Present the current reviewed revision with rigel present-acceptance before recording.")
                field(content, "Presentation", digest)
                field(content, "Revision", context["Revision"])
                field(content, "Accepted by")
                field(content, "Target coverage")
                inputs["presentation"] = digest
            documents[name] = text_hash(content)
        return {"schema": 1, "change": identifier, "stage": current, "inputs": inputs, "documents": documents}

    def prior_record(previous: str) -> str:
        recorded = check_record(root, identifier, previous, inputs_for(previous))
        return hashlib.sha256(recorded).hexdigest()

    return inputs_for(stage)


def checkpoint(root: Path, identifier: str, stage: str, record: bool) -> int:
    if stage == "handoff" and product_workspace(root):
        raise ValueError("Archive the iteration with /rgx-archive. Hand off the product after /rgx-regression.")
    expected = phase_inputs(root, identifier, stage)
    path = state_path(root, "changes", identifier, f"{stage}.json")
    if record:
        if stage == "accept":
            source = state_path(root, "changes", identifier, "baseline.md")
            if needs_visual_acceptance(source.parent):
                acceptance = completed_text(source.parent / "acceptance.md")
                field(acceptance, "Visual decision", "accepted")
                field(acceptance, "Visual evidence reviewed")
                if text_hash(acceptance) != expected["documents"]["acceptance.md"]:
                    raise ValueError("The user acceptance changed while recording it.")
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
    managed = product_workspace(root)
    for stage, action in (("approval", "/rgx-spec"), ("plan", "/rgx-plan"),
                          ("verification", "/rgx-verify"), ("review", "/rgx-review"),
                          ("accept", "/rgx-accept"), ("handoff", "/rgx-handoff")):
        if stage == "handoff" and managed:
            return f"/rgx-archive {identifier}"
        try:
            if stage == "approval":
                approved_fingerprint(change)
            elif stage == "verification":
                if needs_implementation(root, change):
                    try:
                        check_record(root, identifier, "implement", phase_inputs(root, identifier, "implement"))
                    except (OSError, ValueError, KeyError) as error:
                        return f"/rgx-implement {identifier} ({error})"
                revision(root.resolve())
                _, raw = verification_snapshot(root, identifier)
                completed_text(change / "verification.md")
                if requires_coverage(change):
                    scenario_results(root, identifier, scenarios(completed_text(change / "spec.md")),
                                     hashlib.sha256(raw).hexdigest())
            else:
                check_record(root, identifier, stage, phase_inputs(root, identifier, stage))
        except (OSError, ValueError, KeyError) as error:
            if stage == "approval":
                try:
                    spec = completed_text(change / "spec.md")
                    visual = visual_state(change)
                    impact = visual_impact(spec)
                except (OSError, ValueError):
                    return f"{action} ({error})"
                if impact == "required" or (impact is None and visual.get("kind") == "first"):
                    try:
                        require_visual_decision(change)
                    except (OSError, ValueError, KeyError, TypeError) as visual_error:
                        return f"/rgx-ui {identifier} ({visual_error})"
                if visual.get("mode") == "pending":
                    return f"/rgx-spec {identifier} (record the visual impact)"
            if stage == "review":
                note = change / "review.md"
                if note.is_file() and not note.is_symlink():
                    context = review_context(root, identifier)
                    try:
                        content = completed_text(note)
                        field(content, "Decision", "changes-requested")
                        field(content, "Reviewer")
                        for key, value in context.items():
                            field(content, key, value)
                    except ValueError:
                        pass
                    else:
                        return f"/rgx-implement {identifier} (review requests changes)"
            if stage == "verification":
                if state_path(root, "changes", identifier, "handoff.json").is_file():
                    return f"handoff previously recorded; checkout or reverify its source for a current check ({error})"
                try:
                    revision(root.resolve())
                except ValueError as source_error:
                    return f"/rgx-implement {identifier} ({source_error})"
                return f"{action} {identifier} ({error})"
            return f"{action} ({error})"
    return "handoff recorded"
