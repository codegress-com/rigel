# Outputs from the live session · Výstupy ze skutečného běhu

[English tutorial](README.md) · [Česká minikniha](cs.md) · [Czech transcript](chat-log.md)

The excerpts below were produced in the new workspace.

Následující ukázky vznikly v novém projektu.

## `.rigel/brief.md`

``````text
## Purpose and people

Pracovníci opravárenské dílny dnes vedou příjem opravovaných věcí na papíře. Potřebují rychle najít, co zákazníci přinesli, komu věc patří a jestli je oprava hotová a věc připravená k vyzvednutí. První užitečný výsledek je jednoduchý přehled přijatých věcí s možností změnit jejich stav.


## Open decisions

* Kdo smí údaje zákazníků zobrazit? Výchozí návrh je pouze pracovníci dílny; je třeba potvrdit.

Conversation language: čeština
``````

## `.rigel/product/detail.md`

``````text
## Users and journeys

Pracovníci opravárenské dílny používají aplikaci u jednoho počítače přímo v dílně. Při převzetí věci založí záznam, zapíšou jméno nebo přezdívku zákazníka, popis věci a případně kontakt. Potom průběžně mění stav, aby z přehledu poznali, co se opravuje a co je připravené k vyzvednutí.

První užitečný výsledek: pracovník během krátké chvíle najde konkrétní věc a pozná její aktuální stav.


## Boundaries

Data jsou určena pouze pro pracovníky dílny. Aplikace se používá lokálně na jednom počítači v dílně; v první verzi nebude mít účty ani přístup zvenku. Záznam obsahuje jméno nebo přezdívku, popis věci, stav a nepovinný kontakt. Cena, termín, platby, automatické zprávy, napojení na jiné systémy a veřejný zákaznický přístup jsou mimo rozsah první verze.

Navržené stavy jsou „přijato“, „opravuje se“, „hotovo“ a „vyzvednuto“. Pracovník musí mít možnost záznam vytvořit, upravit jeho stav a najít ho v přehledu.


## Success and risks

Úspěch poznáme podle toho, že pracovník dokáže bez papírového seznamu založit přijatou věc, zobrazit všechny záznamy, najít věc podle jména nebo popisu a změnit její stav na „hotovo“ nebo „vyzvednuto“.

Je potřeba ošetřit chybějící povinné údaje, omylem uložený prázdný záznam a nejasný stav věci. Zbývající rozhodnutí: později potvrdit, jak dlouho se mají vyzvednuté věci uchovávat a zda je potřeba mazání nebo archivace.

<!-- When core outcomes cross iteration boundaries, record Cross-iteration regression: required and identify those journeys. -->
``````

## `.rigel/product/roadmap.json`

``````text
{
  "profile": "web/vanilla",
  "iterations": [
    {
      "id": "core-repair-flow",
      "title": "Přijetí a dokončení opravy",
      "outcome": "Pracovník založí přijatou věc se jménem nebo přezdívkou, popisem a volitelným kontaktem, najde ji pomocí hledání a označí ji jako hotovou. Přehled přitom zůstane použitelný na počítači i úzké obrazovce a změna se týká jen vybrané věci.",
      "depends_on": []
    }
  ]
}
``````

## `.rigel/changes/core-repair-flow/spec.md`

``````text
## Requirements

- R1 Pracovník může založit věc s povinným jménem nebo přezdívkou a popisem; kontakt je nepovinný. Po uložení se věc zobrazí v přehledu ve stavu „Přijato“.
- R2 Prázdný nebo neúplný formulář se neuloží a u chybějících povinných polí se zobrazí srozumitelné vysvětlení.
- R3 Pracovník může hledat podle jména nebo popisu; při hledání se zobrazí pouze odpovídající věci a při nulovém výsledku vysvětlující zpráva.
- R4 Pracovník může u jedné vybrané věci změnit stav na „Hotovo“; ostatní věci, jejich údaje a stavy zůstanou beze změny.
- R5 Přehled se ukládá pouze lokálně v prohlížeči tohoto počítače a po zavření a znovuotevření aplikace se obnoví.
- R6 Aplikace zůstane použitelná na počítači i úzké obrazovce; stavová změna zobrazí potvrzení dostupné i čtečce obrazovky.


