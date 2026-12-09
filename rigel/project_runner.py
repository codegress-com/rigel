"""Run project-owned development tasks through the Makefile."""

from __future__ import annotations

import json
import os
import re
import shlex
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tomllib


PACKAGE_LOCKS = {
    "pnpm-lock.yaml": ("pnpm", "install", "--frozen-lockfile"),
    "package-lock.json": ("npm", "ci"),
    "yarn.lock": ("yarn", "install", "--immutable"),
}


def read_config(root: Path) -> dict:
    return json.loads((root / ".rigel" / "project.json").read_text(encoding="utf-8"))


def execute(root: Path, argv: list[str] | tuple[str, ...]) -> int:
    return subprocess.run(argv, cwd=root, check=False).returncode


NODE_VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
NODE_BUILTIN = re.compile(r"node:[a-z][a-z0-9_]*(?:/[a-z][a-z0-9_]*)*")
NODE_PROBE = """
const missing = process.argv.slice(1).filter(name => {
  try {
    require(name);
    return false;
  } catch {
    return true;
  }
});
process.stdout.write(JSON.stringify({version: process.versions.node, missing}));
"""


def node_runtime_requirements(config: dict) -> dict | None:
    if "node_runtime" not in config:
        return None
    rule = config["node_runtime"]
    if (not isinstance(rule, dict) or not rule or not rule.keys() <= {"minimum_version", "builtins"}
            or "node" not in config["requirements"]):
        raise ValueError("node_runtime requires node in requirements and a minimum_version or builtins.")
    if "minimum_version" in rule:
        minimum = rule["minimum_version"]
        if not isinstance(minimum, str) or not NODE_VERSION.fullmatch(minimum):
            raise ValueError("node_runtime.minimum_version must use major.minor.patch.")
    if "builtins" in rule:
        builtins = rule["builtins"]
        if (not isinstance(builtins, list) or not builtins or any(
                not isinstance(name, str) or not NODE_BUILTIN.fullmatch(name) for name in builtins)
                or len(builtins) != len(set(builtins))):
            raise ValueError("node_runtime.builtins must list distinct node: built-in modules.")
    return rule


def node_runtime_status(config: dict) -> tuple[bool, str] | None:
    rule = node_runtime_requirements(config)
    if rule is None:
        return None
    minimum = rule.get("minimum_version")
    builtins = rule.get("builtins", [])
    required = " and ".join(filter(None, [f"{minimum} or newer" if minimum else "", ", ".join(builtins)]))
    recovery = f"Install or activate a compatible Node.js on PATH (required: {required})."
    node = shutil.which("node")
    if node is None:
        return False, f"Node.js was not found. {recovery}"
    try:
        process = subprocess.run([node, "-e", NODE_PROBE, "--", *builtins], capture_output=True,
                                 text=True, check=True, timeout=10)
        result = json.loads(process.stdout)
        version = NODE_VERSION.fullmatch(result["version"])
        missing = result["missing"]
        if (not version or not isinstance(missing, list)
                or any(name not in builtins for name in missing)):
            raise ValueError("Invalid Node.js probe result.")
    except (OSError, ValueError, TypeError, KeyError, subprocess.SubprocessError):
        return False, f"Could not verify the Node.js version or built-ins. {recovery}"
    actual = version.group()
    problems = []
    if minimum and tuple(map(int, version.groups())) < tuple(map(int, minimum.split("."))):
        problems.append(f"requires at least {minimum}")
    if missing:
        problems.append("missing built-ins: " + ", ".join(missing))
    if problems:
        return False, f"Node.js {actual} ({', '.join(problems)}). {recovery}"
    return True, f"Node.js {actual}" + (f" with {', '.join(builtins)}" if builtins else "")


def doctor(config: dict) -> int:
    requirements = sorted({"git", "make", *config["requirements"], *([] if config.get("dependency_free") else ["osv-scanner"])})
    node = node_runtime_status(config)
    failed = False
    for command in requirements:
        if command == "node" and node is not None:
            ready, label = node
            state = "ready" if ready else "unavailable"
        else:
            ready, label = shutil.which(command) is not None, command
            state = "ready" if ready else "missing"
        print(f"{state}: {label}")
        failed |= not ready
    return int(failed)


def install(root: Path, config: dict) -> int:
    if config.get("generator"):
        for lock in config["lockfiles"]:
            cargo_lock = root / lock
            if cargo_lock.name == "Cargo.lock" and not cargo_lock.is_file():
                manifest = cargo_lock.with_name("Cargo.toml")
                code = execute(root, ("cargo", "generate-lockfile", "--manifest-path", str(manifest)))
                if code:
                    return code
    command = config["commands"].get("install")
    if command:
        return execute(root, command)
    for lock, locked_command in PACKAGE_LOCKS.items():
        if lock in config["lockfiles"] and (root / lock).is_file():
            return execute(root, locked_command)
    if "pnpm-lock.yaml" in config["lockfiles"] and config["generator"]:
        return execute(root, ("pnpm", "install", "--no-frozen-lockfile"))
    raise ValueError("Configure a reproducible install command in .rigel/project.json.")


