"""Manage change directories and approved specification inputs."""

import hashlib
from pathlib import Path

from .project import NAME, write_new


def one_change(root: Path, identifier: str) -> Path:
    if not NAME.fullmatch(identifier):
        raise ValueError("Use a lowercase change slug, for example add-export.")
    root = root.resolve()
    path = (root / ".rigel" / "changes" / identifier).resolve()
    if not path.is_relative_to(root) or path.parent != root / ".rigel" / "changes":
        raise ValueError("The change directory must remain inside this project.")
    return path


def add_change(root: Path, identifier: str) -> int:
    path = one_change(root, identifier)
    if not (root / ".rigel").is_dir():
        raise ValueError("Initialize or adopt the project before opening a change.")
    path.mkdir(exist_ok=False, parents=True)
    write_new(path / "spec.md", "# Proposed change\n\n## Requirements\n\n## Acceptance scenarios\n")
    print(path)
    return 0


def fingerprint(path: Path) -> str:
    sources = [path / "spec.md"]
    visual = path / "ui.md"
    if visual.is_file():
        sources.append(visual)
    assets = path / "ui"
    if assets.is_dir():
        sources.extend(sorted(file for file in assets.rglob("*") if file.is_file()))
    checksum = hashlib.sha256()
    for file in sources:
        if not file.resolve().is_relative_to(path) or file.is_symlink():
            raise ValueError("Approval inputs must remain inside the change.")
        checksum.update(file.relative_to(path).as_posix().encode() + b"\0")
        checksum.update(hashlib.sha256(file.read_bytes()).digest())
    return checksum.hexdigest()


def approval(root: Path, identifier: str, approved_digest: str | None, check: bool) -> int:
    path = one_change(root, identifier)
    if check:
        print(f"Approved inputs: {approved_fingerprint(path)}")
        return 0
    digest = fingerprint(path)
    stamp = path / "approved.sha256"
    if stamp.is_symlink():
        raise ValueError("Approval must be a regular file.")
    if approved_digest is None:
        print(digest)
    else:
        if approved_digest != digest:
            raise ValueError("The reviewed inputs changed. Show the current version to the user.")
        stamp.write_text(digest + "\n", encoding="utf-8")
        print(f"Recorded user-approved inputs: {digest}")
    return 0


def approved_fingerprint(path: Path) -> str:
    digest = fingerprint(path)
    stamp = path / "approved.sha256"
    if stamp.is_symlink() or not stamp.is_file() or stamp.read_text(encoding="utf-8").strip() != digest:
        raise ValueError("The current specification and visual references require user approval.")
    return digest
