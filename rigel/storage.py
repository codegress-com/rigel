"""Run repeatable browser-local persistence checks for a committed app."""

import os
from pathlib import Path
import shlex
import subprocess
from urllib.parse import urlparse

from .artifacts import state_path
from .catalog import ROOT
from .change import approved_fingerprint, one_change
from .verification import digest_file, git, revision, write_report

STORAGE_CASES = ("reopen", "malformed", "impossible_date", "overlapping_write", "write_error")


def run_storage(root: Path, identifier: str, url: str, adapter: Path, kit: Path | None) -> int:
    root = root.resolve()
    target = urlparse(url)
    if target.scheme not in {"http", "https"} or target.hostname not in {"localhost", "127.0.0.1", "::1"} or target.username:
        raise ValueError("Check browser storage against a local application address.")
    commit = revision(root)
    specification = approved_fingerprint(one_change(root, identifier))
    adapter = (root / adapter).resolve()
    if not adapter.is_relative_to(root) or adapter.suffix != ".cjs":
        raise ValueError("Use a committed .cjs scenario adapter inside the application.")
    relative = adapter.relative_to(root).as_posix()
    if relative.startswith(".rigel/") or not adapter.is_file():
        raise ValueError("Put the executable browser adapter in the application's tests.")
    git(root, "ls-files", "--error-unmatch", "--", relative)
    default = Path.home() / ".local/share/rigel-preview/node_modules/playwright"
    kit = (kit or Path(os.environ.get("RIGEL_PLAYWRIGHT", str(default)))).resolve()
    if not (kit / "package.json").is_file():
        raise ValueError("Install the isolated Playwright toolkit. Run rigel preview-guide.")
    evidence = state_path(root, "changes", identifier, "implemented-ui")
    evidence.mkdir(exist_ok=True)
    lock = evidence / ".storage.lock"
    try:
        lock.mkdir()
    except FileExistsError as error:
        raise ValueError("A browser storage check is already running.") from error
    try:
        receipt = state_path(root, "changes", identifier, "implemented-ui", "storage-evidence.json")
        receipt.unlink(missing_ok=True)
        log = state_path(root, "changes", identifier, "implemented-ui", "storage.log")
        command = ("node", str(ROOT / "scripts/check-browser-storage.cjs"), url, str(kit), str(adapter))
        result = subprocess.run(command, cwd=root, capture_output=True, text=True, timeout=120, check=False)
        log.write_text(result.stdout + result.stderr, encoding="utf-8")
        print(f"Storage output: {log}")
        if result.returncode or not all(f"PASS {case}" in result.stdout.splitlines() for case in STORAGE_CASES):
            return 1
        if revision(root) != commit or approved_fingerprint(one_change(root, identifier)) != specification:
            raise ValueError("The tested source or approved scope changed during browser checks.")
        write_report(receipt, {
            "revision": commit,
            "approved_spec_sha256": specification,
            **{case: {"passed": True, "command": shlex.join(command), "artifact": log.name,
                      "sha256": digest_file(log)} for case in STORAGE_CASES},
        })
        return 0
    finally:
        lock.rmdir()
