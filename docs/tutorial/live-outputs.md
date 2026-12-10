# Outputs from the live session · Výstupy ze skutečného běhu

[Detailed walkthrough](workbook.md)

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

## `.rigel/changes/core-repair-flow/verification.md`

``````text
# Verification scope

Ověřená revize: `31ec86b` (`31ec86b076ff68f1fefe0f9f249c89551f5cbe23`).
Schválená specifikace: `cfee518fdcaf2df253d73630e91b388627f43891cde9b49ef2cd27bdca212611`.
Ověření proběhlo proti této revizi bez změny zdrojů.

## Automated evidence

- `make verify` prošlo. Záznam je v [`verify.log`](../../reports/core-repair-flow/verify.log) a strojový výsledek v [`verification.json`](../../reports/core-repair-flow/verification.json).
- Makefile pokryl 12 testů `tests/slots.test.mjs`, všechny prošly. Build a lint jsou v této konfiguraci syntax-only (`server.mjs`, `public/app.js`); docs kontrola ověřuje přítomnost a neprázdnost `README.md`, `docs/development.md` a `docs/operations.md`.
- `rigel storage-check` prošel všemi pěti případy. Skutečný záznam je v [`storage.log`](implemented-ui/storage.log), metadata a otisk v [`storage-evidence.json`](implemented-ui/storage-evidence.json): obnovení po zavření, poškozený JSON, nemožné datum, souběžný zápis a odmítnutý zápis. Adaptér kontroloval konkrétní `#form-error`, zachování formuláře a seznamu a přítomnost všech souběžně uložených oprav.
- Ověření scénářů S1–S8 prošlo; jednotlivé výsledky jsou v [`scenario-results`](scenario-results/), včetně testovaného názvu, příkazu a výsledku runneru.

## Scenario and platform coverage

| Scénář | Očekávání | Skutečný výsledek | Důkaz |
|---|---|---|---|
| S1 Přijetí a obnovení | Nová věc se uloží a po znovuotevření zůstane | Prošlo | [`S1.json`](scenario-results/S1.json) |
| S2 Prázdný formulář | Povinná pole vysvětlí chybu česky a fokus zůstane u prvního chybného | Prošlo | [`S2.json`](scenario-results/S2.json) |
| S3 Hledání | Zobrazí se jen odpovídající věc, bez výsledku vysvětlení v seznamu | Prošlo | [`S3.json`](scenario-results/S3.json) |
| S4 Dokončení vybrané věci | Změní se pouze vybraný záznam | Prošlo | [`S4.json`](scenario-results/S4.json) |
| S5 Místní uložení | Data zůstanou v browser-local úložišti | Prošlo | [`S5.json`](scenario-results/S5.json), [`storage.log`](implemented-ui/storage.log) |
| S6 Poškozená data | Neplatný JSON nebo datum se odmítne bez přepsání | Prošlo | [`S6.json`](scenario-results/S6.json) |
| S7 Chyba zápisu | Formulář zůstane vyplněný a zobrazí chybu | Prošlo | [`S7.json`](scenario-results/S7.json), `storage.log` |
| S8 Současný stav | Novější stav se nepřepíše starším | Prošlo | [`S8.json`](scenario-results/S8.json) |

### Prohlížeč a obrazovky

Základní zkouška v Chromiu zopakovala dvě uložení za sebou, souběh dvou
otevřených karet, odmítnutí zápisu bez Web Locks a úspěšný pokus po chybě
zápisu. Souběžná karta obnovila seznam bez přepsání rozepsaného formuláře.

Na desktopu i telefonu byly zachyceny všechny požadované stavy: počáteční
seznam, prázdný formulář, potvrzení, prázdné hledání, chyba a výsledek.
Přehled dvojice cílových rozměrů je v [`coverage.json`](implemented-ui/coverage.json);
jednotlivé snímky jsou v [`implemented-ui`](implemented-ui/):

- desktop: `desktop-initial.png`, `desktop-empty-form.png`,
  `desktop-confirmation.png`, `desktop-no-results.png`, `desktop-error.png`,
  `desktop-outcome.png`;
