"""Check the real starter inventory before approving a new project roadmap."""

import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from .artifacts import NAME, state_path
from .catalog import ROOT, catalog
from .project import LICENSES, create
from .readiness import dependency_inputs, readiness, readiness_result
from .verification import digest_file, write_report

SPDX_ID = re.compile(r"[A-Za-z0-9.+-]+")


def profile_digest(profile: dict) -> str:
    checksum = hashlib.sha256(json.dumps(profile, sort_keys=True).encode())
    if "{starter}" in profile["generator"]:
        checksum.update((ROOT / "stacks" / profile["id"] / "starter.mjs").read_bytes())
    return checksum.hexdigest()


def scaffold_name(root: Path) -> str:
    return root.name if NAME.fullmatch(root.name) else "rigel-app"


def preflight_dir(root: Path, identifier: str) -> Path:
    return state_path(root, "product", "preflight", *identifier.split("/"))


def install_inventories(root: Path, profile: dict) -> None:
    for name in profile["lockfiles"]:
        lock = root / name
        if lock.is_file():
            continue
        if lock.name == "Cargo.lock":
            command = ("cargo", "generate-lockfile", "--manifest-path", str(lock.with_name("Cargo.toml")))
        elif lock.name == "pnpm-lock.yaml":
            command = ("pnpm", "install", "--lockfile-only", "--ignore-scripts", "--no-frozen-lockfile")
        else:
            raise ValueError(f"No starter inventory generator is configured for {name}.")
        subprocess.run(command, cwd=root, check=True, timeout=600)


def profile_preflight(root: Path, identifier: str, additions: list[str], rationale: str | None) -> int:
    profiles = catalog()
    if identifier not in profiles:
        raise ValueError("Choose a supported profile with rigel profiles.")
    if not state_path(root, "product", "workspace.json").is_file():
        raise ValueError("Run /rgx-init before checking a starter for a new project.")
    if state_path(root, "project.json").is_file():
        raise ValueError("Use rigel readiness for the installed project.")
    if any(not SPDX_ID.fullmatch(item) or item in {"AND", "OR", "WITH", "UNKNOWN"} for item in additions):
        raise ValueError("Supply each permitted SPDX identifier separately. A license expression is not an identifier.")
    if bool(additions) != bool(rationale and rationale.strip()):
        raise ValueError("Include --reason with project-specific license additions.")
    profile = profiles[identifier]
    evidence = preflight_dir(root, identifier)
    evidence.mkdir(parents=True, exist_ok=True)
    lock = evidence / ".lock"
    try:
        lock.mkdir()
    except FileExistsError as error:
        raise ValueError(f"A preflight for {identifier} is already running.") from error
    try:
        record = evidence / "result.json"
        record.unlink(missing_ok=True)
        with tempfile.TemporaryDirectory(prefix="rigel-starter-") as directory:
            generated = Path(directory).resolve() / scaffold_name(root.resolve())
            create(generated, profile)
            config_path = generated / ".rigel/project.json"
            config = json.loads(config_path.read_text(encoding="utf-8"))
            config["allowed_licenses"] = sorted(set(LICENSES) | set(additions))
            write_report(config_path, config)
            install_inventories(generated, profile)
            result = readiness(generated)
            summary, passed = readiness_result(generated)
            scan_reports = generated / ".rigel/reports/readiness"
            reports = {}
            for name in ("licenses.json", "cve.json", "result.json"):
                source = scan_reports / name
                if source.is_file():
                    target = state_path(root, "product", "preflight", *identifier.split("/"), "reports", name)
                    target.parent.mkdir(exist_ok=True)
                    shutil.copyfile(source, target)
                    reports[name] = digest_file(target)
            files = {}
            for name in profile["lockfiles"]:
                target = state_path(root, "product", "preflight", *identifier.split("/"), "inventories", *Path(name).parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(generated / name, target)
                files[name] = digest_file(target)
            write_report(record, {
                "schema": 1, "profile": identifier, "profile_sha256": profile_digest(profile),
                "app_name": generated.name,
                "allowed_licenses": config["allowed_licenses"], "additions": sorted(set(additions)),
                "rationale": rationale, "inventories": files, "reports": reports,
                "inputs": dependency_inputs(generated, config), "passed": result == 0 and passed,
            })
        print(f"Starter preflight for {identifier}: {summary}")
        print(f"Evidence: {evidence.relative_to(root.resolve())}")
        if result:
            if identifier != "web/vanilla" and identifier.startswith("web/"):
                print("If browser standards meet the scope, check the dependency-free web/vanilla starter.")
            print("Review the reported packages with the project owner before approving any policy exception.")
        return result
    finally:
        lock.rmdir()


def copy_approved_inventory(root: Path, generated: Path, profile: dict, starter: dict) -> None:
    config_file = generated / ".rigel/project.json"
    config = json.loads(config_file.read_text(encoding="utf-8"))
    config["allowed_licenses"] = starter["allowed_licenses"]
    write_report(config_file, config)
    evidence = preflight_dir(root, profile["id"])
    for lock, digest in starter["inventories"].items():
        source = evidence / "inventories" / lock
        destination = generated / lock
        if destination.resolve() != destination:
            raise ValueError(f"Starter inventory must be a regular project file: {lock}.")
        if destination.is_file() and digest_file(destination) != digest:
            raise ValueError(f"The generator changed its inventory for {lock}. Recheck the starter.")
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    if dependency_inputs(generated, config) != starter["inputs"]:
        raise ValueError("The starter manifests or inventories changed. Recheck the starter before scaffolding.")


def checked_preflight(root: Path, profile: dict) -> tuple[dict, str]:
    identifier = profile["id"]
    evidence = preflight_dir(root, identifier)
    record = evidence / "result.json"
    if (evidence / ".lock").exists():
        raise ValueError(f"Starter preflight for {identifier} is still running.")
    if not record.is_file():
        raise ValueError(f"Check the starter before approving the roadmap: rigel profile-preflight {identifier}.")
    data = json.loads(record.read_text(encoding="utf-8"))
    if (data.get("schema") != 1 or data.get("profile") != identifier
            or data.get("profile_sha256") != profile_digest(profile)):
        raise ValueError(f"The starter preflight is stale. Run rigel profile-preflight {identifier} again.")
    if data.get("passed") is not True:
        raise ValueError(f"The starter preflight is blocked for {identifier}. Review its findings before choosing the stack.")
    inventories = data.get("inventories", {})
    reports = data.get("reports", {})
    expected_reports = {"result.json", "licenses.json", "cve.json"} if profile["lockfiles"] else {"result.json"}
    if inventories.keys() != set(profile["lockfiles"]) or reports.keys() != expected_reports:
        raise ValueError("The starter preflight evidence is incomplete. Rerun it before approval.")
    for group, files in (("inventories", inventories), ("reports", reports)):
        for name, digest in files.items():
            path = state_path(root, "product", "preflight", *identifier.split("/"), group, *Path(name).parts)
            if not path.is_file() or digest_file(path) != digest:
                raise ValueError(f"The starter preflight evidence changed: {name}. Rerun it before approval.")
    return data, digest_file(record)
