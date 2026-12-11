[Rigel](../../README.md) · [Dokumentace](README.md) · [English](../en/reference.md)

# Reference Rigelu

| Úkol | Dovednosti |
| --- | --- |
| Připravit projekt | `rgx-init`, `rgx-new`, `rgx-brief`, `rgx-ui`, `rgx-roadmap` |
| Dodat změnu | `rgx-spec`, podle potřeby `rgx-ui`, `rgx-plan`, `rgx-implement`, `rgx-verify`, `rgx-review`, `rgx-accept`, `rgx-archive` |
| Uzavřít produkt | `rgx-regression`, `rgx-handoff` |
| Najít další krok nebo převzít projekt | `rgx-status`, `rgx-onboard` |

| Cesta | Obsah |
| --- | --- |
| `.rigel/brief.md`, `.rigel/product/` | Zadání, plán iterací, společný vzhled a předání |
| `.rigel/changes/<id>/` | Specifikace, plán a review jedné změny |
| `.rigel/reports/` | Výsledky ověření a regrese |
| `.rigel/specs/`, `.rigel/archive/` | Převzaté chování a záznamy archivace |
| `README.md`, `Makefile` a `docs/` aplikace | Návody k aplikaci a příkazy pro vývoj |

Příkaz `rigel --help` v terminálu zobrazí možnosti nainstalované verze. [Úplný postup](../workflow.md), [rozsah ověření](../verification-coverage.md) a [dokumentace vývoje](../development.md) jsou anglicky.

## Výchozí technologie

Popište asistentovi, kde má aplikace běžet a co má umět. Navrhne sadu technologií pro její tvorbu a spuštění. Technické příručky v tabulce jsou v angličtině.

| Cíl | Výchozí možnosti |
| --- | --- |
| Web | [Webové standardy](../../stacks/web/vanilla/guide.md) pro aplikaci v prohlížeči bez serverového kódu nebo [Next.js](../../stacks/web/nextjs/guide.md) pro funkce v prohlížeči i na serveru |
| Mobil | [Expo](../../stacks/mobile/expo/guide.md) pro Android a iOS |
| Desktop | [Tauri](../../stacks/desktop/tauri/guide.md) pro desktopovou aplikaci |
