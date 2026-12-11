[Rigel](../../README.md) · [English](workbook.md) · [Krátký průvodce](cs.md) · [Přepis](chat-log.md) · [Výpisy z terminálu](terminal-evidence.md) · [Výstupy](live-outputs.md) · [Pilot zkušeben ve dvou iteracích](rehearsal/README.md)

# Rigel v praxi – evidence oprav od prázdné složky po předání

Ve školícím příkladu jsem hrál člověka, který přijímá věci v opravárenské dílně. Do první zprávy jsem napsal jedinou větu. Teprve na dotaz jsem rozhodl, které údaje zapisovat a kdo k nim smí. V knize sledujeme jednu úplnou iteraci **Přijetí a dokončení opravy**, od přijetí kávovaru přes chybu při zápisu až po předání návodu.

Ukázky chatu jsou z českého běhu. Odkazy vedou k jednotlivým turnům v úplném přepisu, včetně pokusů, které neprošly. Výstupy patří původní revizi `31ec86b`. [Pozdější vizuální přepracování](visual-rework-cs.md) je samostatná revize stejné aplikace a má vlastní výsledky.

## Obsah

- **Rozjezd a rozhodnutí** · [1. Instalace](#1-instalace-a-prázdná-složka) · [2. Úvodní a detailní zadání](#2-úvodní-a-detailní-zadání) · [3. Návrh obrazovky](#3-návrh-obrazovky) · [4. Pořadí práce](#4-pořadí-práce)
- **Jedna iterace** · [5. Specifikace](#5-specifikace-a-schválení) · [6. Plán](#6-plán) · [7. Implementace](#7-implementace-a-první-spuštění) · [8. Obsluha a chybové stavy](#8-obsluha-a-chybové-stavy) · [9. Ověření a review](#9-ověření-a-nezávislá-kontrola) · [10. Převzetí a archiv](#10-převzetí-a-archivace)
- **Předání** · [11. Regrese](#11-regrese-celé-aplikace) · [12. Předání](#12-předání-konkrétní-verze) · [Pomůcky](#pomůcky-pro-vlastní-projekt)

## 1. Instalace a prázdná složka

1. Připravte místní terminál a nástroje podle [instalace](../install.md). Pro tuto webovou cestu používejte Node.js 22, Python 3.11 nebo novější, Git a Make. Ve Windows spusťte asistenta i aplikaci ve stejném prostředí WSL. Průvodce obsahuje i instalaci bez npm.
2. **Do terminálu** zadejte `npx --yes @codegress/rigel@latest setup` a následně `rigel contract 2`. Příkaz má potvrdit verzi workflow kontraktu 2. Pilot používal aktuální runner z lokálního zdroje, jak popisují první dvě zprávy.
3. Vytvořte prázdnou složku pro vlastní aplikaci. Otevřete ji v místním asistentovi. **Do chatu** zadejte `$rgx-init` v Codexu nebo zvolte odpovídající dovednost v Claude Code. V celém návodu znamená `$rgx-…` příkaz v chatu. Řádky v terminálu bez úvodního dolaru jsou samostatné příkazy.

V pilotu první krok selhal. Asistent našel starší Rigel a příkaz `contract` neznal. Ověřil jsem správnou instalaci v terminálu, který používá asistent, nastavil cestu a zopakoval inicializaci ve stejné složce. Teprve pak jsem dostal doporučení `$rgx-new`. Když se zaseknete i po úspěšné instalaci, pošlete do chatu přesnou chybu a zeptejte se, který spustitelný soubor našel. [Skutečné spuštění a oprava](chat-log.md#1)

## 2. Úvodní a detailní zadání

Do chatu jsem poslal `$rgx-new` s větou „Vedeme v opravárenské dílně příjem věcí na papíře. Potřebuju mít přehled, co lidé přinesli a jestli už je to k vyzvednutí.“ Asistent navrhl několik možných údajů. Zvolil jsem jméno nebo přezdívku, popis a stav. Kontakt je volitelný. Cenu a termín jsem odložil. Tím vznikl úvodní brief v `.rigel/brief.md`. [První otázka a odpověď](chat-log.md#3)

V `$rgx-brief` následovala otázka, kdo uvidí zákaznické údaje. Vysvětlil jsem, že půjde o jeden počítač v dílně bez účtů a vzdáleného přístupu. Podrobný brief v `.rigel/product/detail.md` zachytil uživatele, jejich cestu, hranice a očekávaný výsledek. Samostatný záznam rozhodnutí uchoval místní přístup. Kdybych řekl, že to mají vidět lidé z domova, změnilo by to samotné zadání a museli bychom vyjasnit přístup, účty a sdílení dat. [Rozhodnutí o přístupu](chat-log.md#5) · [Uložené zadání](live-outputs.md)

![První otázka o tom, které údaje zapisovat](images/live-chat.webp)

**Vaše kontrola.** Přečtěte si souhrn, obzvlášť věci, které jste výslovně odložili. Zeptejte se, co bude ve verzi jedna člověk dělat od začátku do konce. Na zkoušku použijte smyšlené údaje.

## 3. Návrh obrazovky

Přes `$rgx-ui` jsem vysvětlil, že obsluha potřebuje vidět seznam a stav každé věci na první pohled a že nemám vlastní značku. Rigel připravil směr, tři varianty a plán ověření. První běh se zastavil u chybějících PNG snímků referencí. Dodal jsem čtyři snímky skutečných rozhraní a v běžném terminálu spustil příkaz z odpovědi. Prostředí asistenta nemohlo otevřít místní port. [Zadání návrhu](chat-log.md#7) · [Referenční snímky a postup](chat-log.md#8)

| Co vzniklo | Co se skutečně stalo | Další krok |
| --- | --- | --- |
| První plán vykreslení | Chyba `Unexpected text: [data-item=first]` | Poslal jsem výstup příkazu. |
| Opravený selektor | Našel tři položky místo konkrétního záznamu. | Popsal jsem, že se smí změnit jen první záznam. |
| Příkaz s kliknutím | Tlačítko **Hotovo** nic nezměnilo a potvrzení nepřišlo. | Vyzkoušel jsem totéž přímo v náhledu. |
| Tři vykreslené varianty | Příkaz vytiskl `Verified captures` a `Visual receipt`. Třetí varianta byla čitelnější. | Prošel jsem používání a nechal provést nezávislou zkoušku. |
| Oprava po review | Hledání neomezilo seznam, na mobilu zůstala virtuální šířka 980 px a výběr jedné položky znovu selhal. | Náhled jsem výslovně odložil. Žádnou variantu jsem nepřijal. |

V chatu je vidět rozdíl mezi výsledkem vykreslovače a hodnocením použitelnosti. I při existenci snímků hledání nefungovalo, stejná oprava šla dokončit opakovaně a jeden návrh skrýval kontakt. Důkaz o vykreslení odpovídá jen tomu, co kontroloval jeho plán. Před výběrem srovnejte stejnou úlohu v každé variantě. U přehledu oprav otevřete jednu položku, změňte jen její stav, zkuste nulový výsledek hledání a zkontrolujte skutečnou mobilní šířku. [Pokusy o opravu](chat-log.md#9) · [Výslovný odklad](chat-log.md#16)

![Třetí pracovní varianta z pilotu. Zůstala neschválená.](images/live-concept.webp)

## 4. Pořadí práce

V `$rgx-roadmap` jsem požádal o možnost přijmout věc, najít ji a označit ji jako hotovou v jednom souvislém použití. Asistent navrhl iteraci `core-repair-flow` a jednoduchý webový profil `web/vanilla`. Profil používá pro webové rozhraní HTML, CSS a JavaScript a pro místní server Node.js. Rigel zkontroloval profil a poté jsem výslovně přijal pořadí a rozsah. Záznam `.rigel/product/roadmap.json` obsahoval ID, název, výsledek a žádnou předchozí závislost. [Návrh](chat-log.md#17) · [Schválení](chat-log.md#18) · [Roadmapa](live-outputs.md)

Pokud máte víc iterací, ptejte se, co se po každé z nich dá samostatně vyzkoušet. Vlastní účty, práce z více zařízení nebo export oprav by v tomto příkladu změnily rozsah. Rozumné další kolo může mít vlastní uživatelský výsledek, nikoli jen seznam interních prací. Ve chvíli, kdy nevíte, co spustit, požádejte o `$rgx-status`. Při práci s více otevřenými kroky použijte ID ze stavu.

## 5. Specifikace a schválení

Při `$rgx-spec` přišla nová otázka: „Mají přijaté věci zůstat uložené i po zavření a znovuotevření aplikace?“ Z místního provozu to automaticky neplyne. Odpověděl jsem, že ano. Přidal jsem očekávání pro prázdný formulář a přesné hledání. Asistent doplnil i selhání zápisu a souběh otevřených karet. Potom jsem musel provést samostatné vizuální rozhodnutí pro toto kolo přes `$rgx-ui core-repair-flow`. Znovu jsem odložil koncept a vyjmenoval stavy, které chci později vidět. [Otázka k datům](chat-log.md#19) · [Rozhodnutí o náhledu](chat-log.md#21)

Při návratu k `$rgx-spec` Rigel předložil aktualizovanou specifikaci a její otisk. Potvrdil jsem přesně verzi s otiskem začínajícím `cfee518`. Otisk je krátká pomůcka k poznání konkrétní verze. Když se požadavek změní, asistent má ukázat nové znění a nový otisk. Pro tuto specifikaci vzniklo šest požadavků R1–R6 a osm scénářů S1–S8. [Předložení a potvrzení](chat-log.md#22) · [Přesné znění](live-outputs.md)

| Scénář | Co udělám | Co čekám |
| --- | --- | --- |
| S1 Přijetí | Vyplním Petra Malého a kávovar, zavřu a znovu otevřu. | Přesně jedna věc ve stavu **Přijato**. |
| S2 Prázdný formulář | Kliknu na **Uložit věc** bez vyplnění. | Nic nepřibude, obě povinná pole mají zprávu a první je aktivní. |
| S3 Hledání | Zadám „kávovar“, pak náhodný text. | Právě jedna shoda, pak žádná položka a srozumitelná zpráva. |
| S4 Dokončení | Dokončím kávovar vedle šicího stroje. | Jen kávovar je **Hotovo**, zazní nebo se zobrazí potvrzení stavu. |
| S5 Místní uložení | Zavřu a znovu otevřu stejný profil prohlížeče. | Seznam i stavy zůstanou v tomto profilu. |
| S6 Poškozená data | Asistent připraví poškozený testovací záznam. | Aplikace jej odmítne a nepřepíše data bez mého vědomí. |
| S7 Selhání zápisu | Asistent v prohlížeči vyvolá zkušební chybu uložení. | Formulář zůstane vyplněný a v seznamu nepřibude nedokončený zápis. |
| S8 Souběh | V jedné ze dvou karet změním stav. | Starší pohled nesmí přepsat novější stav. |

## 6. Plán

Spustil jsem `$rgx-plan core-repair-flow` a zeptal se, jak budeme vědět, že se aplikace opravdu chová podle zadání. Vznikl návrh a úkoly T1–T6. Plán začal založením projektu, pokračoval úložištěm a formulářem se seznamem, řešil úzkou obrazovku a přístupnost, následovaly zkoušky a podklady pro nezávislou kontrolu. U každého úkolu Rigel popsal, jak jej ověřit. Například T3 odkázal na zkoušky prázdného formuláře, hledání jedné věci a změnu jediného záznamu. [Plán v chatu](chat-log.md#24) · [Přesné úkoly](live-outputs.md)

Když ve vašem plánu najdete jen „přidat formulář“ a „přidat testy“, požádejte o pojmenování výsledku, počátečních dat a toho, co se nesmí změnit. Po úpravě podstatné části zadání nechte plán odpovídat čerstvě schválené specifikaci. [Jak Rigel vynucuje pořadí](../workflow.md)

## 7. Implementace a první spuštění

První `$rgx-implement core-repair-flow` skončil na omezeních zápisu a Git. V běžném terminálu, ve složce aplikace, jsem ověřil kroky, které asistent potřeboval, a otevřel novou relaci přímo v této složce.

```sh
rigel scaffold core-repair-flow
make doctor
make install
rigel readiness
```

Druhý pokus hlásil sedm úspěšných testů. Přesto se stránka běžící přes `make run` otevřela bez stylů a tlačítko **Přidat věc** nereagovalo. Prohlížeč pro `storage.js` a `styles.css` ukazoval HTTP 404. Asistent zaregistroval oba soubory v místním serveru a přidal zkoušku jejich dostupnosti. Teprve po restartu šlo udělat první skutečný průchod. [Přerušená implementace](chat-log.md#25) · [Obnovení práce](chat-log.md#27) · [Kontrola skutečného spuštění](chat-log.md#28)

![První verze po spuštění. Testy prošly, stránka neměla styly a tlačítko nereagovalo.](images/live-broken-start.webp)

**Postup při chybě.** Pošlete asistentovi příkaz, URL, popis kliknutí, pozorovaný výsledek a zprávu z konzole. Když aplikace funguje při testu interní funkce, ještě vyzkoušejte její běžné spuštění. Po opravě opakujte původní kroky ve stejném pořadí.

## 8. Obsluha a chybové stavy

Po opravě běžného startu jsem nejdřív zkusil přijetí a dokončení. Pak postupně jednotlivé chyby. Záporné případy typu poškození uložených dat má asistent připravit v odděleném testovacím profilu se smyšlenými údaji. Na obrazovce ověřte, co se podařilo, co se nepodařilo a co zůstalo nedotčené.

| Pozorování z pilotu | Požadovaná oprava nebo ověření | Záznam |
| --- | --- | --- |
| Dokončení klávesou Enter vrátilo fokus na začátek stránky, jazyk dokumentu byl angličtina a nemožné datum se přijalo. | Ověřit český jazyk, zachovat fokus u dokončeného záznamu a odmítnout neplatné datum bez přepsání úložiště. | [29](chat-log.md#29) |
| `storage-check` dostal slovo `browser-local` místo skutečné cesty k adaptéru. | Připravit `tests/browser-storage.cjs` a očekávání odvodit ze stavu aplikace. | [30–31](chat-log.md#30) |
| Aktivní hledání skrylo právě uloženou věc. Příčina chyby zápisu se hledala mezi několika prvky stejné role. | Po uložení zobrazit přijatou věc; při odmítnutí nenahradit hodnoty formuláře a ověřit konkrétní zprávu. | [32–34](chat-log.md#32) |
| Stará karta mohla držet zastaralý stav; čekající uložení si vzalo hodnoty rozepsané až po kliknutí. | Reagovat na změny ve druhé kartě, uchovat její rozepsaný formulář, přenést jen hodnoty odeslané při kliknutí. | [35–36](chat-log.md#35) |
| Druhé přidání zůstalo uzamčené a po chybě dokončení zmizel celý seznam. | Uvolnit formulář po úspěchu i neúspěchu, oddělit dočasnou chybu akce od poškozených dat a zkusit úspěšné opakování. | [37–38](chat-log.md#37) |
| Adaptér při testu souběhu čekal na zavření formuláře, ačkoli sám držel zámek. | V testu uvolnit zámek po kliknutí a až pak čekat na dokončení. | [39](chat-log.md#39) |

`rigel storage-check core-repair-flow http://127.0.0.1:4197 tests/browser-storage.cjs` ověřil pět samostatných případů v Chromiu. Adresu nahraďte skutečnou adresou spuštěné aplikace. V pilotu to bylo obnovení dat, poškozený JSON, nemožné datum, souběžný zápis a selhání zápisu. Dvě uložení za sebou a zotavení po chybě dokončení jsme ještě provedli v běžném prohlížeči. [Zkoušky a omezení](live-outputs.md)

## 9. Ověření a nezávislá kontrola

Asistent potřebuje jednoznačnou zdrojovou revizi, aby jeho záznamy odpovídaly konkrétnímu výsledku. V pilotu jsem uložil aplikaci jako revizi `31ec86b`, spustil kontroly a požádal o `$rgx-verify core-repair-flow`. `make verify` spustil 12 testů. Vedle toho prošlo všech pět případů úložiště a všech osm pojmenovaných scénářů. `verification.md` popsal skutečné pokrytí. Lint a sestavení zde ověřovaly syntax a kontrola dokumentace existenci očekávaných neprázdných souborů. Obrazovky jsme zkoušeli v Chromiu. U oznámení stavu jsme prověřili strom přístupnosti. [Ověření přesné revize](chat-log.md#40) · [Uložené výsledky](live-outputs.md)

![Dokončený záznam a skutečné potvrzení stavu v původním běhu](images/live-confirmation.webp)

V `$rgx-review core-repair-flow` jsem dal výsledky dvěma nezávislým kontrolám kódu a vzhledu. Kontrola kódu zopakovala souběh, druhé uložení i úspěšný pokus po chybě. Vizuální review tehdy udělilo vyhovující skóre. Autor projektu později vzhled odmítl. To je důležité rozlišení: kontrolující uplatnil svůj úsudek, zatímco zákazník hodnotil, jestli by aplikaci chtěl používat. [Podnět a přepracování vzhledu](visual-rework-cs.md)

Hlášení v chatu bylo zkraje chybné i technicky. Asistent napsal, že review zaznamenal, ale příkaz skončil kódem 2 kvůli poli `Revision`. Vyžádal jsem opravu formátu a vazeb na skutečný zdrojový kód. Až druhý úspěšný `--record` a `--check` dovolily pokračovat na převzetí. [Hlášený výsledek](chat-log.md#41) · [Oprava a návratové kódy](chat-log.md#43)

## 10. Převzetí a archivace

Nejdřív jsem požádal přes `$rgx-accept core-repair-flow` o revizi a konkretizaci zkoušek. V další zprávě jsem uvedl, že jsem přidal dvě věci po sobě, našel a dokončil Petra, po znovuotevření našel starý záznam a po chybě zápisu mohl opakovat uložení. Přijal jsem konkrétní revizi a specifikaci. Rigel zapsal `acceptance.md`, `baseline.md` a zkontroloval aktuální záznam. Vizuální hodnocení jsem v tomto pilotu nepopsal samostatným rozhodnutím. [Předložení](chat-log.md#44) · [Přijetí](chat-log.md#45)

Až pak jsem spustil `$rgx-archive core-repair-flow`. Iterace získala stav **archived** na revizi `31ec86b`. Záznam archivace ukazuje odkaz na `docs/operations.md`. Soubory přikládá ze složky `docs/`. Kořenový `README.md` byl součástí zdrojové revize a přiložení k archivu odmítl. Návod proto uchovávejte blízko kódu a provozní dokumenty, které chcete připojit k iteraci, ukládejte do `docs/`. [Archivace](chat-log.md#46) · [Archivovaný záznam](live-outputs.md)

## 11. Regrese celé aplikace

Po archivaci jsem spustil `$rgx-regression`. V kontextu celého produktu se znovu spustila kontrola projektu a scénáře S1–S8. Tentokrát byly výsledky pod `.rigel/product/scenario-results/` a záznam v `.rigel/product/regression.md`. Příkazy `rigel regression --record` a `rigel regression --check` potvrdily aktuální stav. Při více iteracích projděte i jednu cestu přes jejich hranici. Pokud později přidáte export, zkuste vyexportovat záznam vytvořený před tímto rozšířením. [Průchod regresí](chat-log.md#47) · [Výsledky](live-outputs.md)

## 12. Předání konkrétní verze

1. Spusťte `$rgx-handoff` a požádejte o verzi, návod ke spuštění a známá omezení. V pilotu asistent předložil revizi `31ec86b`, adresu `http://127.0.0.1:3000` pro výchozí místní start a otisk předání. [Předložený balík](chat-log.md#48)
2. Ještě před potvrzením najděte návod, příkazy `make doctor`, `make install`, `make run` a provozní popis v `docs/operations.md`. V dílně jsou záznamy uložené pouze v konkrétním profilu prohlížeče. Vymazání dat webu je smaže. Aplikace v tomto běhu neměla zálohu, účty, synchronizaci ani vzdálený přístup.
3. Potvrďte zobrazenou revizi i otisk, až když víte, co přebíráte. V pilotu `rigel product-handoff --check` a `rigel status` potvrdily **Product accepted and handed off**. Předání je v `.rigel/product/handoff.md`. Je to doložený předávací stav aplikace, kterou jsem zkoušel lokálně. [Potvrzení](chat-log.md#49) · [Konečný výstup](live-outputs.md#final-status--konečný-stav)

![Uživatelské potvrzení a odpověď ze závěrečného chatu](images/live-handoff.webp)

## Pomůcky pro vlastní projekt

- Zasekl jsem se → otevřu správnou složku, vyžádám `$rgx-status` a pošlu přesný výstup neúspěšného kroku.
- Schvaluji plán → řeknu, který výsledek umím vyzkoušet a jakou chybu chci pokrýt.
- V aplikaci je něco špatně → napíšu kde, co jsem udělal, co se skutečně stalo a co čekám. Přiložím snímek konkrétního stavu.
- Rozhraní mi nesedí → pojmenuji, co mě brzdí. Třeba „na počítači musím přejíždět očima mezi položkou, stavem a akcí“ nebo „na telefonu rozeznám stav až po rozkliknutí“. Asistent dostane vodítko k rozložení, které může znovu ověřit.
- Přebírám → popíšu, kterou revizi jsem otevřel, co jsem osobně zkoušel a kde najdu návod. Předávám jen rozsah doložený testy a výslovnými rozhodnutími.