- úzký telefonní viewport: odpovídající šestice `narrow-*.png`.

Přístupnost byla ověřena kontrolou Chromium accessibility tree, včetně českých
rolí a živé oblasti oznámení. Nebyla ověřována poslechem skutečné čtečky.

## Gaps and findings

- V rámci schváleného rozsahu nebyl zjištěn neúspěšný kontrolní scénář.
- Ověření je omezené na Chromium a lokální loopback aplikaci; nebyla provedena
  meziplatformní zkouška jiných prohlížečů ani vzdáleného nasazení.
- Úložiště je konkrétní `localStorage` profilu prohlížeče na tomto počítači.
  Vymazání dat webu znamená ztrátu záznamů, protože první verze nemá zálohu.
- Makefile uvádí u buildu a lintování syntax-only pokrytí a u dokumentace
  entry-points-only pokrytí; nejde o plný bundler, typový nebo statický audit.
- Vizuální náhled nebyl předem schválen jako samostatná varianta; vzhled byl
  posouzen na běžící aplikaci a na uložených desktopových a úzkých snímcích.
``````

## `.rigel/changes/core-repair-flow/review.md`

``````text
# Independent review

Decision: pass

Reviewer: Independent read-only sessions /root/repair_code_review and /root/repair_preview_review
Revision: 31ec86b076ff68f1fefe0f9f249c89551f5cbe23
Approved specification: cfee518fdcaf2df253d73630e91b388627f43891cde9b49ef2cd27bdca212611
Verification receipt: 5f393a0c46a54ec32cb44d2a5d3023a79865e3610cd314f86a4b327dec2ac50d

## Reviewer and inputs

Diff base: the committed revision has no parent in this local checkout; the review therefore inspected the complete committed source tree at the requested revision
- Inputs: `verification.md`, `verification.json`, `verify.log`, all `S1.json`–`S8.json` results and logs, `storage.log`, `storage-evidence.json`, actual source files, applicable `AGENTS.md`, `.rigel/engineering.md`, `.rigel/stack-guide.md`, and all 12 implemented UI captures.
- The independent source review confirmed two-tab convergence, preservation of a second tab's draft, refusal without Web Locks, quota-failure recovery, retry of status completion, and two consecutive saves. The independent visual review found no P0–P2 finding; its scorecard was hierarchy 4.7, layout 4.7, typography 4.8, components 4.7, interaction 4.8 and responsive behavior 4.9.

## Requirement coverage

- R1: `public/index.html` → `public/app.js` → `public/storage.js`; S1 and S7. Required fields, optional contact, local append and visible `Přijato` state were traced through the UI and write boundary.
- R2: `public/index.html` and `public/app.js`; S2. Both required-field explanations and first-invalid focus were checked.
- R3: `public/records.js` → `public/app.js`; S3. The named test uses the same matching function as the browser and the captures show the no-results state inside the list.
- R4: `public/app.js` → `public/storage.js`; S4 and S8. The selected ID is the only status mutation; unrelated records and fields remain unchanged.
- R5: `public/storage.js` → browser `localStorage`; S1, S5, S6 and S7. Storage-check passed reopen, malformed JSON, impossible date, concurrent writes and rejected writes without destructive normalization.
- R6: `public/index.html`, `public/app.js`, `public/styles.css`; S4 plus desktop and narrow captures. The status area is a persistent polite live region and focus remains usable after completion.

Engineering review confirmed native HTML controls, browser modules, loopback-only server behavior, no third-party dependencies, escaped displayed values, validation at the storage boundary, Web Locks around mutations and a storage-event refresh that does not overwrite the open form. The collected Make targets are limited to syntax-only build/lint and entry-points-only docs checks, as recorded in verification.

## Findings

- Earlier adapter-order and idle-notice findings are resolved in the reviewed revision and are not open findings. The current captures show no blank dark notice rectangle.
- No blocking correctness, security, maintainability, accessibility-tree or visual finding remains for the approved local scope.
- No physical device or spoken screen-reader output was used. Accessibility evidence is Chromium accessibility-tree evidence only.
- Review limits remain: Chromium/local loopback coverage, one browser profile and no remote deployment, cross-browser or physical-device validation. `localStorage` deletion remains destructive because this version has no backup. These are recorded limitations, not review failures.
``````