def report_sources(root: Path, config: dict) -> set[Path]:
    sources = set()
    for entry in config["lockfiles"]:
        path = (root / entry).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            raise ValueError(f"Required dependency inventory is missing or outside the project: {entry}")
        sources.add(path)
    reason = config.get("dependency_free")
    if reason is not None:
        if sources or not isinstance(reason, str) or not reason.strip():
            raise ValueError("dependency_free must give an explicit rationale and cannot coexist with inventories.")
        if any((root / name).is_file() for name in (*PACKAGE_LOCKS, "Cargo.lock", "src-tauri/Cargo.lock", "poetry.lock", "uv.lock")):
            raise ValueError("A dependency inventory exists. Configure its coverage instead of declaring dependency_free.")
        for name in ("requirements.txt", "requirements-dev.txt"):
            file = root / name
            if file.is_file() and any(line.strip() and not line.lstrip().startswith("#") for line in file.read_text().splitlines()):
                raise ValueError(f"{name} declares dependencies. Configure its inventory.")
        for name in ("Cargo.toml", "src-tauri/Cargo.toml", "pyproject.toml"):
            file = root / name
            if file.is_file():
                document = tomllib.loads(file.read_text())
                sections = [document, document.get("project", {}), document.get("workspace", {}), *document.get("target", {}).values()]
                if any(section.get(key) for section in sections for key in
                       ("dependencies", "dev-dependencies", "build-dependencies", "optional-dependencies")):
                    raise ValueError(f"{name} declares dependencies. Configure its inventory.")
        if (root / "package.json").is_file():
            package = json.loads((root / "package.json").read_text(encoding="utf-8"))
            if any(package.get(key) for key in ("dependencies", "devDependencies", "optionalDependencies", "peerDependencies")):
                raise ValueError("package.json declares dependencies. Configure its lockfile.")
    elif not sources:
        raise ValueError("No supported dependency inventory is configured. Configure an inventory or document dependency_free.")

    return sources


def scan(root: Path, config: dict, mode: str) -> int:
    reports = root / ".rigel" / "reports"
    artifacts = Path(os.environ.get("RIGEL_SCAN_REPORT_DIR", reports))
    if reports.resolve() != reports or not artifacts.resolve().is_relative_to(reports):
        raise ValueError("The scan output must remain inside .rigel/reports.")
    artifacts.mkdir(exist_ok=True)
    report = artifacts / f"{mode}.json"
    if report.is_symlink():
        raise ValueError("The report path must be a regular file.")
    report.unlink(missing_ok=True)
    sources = report_sources(root, config)
    if not sources:
        print(f"No third-party dependencies declared: {config['dependency_free']}")
        return 0
    with tempfile.TemporaryDirectory(prefix="rigel-scan-") as directory:
        policy = Path(directory) / "osv-scanner.toml"
        policy.write_text("# Scan defaults are controlled by Rigel.\n", encoding="utf-8")
        args = [
            "osv-scanner", "scan", "source", "--config", str(policy),
            "--format=json", "--all-packages",
        ]
        for path in sorted(sources):
            args.extend(["--lockfile", str(path)])
        if mode == "licenses":
            allowed = config["allowed_licenses"]
            if not allowed or any(
                not isinstance(entry, str) or not entry
                or not all(char.isascii() and (char.isalnum() or char in "-.+") for char in entry)
                for entry in allowed
            ):
                raise ValueError("Configure an explicit SPDX license allowlist in .rigel/project.json.")
            args.append("--licenses=" + ",".join(allowed))
        else:
            args.append("--all-vulns")
        process = subprocess.run(args, cwd=root, capture_output=True, check=False, text=True)
    if process.stderr:
        print(process.stderr.rstrip(), file=sys.stderr)
    if not process.stdout.strip():
        raise ValueError("The scanner produced no structured findings.")
    result = json.loads(process.stdout)
    report.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Scanner report: {report.relative_to(root)} (exit {process.returncode})")
    results = result.get("results", [])
    if mode == "cve":
        for item in results:
            source = item.get("source", {}).get("path", "unknown inventory")
            for record in item.get("packages", []):
                if record.get("vulnerabilities"):
                    package = record["package"]
                    ids = ", ".join(entry["id"] for entry in record["vulnerabilities"])
                    print(f"{source}: {package['name']}@{package['version']} ({ids})")
    if mode == "licenses":
        findings_by_license = {}
        for item in results:
            for record in item.get("packages", []):
                licenses = record.get("licenses") or ["UNKNOWN"]
                findings = record.get("license_violations") or (licenses if "UNKNOWN" in licenses else [])
                package = record.get("package", {})
                label = f"{package.get('name', 'unknown')}@{package.get('version', '?')}"
                for finding in findings:
                    findings_by_license.setdefault(finding, set()).add(label)
        for finding, packages in sorted(findings_by_license.items()):
            examples = ", ".join(sorted(packages)[:3])
            print(f"  {finding}: {len(packages)} package(s), including {examples}")
        if findings_by_license:
            print("Open the license report for all packages and the affected inventories.")
    observed = {
        (root / item["source"]["path"]).resolve()
        for item in results if item.get("source", {}).get("path") and item.get("packages")
    }
    if sources - observed:
        skipped = ", ".join(str(path.relative_to(root)) for path in sorted(sources - observed))
        raise ValueError(f"Scanner did not establish package coverage for: {skipped}")
    if process.returncode:
        return process.returncode
    if mode == "licenses":
        packages = [package for item in results for package in item.get("packages", [])]
        for package in packages:
            if not package.get("licenses") or "UNKNOWN" in package["licenses"]:
                label = package.get("package", {}).get("name", "unknown package")
                raise ValueError(f"License metadata requires review: {label}")
    return 0