## Acceptance scenarios

- S1 [R1, R5] Pracovník otevře prázdný přehled, vyplní jméno „Petr Malý“, popis „Kávovar DeLonghi“ a uloží věc; zobrazí se jeden záznam ve stavu „Přijato“ a po znovuotevření zůstane.
- S2 [R2] Pracovník odešle prázdný formulář; věc se nevytvoří, formulář zůstane otevřený a u povinných polí se objeví vysvětlení.
- S3 [R3] V přehledu jsou tři různé věci, pracovník zadá „kávovar“; zobrazí se právě odpovídající věc a ostatní se skryjí. Po zadání neexistujícího textu se zobrazí žádný záznam a vysvětlení.
- S4 [R4, R6] Pracovník označí první nalezenou věc jako „Hotovo“; změní se pouze její stav, akce zůstane srozumitelná a potvrzení „Stav změněn“ je dostupné čtečce obrazovky.
- S5 [R5] Pracovník zavře a znovuotevře aplikaci; dříve uložené věci a jejich stavy se obnoví z místního uložení.
- S6 [R5] Místní uložiště obsahuje poškozenou nebo nečitelnou hodnotu; aplikace zobrazí bezpečné vysvětlení a nevymaže bez potvrzení použitelný aktuální seznam.
- S7 [R1, R5] Uložení selže; aplikace oznámí chybu, zachová vyplněné hodnoty ve formuláři a nevytvoří napůl uložený záznam.
- S8 [R4, R5] Stav se mezitím změní v jiném otevřeném kontextu; aplikace změnu odmítne nebo znovu načte aktuální záznam a neprepíše novější stav.


## Visual impact

Visual impact: required

Použije se dříve odložený koncept jako obecný kontext, bez schválení konkrétní varianty. Přijetí vyžaduje ověření skutečné aplikace, ne pouze statického náhledu.

UI targets: desktop, narrow

UI states: initial, empty-form, confirmation, error, outcome, no-results

<!-- For visual work list the agreed proof targets in UI targets: desktop, narrow. Use UI states: initial, confirmation, error, outcome and include only applicable intermediate states. -->
``````

## `.rigel/changes/core-repair-flow/tasks.md`

``````text
# Implementation tasks

- T1 Založit `Makefile`, `server.mjs`, `public/index.html`, `public/app.js`, `public/storage.js` a základní `project.json` pro profil `web/vanilla`; R1, R5, R6, S1, S5. Ověřit `make doctor`, `make install` a `make run`.
- T2 Implementovat lokální datový model a úložiště v `public/storage.js` včetně stabilních ID, validace JSON, atomického zápisu, obnovy po znovuotevření a bezpečného chování při poškození nebo selhání; R1, R2, R5, S1, S2, S5, S6, S7, S8. Ověřit testem `stores and restores repair records locally`.
- T3 Implementovat formulář a seznam v `public/index.html` a `public/app.js`: přidání věci, povinná pole, hledání, nulový výsledek, stav „Přijato“ a změna jedné věci na „Hotovo“; R1–R4, S1–S4. Ověřit testy `rejects an empty repair form`, `filters one repair by search`, `updates only the selected repair`.
- T4 Doplnit přístupné stavy, `role="status"`, `aria-live`, klávesové ovládání, čitelné štítky a responzivní CSS v `public/styles.css`; R6, S4. Ověřit ručně na desktopu i úzkém okně bez vodorovného posunu.
- T5 Přidat `tests/slots.test.mjs`, cílové testy v `Makefile` a stručný `README.md` s lokálním spuštěním a scénáři S1–S8; R1–R6, S1–S8. Spustit `make verify` a ruční kontrolu běžící aplikace.
- T6 Připravit aplikaci k nezávislé kontrole: předat URL, testovací data a checklist hledání, přidání, dokončení, zachování dat, chyb, čtečky a úzkého okna. Zapsat skutečné výsledky bez předpokladu schválení vzhledu.

<!-- Example: - T1 Add rename validation in features/catalog, S2/R1. Run make test and verify an empty name leaves the record unchanged. Remove the example when completing the plan. -->
``````