## `.rigel/changes/core-repair-flow/acceptance.md`

``````text
# User acceptance

Decision: accepted

Revision: 31ec86b076ff68f1fefe0f9f249c89551f5cbe23
Presentation: 6a31e7e680704e6765a170aeceee0696175910345677a3ce1f296fd8ebadcc9d
Accepted by: User in conversation on 2026-12-10
Target coverage: Chromium on one local computer, desktop and narrow width

## Reviewed result

The user reviewed the exact committed revision and approved specification. The
user confirmed two consecutive saves, finding Petr and marking him Hotovo,
reopening the application and finding the record, preserving a draft after a
write failure and successfully retrying the save. The user also explicitly
accepted all eight verified scenarios and the desktop and narrow Chromium
results.

Evidence presented: verification receipt
`5f393a0c46a54ec32cb44d2a5d3023a79865e3610cd314f86a4b327dec2ac50d`, independent
review receipt
`7ab0e919dbe5882efb8b20a66196838da38a1438b04fe66f738c62de014e0d8a`, S1–S8,
five browser-storage cases and six implemented states on each target.

## User decision

The user explicitly accepted revision
`31ec86b076ff68f1fefe0f9f249c89551f5cbe23` with specification
`cfee518fdcaf2df253d73630e91b388627f43891cde9b49ef2cd27bdca212611` and
acknowledged the one-computer verification limits.
``````

## `.rigel/archive/core-repair-flow.json`

