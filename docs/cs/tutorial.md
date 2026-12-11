[Rigel](../../README.md) · [Dokumentace](README.md) · [English](../en/tutorial.md)

# Vytvořte seznam článků k přečtení

[Nainstalujte Rigel](install.md), vytvořte prázdnou složku projektu a otevřete ji v asistentovi. V chatu spouštějte vždy jednu dovednost. Příklady používají zápis pro Codex. V Claude Code nahraďte úvodní `$` lomítkem `/`.

1. Spusťte `$rgx-init` a potom `$rgx-new`. Napište „Chci jednoduchou aplikaci v prohlížeči, kde si uložím odkazy na články a najdu je i po dalším otevření.“
2. Přes `$rgx-brief` si ujasněte, kdo seznam používá a co znamená odkaz uložit. Pomocí `$rgx-ui` projděte vzhled a přes `$rgx-roadmap` schvalte pořadí prací a technologický základ.
3. Spusťte `$rgx-spec`. Ověřte v zadání, že platný odkaz zůstane po dalším otevření, a dohodněte reakci na neplatný odkaz. Vyřešte případné rozhodnutí o vzhledu a schvalte předložený rozsah.
4. Samostatně spusťte `$rgx-plan`, `$rgx-implement` a `$rgx-verify`. Otevřete běžící aplikaci na adrese od asistenta. Uložte zkušební článek, obnovte stránku a zkontrolujte, že odkaz zůstal viditelný. Zkuste i neplatný odkaz.
5. Spusťte `$rgx-review` a vyřešte případné blokující nálezy. Pomocí `$rgx-accept` posuďte chování a na vyžádání výslovně schvalte vzhled skutečné aplikace. Potom spusťte `$rgx-archive`.
6. Po archivaci dohodnutých změn spusťte `$rgx-regression` a `$rgx-handoff`. Předání má určit ověřený zdrojový kód a postup spuštění.

Když se postup zastaví, příkaz `$rgx-status` ukáže další krok. [Přehled fází a uložených souborů](reference.md).
