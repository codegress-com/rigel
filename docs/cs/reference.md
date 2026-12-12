[Rigel](../../README.md) · [Dokumentace](README.md) · [English](../en/reference.md)

# Reference Rigelu

## Dovednosti v chatu

V Codexu zadejte před název dovednosti `$`, v Claude Code použijte `/`. Ostatní kompatibilní asistenti mají vlastní nabídku dovedností nebo zápis příkazů.

| Dovednost | Účel |
| --- | --- |
| `rgx-init` | Připraví prázdnou složku pro projekt Rigelu. |
| `rgx-new` | Ujasní záměr a sepíše první zadání. |
| `rgx-brief` | Upřesní scénáře, rozsah a kritéria úspěchu. |
| `rgx-ui` | Porovná vizuální směr produktu nebo ukáže návrh konkrétní změny. |
| `rgx-roadmap` | Připraví ke schválení technologie a pořadí použitelných iterací. |
| `rgx-spec` | Zahájí nebo obnoví iteraci a připraví testovatelnou specifikaci ke schválení. |
| `rgx-plan` | Rozdělí schválenou specifikaci na implementační úkoly. |
| `rgx-implement` | Provede úkoly z plánu a připraví revizi kódu pro ověření. |
| `rgx-verify` | Spustí kontroly projektu a spojí výsledky s ověřenou revizí. |
| `rgx-review` | Zadá nezávislou kontrolu implementace a podkladů. |
| `rgx-accept` | Vyžádá si převzetí zkontrolované změny a zveřejní její specifikaci v projektu. |
| `rgx-archive` | Uzavře převzatou iteraci a uchová doklady o výsledku. |
| `rgx-regression` | Ověří aktuální produkt napříč dokončenými iteracemi. |
| `rgx-handoff` | Předloží ověřený produkt ke konečnému převzetí a předá zdrojový kód. |
| `rgx-status` | Ukáže aktuální stav a dostupný další krok. |
| `rgx-onboard` | Prozkoumá existující aplikaci a požádá o schválení výchozího stavu. |

## Soubory projektu

| Cesta | Obsah |
| --- | --- |
| `.rigel/brief.md`, `.rigel/product/` | Zadání, plán iterací, společný vzhled a předání |
| `.rigel/changes/<id>/` | Specifikace, plán a review jedné změny |
| `.rigel/reports/` | Výsledky ověření a regrese |
| `.rigel/specs/`, `.rigel/archive/` | Převzaté chování a záznamy archivace |
| `README.md`, `Makefile` a `docs/` aplikace | Návody k aplikaci a příkazy pro vývoj |

Příkaz `rigel --help` v terminálu zobrazí možnosti nainstalované verze. [Úplný postup](../workflow.md), [rozsah ověření](../verification-coverage.md) a [dokumentace vývoje](../development.md) jsou anglicky.

## Příkazy v terminálu

[Úplný přehled příkazů v terminálu](cli.md)

## Výchozí technologie

Popište asistentovi, kde má aplikace běžet a co má umět. Navrhne sadu technologií pro její tvorbu a spuštění. Technické příručky v tabulce jsou v angličtině.

| Cíl | Výchozí možnosti |
| --- | --- |
| Web | [Webové standardy](../../stacks/web/vanilla/guide.md) pro aplikaci v prohlížeči bez serverového kódu nebo [Next.js](../../stacks/web/nextjs/guide.md) pro funkce v prohlížeči i na serveru |
| Mobil | [Expo](../../stacks/mobile/expo/guide.md) pro Android a iOS |
| Desktop | [Tauri](../../stacks/desktop/tauri/guide.md) pro desktopovou aplikaci |