``````text
{
  "schema": 2,
  "id": "core-repair-flow",
  "revision": "31ec86b076ff68f1fefe0f9f249c89551f5cbe23",
  "documentation": [
    "docs/operations.md"
  ],
  "evidence": {
    ".rigel/changes/core-repair-flow/accept.json": {
      "sha256": "abf5616de1f55708aeb5432573c3e0d9c989283af0472a3a0e7b071455ad9ff0",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/acceptance.md": {
      "sha256": "ad72bd3120868317a7388e4e1c7f0da846402382a595d91d6e0d70fb57152f67",
      "format": "text"
    },
    ".rigel/changes/core-repair-flow/baseline.md": {
      "sha256": "e7125a2a2e6fe16f5d2d9804964b43a74df8d312b98064f474ab47dd72734ae7",
      "format": "text"
    },
    ".rigel/changes/core-repair-flow/review.json": {
      "sha256": "7ab0e919dbe5882efb8b20a66196838da38a1438b04fe66f738c62de014e0d8a",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/verification.md": {
      "sha256": "aa200c15afeb391afd95d8b7e44d54583d5a102419d23fadd9765514a5bb9893",
      "format": "text"
    },
    ".rigel/changes/core-repair-flow/review.md": {
      "sha256": "90e1a5070234d8ab9a5454d3e40296271fe18aee5795519f68332320d4b1772a",
      "format": "text"
    },
    ".rigel/reports/core-repair-flow/verification.json": {
      "sha256": "5f393a0c46a54ec32cb44d2a5d3023a79865e3610cd314f86a4b327dec2ac50d",
      "format": "bytes"
    },
    ".rigel/reports/core-repair-flow/verify.log": {
      "sha256": "9ee2423b1e3f56ea9d70ce97b00c20ceb34fc2a645d7b45f03eb99582d6fe051",
      "format": "bytes"
    },
    ".rigel/reports/core-repair-flow/target-build.json": {
      "sha256": "961e654046053a6739e45749895f971a27aee10fc6c42089eeea09ba270e3e7e",
      "format": "bytes"
    },
    ".rigel/reports/core-repair-flow/target-lint.json": {
      "sha256": "2788ce4d3e7dcf954a2a7519549c840f3d77e3f58dd7ff9f229d32421901aeca",
      "format": "bytes"
    },
    ".rigel/reports/core-repair-flow/target-docs.json": {
      "sha256": "32a36fc00809e2108d9672b542bae0a4024ba2686e6a71a25d6245128c285484",
      "format": "bytes"
    },
    ".rigel/reports/core-repair-flow/tests.json": {
      "sha256": "e29e38c8fcbeff0a281db57f4a3794db46804a985823f50f4ffb9bfc244b0255",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/plan.json": {
      "sha256": "1ffef67127a407af96f6485fb88d54c2560788a44dff0c9feef1c017894525e3",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/design.md": {
      "sha256": "059056ca8477d8191b5ed4cd582095d9d3fc4456c2f8f19ae6a81ec0f07f050d",
      "format": "text"
    },
    ".rigel/changes/core-repair-flow/tasks.md": {
      "sha256": "e538d9b5eca2085c166c85e955eab6dcfbbeedf0399a89575a3547a3bc3d2452",
      "format": "text"
    },
    ".rigel/changes/core-repair-flow/implement.json": {
      "sha256": "8d8105b153e97f3b9541029bec9632040bc1f9878bb1584eaf90c8cff1fd1311",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implementation.md": {
      "sha256": "c864f6a4de11aa022a01af9b7b9ffd4f4de668472f07c35f9f60ac65647f7112",
      "format": "text"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/coverage.json": {
      "sha256": "cbeb7a7ba0f243a5aaf6ac1bf90f08dbed3d79f262bf834f718dcd747dd2bdac",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/desktop-confirmation.png": {
      "sha256": "5028e713b7c9138a60da0c0c628f8156d132c5d6b862f6e38a612e40f71c04ab",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/desktop-empty-form.png": {
      "sha256": "dc59957d65636b6bf0e39f5390f05a1c5b0f6925ac65df9944053f385157ad23",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/desktop-error.png": {
      "sha256": "907dee633480daba23e9b1be01cca42e1e594b34af191444f93930253cc68d42",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/desktop-initial.png": {
      "sha256": "fbf93b4712468804790914363dda44b2863ec2ae2a681b559bd35230587498ee",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/desktop-no-results.png": {
      "sha256": "d96452c7a3b2cdd636b6764215f5805f0fdd0ecbc53dc5b061d2d9d92aea43f7",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/desktop-outcome.png": {
      "sha256": "b878954e55c6225d7501d9eba38fcfe90d3e24bf400d7bf07d3e842f35b1a986",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/narrow-confirmation.png": {
      "sha256": "11eda8ddd46c556263df2450639a2eb92f43276d15aea1f9c81b091bc3719d11",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/narrow-empty-form.png": {
      "sha256": "5b9317cc1821c1013a1311b28c7646fed45b5d2f81c97fec19dd8f9f9e32cce2",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/narrow-error.png": {
      "sha256": "f1486e1a230ec1f927d3a01e6abe9dd2aea161680035d2a43c1c469076a5e596",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/narrow-initial.png": {
      "sha256": "eccb6d2f247451ebedd0b6852978154f47e562a91aeaf9bdccf42068a2d8baea",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/narrow-no-results.png": {
      "sha256": "c5ab0b9044a9c9b38865a5aca258e5e856d12821a34da4128b00d7dcdbca83a6",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/narrow-outcome.png": {
      "sha256": "6af8cb06cd2af74c6a135f39e118bdbca86037f378d28793a6f82086881daba9",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/storage-evidence.json": {
      "sha256": "154e20887d635ac8958b43c996d268aeb19f064d6bdb928e547ac3dcc30cd744",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/implemented-ui/storage.log": {
      "sha256": "7bdbe15fa1888659d348cb4f8618ae4ffa9299ff42091370fe20ab500daff6c3",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/plan-coverage.json": {
      "sha256": "799553b788302e37900dec1cefd3cc16478fa1b77f1f768ea7c852cae458d241",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/coverage-v2": {
      "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/requirement-trace-v1": {
      "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/review-result.json": {
      "sha256": "69fdbd6f0f81e2ead9d6f2e583a09e587758aeaf25fbd43987535f9434150e0e",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S1.json": {
      "sha256": "ecc34175637ecc177bae79be07ff6607249940957315b096e493eb3ae1898251",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S1.log": {
      "sha256": "2ab6353532be1420aff4583592f1a7b9360d1d4585b8c53a95648904e175c238",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S2.json": {
      "sha256": "722d35b8bf4174c6c553b5f171e04cd3722906f3a02e0ca5b20a1bf39eb69471",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S2.log": {
      "sha256": "7d9c25cf74a200ad928c433f4f0a56b982dab584f237c4ad76143c3f65d68e24",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S3.json": {
      "sha256": "e4644a6bed01add2fe3dd68d2803cbb108f785517c5037bd2e9c96e9cf0ad28c",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S3.log": {
      "sha256": "7f8da7e969bdc709df93151204ef03796d9925efaf4ce0686de6e5fd56cb5fd3",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S4.json": {
      "sha256": "4cc9a7423ce92f81cfe1a9033b211505f20707c2e3341288745719bb602a9db9",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S4.log": {
      "sha256": "df2693540ed5aabecb5b69f305a8175739b9f9cb71e675fd31e7bcb26b8702ca",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S5.json": {
      "sha256": "dc4cfd511976076b2ab3c1c1bc6b89a49b83b91eb42744157625314119b19f1b",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S5.log": {
      "sha256": "7a38ecd00ffb044eb84d9b44f36c4a643af5b41757f0b0c15e003566f60c6adb",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S6.json": {
      "sha256": "04a9b1cbf56d960b7e3724db4854d34aa32e2c121bc416b715bfb1f21ac301d5",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S6.log": {
      "sha256": "31056fe7f17298253022a551c706765bf5aefce44d4dff28d845f12b457c646c",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S7.json": {
      "sha256": "95bb38761a0f04c2594a61782fa9af1dd67f1aab98fc3d4478f3245939e470c1",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S7.log": {
      "sha256": "5a6911ef1761afbb53f0f5cab2115597a48141e3a0831c13ff8cc206de793bdf",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S8.json": {
      "sha256": "70b38745b19f8e4dabd6cff8c579751f8e6b479c638acf5ecbf8bdebd54be605",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/scenario-results/S8.log": {
      "sha256": "4ff791367bc359fb11d96b9aaebf8777fe5851a960f9673ccf22044c2312664b",
      "format": "bytes"
    },
    ".rigel/changes/core-repair-flow/spec.md": {
      "sha256": "f7416b997266f1bd550dfadb99c27bfa07b1b42eedc8cced5ab6df2a4a623b4f",
      "format": "text"
    }
  },
  "acceptance": "abf5616de1f55708aeb5432573c3e0d9c989283af0472a3a0e7b071455ad9ff0",
  "baseline": "e7125a2a2e6fe16f5d2d9804964b43a74df8d312b98064f474ab47dd72734ae7"
}
``````

## `.rigel/product/regression.md`

``````text
# Product regression

Regression receipt: f917e52e2531a868629cee1846521b78d8a737d4723622bfd2bc132f13c89c2a
Target coverage: Chromium against the current archived revision 31ec86b076ff68f1fefe0f9f249c89551f5cbe23, local server on 127.0.0.1:4197, desktop and narrow browser widths. No physical device, spoken screen reader, other browser, remote deployment or cross-computer storage was tested.
Decision: pass

## Cross-iteration journeys

The only archived iteration is core-repair-flow. Its exact accepted scope was
rerun with `rigel scenario-run _product core-repair-flow/<scenario>` for every
scenario below. Each command exited 0 and its assertion and log are retained in
`.rigel/product/scenario-results/core-repair-flow/`.

| Scenario | Expected | Actual | Evidence |
|---|---|---|---|
| S1 | A repair is stored and survives reopening | Passed | `S1.json`, `S1.log` |
| S2 | Empty intake is rejected with required-field feedback | Passed | `S2.json`, `S2.log` |
| S3 | Search keeps only the match and explains no results | Passed | `S3.json`, `S3.log` |
| S4 | Only the selected repair becomes Hotovo | Passed | `S4.json`, `S4.log` |
| S5 | Local records and status survive reopening | Passed | `S5.json`, `S5.log` |
| S6 | Malformed local data is rejected safely | Passed | `S6.json`, `S6.log` |
| S7 | A failed write preserves the form and does not create a partial record | Passed | `S7.json`, `S7.log` |
| S8 | A stale update cannot overwrite the newer state | Passed | `S8.json`, `S8.log` |

The product Make verification also passed. Its retained report is
`.rigel/reports/_product/verification.json` and its output is
`.rigel/reports/_product/verify.log`. The configured build and lint checks are
syntax-only and the documentation check is entry-points-only, as reported by
Rigel. Dependency readiness reported no third-party dependencies.
``````

## `.rigel/product/handoff.md`

``````text
# Application handoff

Regression receipt: f917e52e2531a868629cee1846521b78d8a737d4723622bfd2bc132f13c89c2a
Target coverage: Chromium on one local computer, local server at 127.0.0.1:4197, desktop and narrow browser widths. No physical device, spoken screen reader, other browser, remote deployment or cross-computer storage was tested.

## Source and setup

Source revision to receive: 31ec86b076ff68f1fefe0f9f249c89551f5cbe23
Profile: web/vanilla

From the project folder run:

```sh
make doctor
make install
make run
```

Open `http://127.0.0.1:3000` unless the running command reports another local
port. Stop the local server with `Ctrl+C`. The user-facing instructions are in
[README.md](../../README.md) and [docs/operations.md](../../docs/operations.md).

Data stays in browser `localStorage` under `repair-desk.records.v1`, in the
specific browser profile on this computer. There are no accounts, server
database, remote synchronization or external access. Clearing site data or
`localStorage` deletes the records and this version has no backup or recovery.
Writes require Web Locks API support; without it the app refuses the write with
a Czech explanation. A second tab refreshes its list without replacing an open
draft.

## Product scenarios

The only archived iteration is `core-repair-flow`. On this revision, product
regression reran all eight accepted scenarios; every command exited 0:

- S1: add a repair and find it after reopening — passed; evidence in `.rigel/product/scenario-results/core-repair-flow/S1.json` and `.log`
- S2: reject an empty intake with required-field explanations — passed; S2 evidence
- S3: search one matching repair and explain no results — passed; S3 evidence
- S4: mark only the selected repair Hotovo with accessible confirmation — passed; S4 evidence
- S5: retain local records and status after reopening — passed; S5 evidence
- S6: reject malformed local data safely — passed; S6 evidence
- S7: preserve form and list after a failed write — passed; S7 evidence
- S8: prevent a stale update from overwriting newer state — passed; S8 evidence

The product Make verification passed with no third-party dependencies. Its
report is `.rigel/reports/_product/verification.json` and its output is
`.rigel/reports/_product/verify.log`.

## Open limits

- This is a local single-computer application, not a network service.
- Browser profile data is not a backup; clearing browser data is destructive.
- Verification covers Chromium and desktop/narrow widths, not every browser or
  a physical phone.
- Accessibility was checked through Chromium's accessibility tree, not by
  listening to a spoken screen reader.
- Make build and lint evidence are syntax-only, and documentation evidence is
  entry-points-only, as reported by Rigel.
``````

## Final status · Konečný stav

```text
Revision: 31ec86b076ff68f1fefe0f9f249c89551f5cbe23
Handoff: [pilot]/rigel-run/repair-desk/.rigel/product/handoff.md
Presentation: 22c4a671209751c44a71f9cfa5fc6be3ca66070bd29ceb1d915b4945a73414f2
Project: [pilot]/rigel-run/repair-desk
Profile: web/vanilla
Dependency readiness: Passed for the configured inventories and policy.
  core-repair-flow: archived at 31ec86b076ff68f1fefe0f9f249c89551f5cbe23
Revision: 31ec86b076ff68f1fefe0f9f249c89551f5cbe23
Handoff: [pilot]/rigel-run/repair-desk/.rigel/product/handoff.md
Presentation: 22c4a671209751c44a71f9cfa5fc6be3ca66070bd29ceb1d915b4945a73414f2
Product accepted and handed off.
?? .rigel/archive/
?? .rigel/brief.md
?? .rigel/changes/
?? .rigel/product/
?? .rigel/reports/
?? .rigel/specs/
```
