"""Install or update an owned skill set without replacing local edits."""

import hashlib
import json
from pathlib import Path
import tempfile

from .catalog import ROOT
from .verification import write_report


def checksum(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def install_skills(destination: Path, dry_run: bool = False) -> int:
    if dry_run:
        return install(destination.resolve(), True)
    destination = destination.resolve()
    destination.mkdir(parents=True, exist_ok=True)
    lock = destination / ".rigel-install.lock"
    try:
        lock.mkdir()
    except FileExistsError as error:
        raise ValueError(f"A skills install is already in progress: {lock}") from error
    try:
        return install(destination, False)
    finally:
        lock.rmdir()


def install(destination: Path, dry_run: bool) -> int:
    manifest = destination / ".rigel-installed.json"
    if manifest.is_symlink():
        raise ValueError("The installed skill manifest must be a regular file.")
    known = json.loads(manifest.read_text()) if manifest.is_file() else {}
    legacy = json.loads((ROOT / "skills" / "previous-hashes.json").read_text())
    updates = []
    retired = destination / "rgx-change" / "SKILL.md"
    if retired.is_symlink() or retired.parent.is_symlink():
        raise ValueError(f"Skill path uses a symlink: {retired}")
    retired_hash = checksum(retired.read_bytes()) if retired.is_file() else None
    remove_retired = retired_hash is not None and retired_hash in {known.get("rgx-change"), *legacy.get("rgx-change", [])}
    if remove_retired:
        print(f"{'Retire' if dry_run else 'Retiring'} rgx-change; use rgx-spec")
    elif retired_hash:
        print(f"Local retired skill preserved: {retired}. Use rgx-spec for the current workflow.")
    entries = sorted((ROOT / "skills").glob("*/SKILL.md"))
    for source in entries:
        name = source.parent.name
        target = destination / name / "SKILL.md"
        if target.is_symlink() or target.parent.is_symlink():
            raise ValueError(f"Skill path uses a symlink: {target}")
        content = source.read_bytes()
        new = checksum(content)
        old = checksum(target.read_bytes()) if target.exists() else None
        if old is not None and old not in {new, known.get(name), *legacy.get(name, [])}:
            raise ValueError(f"Local skill edits preserved: {target}. Back up this folder or choose another destination.")
        if old != new:
            updates.append((name, target, content))
        known[name] = new
    if dry_run:
        for name, target, _ in updates:
            print(f"{'Update' if target.exists() else 'Install'} {name}")
        print(f"{len(updates) + int(remove_retired)} changes in {destination}")
        return 0
    destination.mkdir(parents=True, exist_ok=True)
    # Back up changed bytes before atomically replacing each file. A retry also
    # accepts files already updated to the current source.
    changed = [item for item in updates if item[1].exists()]
    if remove_retired:
        changed.append(("rgx-change", retired, b""))
    if changed:
        with tempfile.TemporaryDirectory(prefix=".rigel-backup-stage-", dir=destination) as staging:
            backup = Path(staging) / "backup"
            backup.mkdir()
            for name, target, _ in changed:
                (backup / f"{name}.md").write_bytes(target.read_bytes())
            final = destination / (".rigel-backup-" + Path(staging).name.rsplit("-", 1)[-1])
            backup.rename(final)
            print(f"Skill backup: {final}")
    for _, target, content in updates:
        target.parent.mkdir(exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as file:
            temporary = Path(file.name)
            try:
                file.write(content)
                file.close()
                temporary.replace(target)
            finally:
                temporary.unlink(missing_ok=True)
    if remove_retired and retired.is_file() and not retired.is_symlink() and checksum(retired.read_bytes()) == retired_hash:
        retired.unlink()
        known.pop("rgx-change", None)
    write_report(manifest, known)
    print(f"Installed {len(entries)} skills in {destination}")
    return 0
