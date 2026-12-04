"""Record task progress separately from the approved task document."""

import hashlib
import json
import re
from pathlib import Path

from .change import one_change
from .verification import write_report

STATES = ("pending", "complete", "blocked")


def task_progress(change: Path, task: str | None = None, state: str | None = None) -> dict[str, str]:
    tasks = (change / "tasks.md").read_text(encoding="utf-8")
    ids = re.findall(r"^[ \t]*(?:[-*]|[0-9]+\.)[ \t]+(?:\[[ xX]\][ \t]+)?(T[0-9]+)\b", tasks, re.M)
    if not ids:
        raise ValueError("No task IDs found. Give each planned task an ID such as T1.")
    if len(set(ids)) != len(ids):
        raise ValueError("Task IDs must be unique.")
    digest = hashlib.sha256(tasks.encode("utf-8")).hexdigest()
    path = change / "progress.json"
    if path.is_symlink():
        raise ValueError("Progress must use a regular file.")

    def records() -> dict:
        saved = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        return saved["tasks"] if saved.get("plan_sha256") == digest else {}

    if task is not None:
        if task not in ids or state not in STATES:
            raise ValueError("Supply a current task ID and a valid state.")
        lock = change / ".progress.lock"
        try:
            lock.mkdir()
        except FileExistsError as error:
            raise ValueError("Task progress is being updated. Retry shortly.") from error
        try:
            saved = records()
            saved[task] = state
            write_report(path, {"plan_sha256": digest, "tasks": saved})
        finally:
            lock.rmdir()
    saved = records()
    return {identifier: saved.get(identifier, "pending") for identifier in ids}


def progress(root: Path, identifier: str, task: str | None, state: str | None) -> int:
    for identifier, status in task_progress(one_change(root, identifier), task, state).items():
        print(f"{identifier}: {status}")
    return 0
