"""Stable workflow blockers with a short message and a manual next action."""

from pathlib import Path


class PhaseBlocked(ValueError):
    def __init__(self, command: str, reason: str, code: str = "prerequisite"):
        super().__init__(f"Finish {command} first. {reason}")
        self.command = command
        self.code = code


CZECH = {
    "initialize": "Nejprve připravte složku pro Rigel.",
    "onboard": "Nejprve schvalte výchozí popis převzatého projektu.",
    "first_brief": "Nejprve doplňte krátký úvodní brief.",
    "detail": "Nejprve doplňte podrobné zadání a vizuální požadavky.",
    "decisions": "Zkontrolujte záznam rozhodnutí v briefu.",
    "direction": "Nejprve vyberte nebo výslovně odložte vizuální návrh.",
    "roadmap": "Nejprve dokončete a schvalte pořadí iterací.",
    "starter": "Nejprve ověřte zvolenou šablonu a její závislosti.",
    "select": "Výběr iterace potřebuje upřesnění.",
    "dependency": "Nejprve uzavřete iterace, na kterých tato práce závisí.",
    "archived": "Tato iterace je uzavřená. Další změnu přidejte do plánu.",
    "scope": "Nejprve otevřete nebo schvalte specifikaci iterace.",
    "plan": "Nejprve dokončete plán iterace.",
    "implementation": "Nejprve dokončete implementaci a uložte ji do revize.",
    "verification": "Nejprve ověřte aktuální revizi a všechny schválené scénáře.",
    "review": "Nejprve dokončete nezávislou revizi aktuální verze.",
    "acceptance": "Nejprve nechte uživatele výslovně akceptovat výsledek.",
    "archive": "Nejprve uzavřete dohodnuté iterace.",
    "regression": "Nejprve ověřte všechny platné scénáře celé aplikace.",
    "prerequisite": "Nejprve dokončete předchozí fázi.",
}


def czech(root: Path) -> bool:
    brief = root / ".rigel/brief.md"
    if not brief.is_file() or brief.is_symlink():
        return False
    try:
        language = next((line.partition(":")[2].strip().casefold() for line in brief.read_text(encoding="utf-8").splitlines()
                         if line.startswith("Conversation language:")), "")
    except (OSError, ValueError):
        return False
    return language in {"cs", "cs-cz", "czech", "čeština", "česky", "český"}


def blocked_result(root: Path, error: Exception, fallback: str) -> dict:
    code = getattr(error, "code", "prerequisite")
    command = getattr(error, "command", fallback)
    return {"status": "blocked", "code": code, "reason": str(error), "next": command,
            "message": CZECH.get(code, CZECH["prerequisite"]) if czech(root) else str(error)}