TARGET_REPORTS = {target: f"target-{target}.json" for target in ("build", "lint", "docs")}
DOC_ENTRY_POINTS = ("README.md", "docs/development.md", "docs/operations.md")


def report_target(task: str, kind: str, status: int, command: list[str], paths: list[str]) -> None:
    directory = os.environ.get("RIGEL_SCAN_REPORT_DIR")
    if directory:
        path = Path(directory) / TARGET_REPORTS[task]
        path.write_text(json.dumps({
            "target": task, "kind": kind, "exit_code": status, "command": command, "paths": paths,
        }) + "\n", encoding="utf-8")


def command_scope(root: Path, command: list[str]) -> tuple[str, list[str]]:
    args = command
    if len(command) == 3 and command[0] in {"npm", "pnpm", "bun", "yarn"} and command[1] == "run":
        package = root / "package.json"
        if package.is_file():
            script = json.loads(package.read_text(encoding="utf-8")).get("scripts", {}).get(command[2], "")
            try:
                args = shlex.split(script)
            except ValueError:
                return "command", []
    if len(args) == 3 and args[:2] == ["node", "--check"] and not args[2].startswith("-"):
        return "syntax-only", [args[2]]
    return "command", []


def run_task(root: Path, task: str) -> int:
    config = read_config(root)
    if task == "doctor":
        return doctor(config)
    if task == "install":
        return install(root, config)
    if task in {"cve", "licenses"}:
        return scan(root, config, task)
    if task == "docs":
        missing = [path for path in DOC_ENTRY_POINTS
                   if (root / path).resolve() != root / path or not (root / path).is_file()
                   or not (root / path).read_text(encoding="utf-8").strip()]
        if missing:
            raise ValueError(f"Missing documentation: {', '.join(missing)}")
        print("Documentation entry points exist and contain text.")
        report_target(task, "entry-points-only", 0, [], list(DOC_ENTRY_POINTS))
        return 0
    command = config["commands"].get(task)
    if not command:
        raise ValueError(f"Configure the {task} command in .rigel/project.json before verification.")
    if not isinstance(command, list) or not all(isinstance(part, str) and part for part in command):
        raise ValueError(f"Invalid argument list for task: {task}")
    if task == "test" and os.environ.get("RIGEL_SCAN_REPORT_DIR"):
        if command[-2:] == ["run", "test"] and (root / "package.json").is_file():
            script = json.loads((root / "package.json").read_text(encoding="utf-8")).get("scripts", {}).get("test", "")
            args = shlex.split(script)
        else:
            args = command
        reporter = root / ".rigel/tools/test-reporter.mjs"
        if args[:2] == ["node", "--test"] and reporter.is_file() and all(
            part.endswith((".js", ".cjs", ".mjs", ".ts", ".cts", ".mts")) and not part.startswith("-")
            and not any(token in part for token in ("*", "?", "[", "$")) for part in args[2:]
        ):
            return execute(root, ("node", "--test", f"--test-reporter={reporter.as_uri()}", *args[2:]))
    result = execute(root, command)
    if task in TARGET_REPORTS:
        kind, paths = command_scope(root, command)
        report_target(task, kind, result, command, paths)
    return result


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("Supply one project task.")
        raise SystemExit(run_task(Path(__file__).resolve().parents[2], sys.argv[1]))
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Rigel: {error}", file=sys.stderr)
        raise SystemExit(2)
