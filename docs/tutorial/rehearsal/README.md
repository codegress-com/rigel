[Rigel](../../../README.md) · [English](en.md) · [Předchozí příklad](../workbook-cs.md) · [Skutečný dialog](dialog.md) · [Výstupy](evidence.md)

# Od telefonátu k připravené zkušebně

V tomto rozšířeném příkladu jsem v chatu hrál pracovníka kulturního centra. V práci máme dvě zkušebny a volající kapely. Potřebujeme zabránit dvojím rezervacím a před zkouškou vědět, co připravit. Jména a termíny jsou smyšlené. Kód a obrazovky vznikaly ve skutečném místním běhu Rigelu. Ukázky chatu jsou z této relace a jejich podrobnosti najdete pod číslovanými odkazy.

**V této kapitole** · [Prázdná složka a zadání](#1-začněte-v-prázdné-složce) · [První návrhy](#4-nechte-náhled-ztroskotat-dřív-než-aplikaci) · [Běžící aplikace](#8-otevřete-první-skutečný-výstup-v-prohlížeči) · [Testy a opravy](#10-zkontrolujte-co-testy-skutečně-zkoušejí) · [Příprava zkoušky](#12-navazujte-na-stejnou-rezervaci) · [Výsledek na obou šířkách](#17-prohlédněte-znovu-výsledek-po-opravě-review) · [Závěrečná zkouška](#18-zopakujte-cestu-přes-obě-iterace) · [Předání](#19-převezměte-zdroj-a-postup-spuštění)

## 1. Začněte v prázdné složce

Použil jsem Rigel ze zdrojové revize `33c4e5e`, která už obsahuje samostatné převzetí vzhledu skutečných obrazovek. Podle [instalačního návodu](../../install.md) jsem nastavil cestu ke zdrojovému runneru, do složky pilotu nainstaloval jeho dovednosti a před otevřením chatu ověřil `rigel contract 2`. V terminálu běžel Node.js 22, Python 3.15 a pnpm 10. Celé cvičení proběhlo ze skutečných dovedností Rigelu v místním Codex CLI.

Do chatu jsem poslal `$rgx-init`. Rigel vytvořil adresář `.rigel` s pracovními záznamy. V této chvíli ještě nebyla zvolená technologie a nevznikl kód aplikace. Příkaz `$rgx-new` následoval až po potvrzení inicializace. [Inicializace ve skutečném chatu](dialog.md#1)

## 2. Vyjasněte, komu aplikace slouží

> V našem kulturním centru domlouváme zkoušky ve dvou sálech přes telefon a papírový kalendář. Občas slíbíme stejný sál dvěma lidem a pak nevíme, co před zkouškou připravit.

Rigel se nejprve ptal, kdo aplikaci používá. Navrhl společný pohled pro pracovníky centra a pohled pro vedoucí souborů. Upřesnil jsem, že rezervaci dál přijímá recepce a kapely žádný přístup nepotřebují. V první zkoušce poběží aplikace místně bez účtů a recepční s technikem ji uvidí v roli pracovníků centra. Široká obrazovka je důležitá pro recepci, úzká pro rychlou orientaci v přípravě. To je rozhodnutí o pracovní činnosti a cílech, které prověříme. [Otázka k přístupu](dialog.md#2) · [Odpověď uživatele](dialog.md#3)

**Co si odnést.** Krátký námět lze předat i bez jmen technologií. Když první návrh přidá roli, kterou v práci nemáte, řekněte, kdo ve skutečnosti rozhoduje a kdo už nemá do aplikace chodit.

## 3. Zadejte práci, kterou má technik skutečně udělat

V `$rgx-brief` se Rigel zeptal, co znamená „příprava“. Místo seznamu obrazovek jsem popsal skutečnou práci. Sbor přijde v šest, technik ve Velkém sále připraví 18 židlí, stojan a dva mikrofony. U každé položky má jít poznat, zda je hotová, a recepce má vidět stav celé přípravy. Poznámka o bočním vchodu se vztahuje právě k této rezervaci.

Rigel zapsal cestu od telefonátu přes kontrolu kolize k přípravným úkolům. V detailním zadání oddělil práci recepce, práci technika a pravidlo, že se termíny ve stejném sále nepřekrývají. Přístup kapel, účty a napojení na externí kalendáře odložil mimo tento rozsah. Chybný stav typu „vše připraveno“, když některý úkol zbývá, zapsal rovnou jako riziko. [Doplňující otázka a scénář](dialog.md#4) · [Podrobný brief ve výstupech](evidence.md)

Před dokončením briefu jsem vedle chatu zkusil `rigel context implement --json`. Příkaz skončil kódem 2 a vrátil jako další krok `/rgx-brief`. Tak poznáte rozdíl mezi omezením pořadí ve skutečném runneru a pouhým doporučením v odpovědi. [Zkouška přeskočení](evidence.md)

## 4. Nechte náhled ztroskotat dřív než aplikaci

V `$rgx-ui` jsem požádal o návrhy pro běžný den na recepci a pro technika na telefonu. Nemáme hotové logo ani barvy. Rigel vytvořil tři varianty. První pokus o ověření zastavil chybějící snímek referenčního rozhraní. Teprve potom se Rigel vrátil k referencím a uložil snímky. [Zadání návrhu](dialog.md#6)

Před opravou jsem otevřel přímo vygenerovanou variantu A v Chromiu. Na počítači kombinuje rozpis dne a přípravu vybrané rezervace. Na telefonu se oba panely vtěsnaly vedle sebe. Emulace s nastavenými 390 px skončila dokumentem širokým 598 px. Na snímcích je také vidět, že se při jedné rezervaci opakuje název sálu a že levé barevné linky soutěží s textem. V této podobě náhled čekal na opravu.

![První vygenerovaný návrh Rigelu na desktopu před úpravami](images/concept-first-desktop.webp)

[První mobilní návrh s přetékáním](images/concept-first-mobile.webp)

Ověření postupně našlo také nepovolený popis mezistavu ve vykreslovacím plánu a skutečné přetékání na mobilu. Po úpravě rozložení příkaz vrátil otisk vizuálního ověření. To potvrdilo, že prošla kontrola uložená v plánu. Nezávislá zkouška původních zdrojů zachytila i jiné potíže. **Nová rezervace** neotevřela formulář, **Příprava technika** nepřepnula pohled a políčka úkolů neměla přístupné názvy. Tyto věci nebyly součástí ověření prvního průchodu. [Výpisy z runneru a prohlížeče](evidence.md)

Zvlášť jsem sledoval, kdo náhled zhodnotil. Asistent zapsal všech šest dimenzí hodnotou 5/5 pro všechny tři varianty. Mezi kroky běhu není samostatné stanovisko, které by tyto známky doložilo. Po úpravě struktury souboru `rigel visual project-direction quality` záznam přijal. Soubory všech tří variant HTML přitom stále obsahovaly stejné nefunkční ovládání. Skutečné nezávislé posouzení prvních variant mělo opačný závěr. V reakci jsem odmítl výběr a požádal o konkrétní opravy na úloze rezervace a přípravy. [Nabídka tří variant](dialog.md#6) · [Připomínka uživatele](dialog.md#7) · [Obě kontroly ve výstupech](evidence.md)

V druhém průchodu už u všech tří variant šlo otevřít formulář, přepnout na technika, odškrtnout přípravu a po návratu vidět výsledek u recepce. Prohlížeč na 320 a 390 px naměřil správnou šířku dokumentu. Na meziverzi ale formulář napsal chybu za překryvem dialogu; v uživatelském pohledu tedy nevysvětlil, proč se termín nedá uložit. Také tři políčka přípravy zůstala v přístupnostním stromu bez názvu. Při opravách fungování je potřeba ověřit, že zpráva je opravdu čitelná a souvisí se správnou akcí. [Opakovaná zkouška v prohlížeči](evidence.md)

[Opravené rozložení přípravy na telefonu](images/concept-revised-technician.webp) · [Otevřený formulář, který v této revizi chybu nezobrazil na místě](images/concept-revised-occluded-error.webp)

Rigel podruhé ohlásil nezávislou vizuální kontrolu bez blokujících nálezů. Na revizi náhledu s otiskem `b0fd88` však skutečný samostatný hodnotitel zopakoval i zkoušku otevřeného dialogu. Na souřadnicích hlášky bylo v popředí pole formuláře. Escape dialog nezavřel a po kliknutí na zavření zůstal fokus na skrytém tlačítku. Hodnotitel proto výběr nepodpořil. [Druhá zpráva Rigelu](dialog.md#7) · [Kritéria a důkaz](evidence.md)

Výslovně jsem odložil výběr konceptu, abych mohl posoudit běžící produkt. Jako směr jsem popsal tichý denní přehled s detailem vedle a samostatnou přípravu na telefonu. Přijetí vzhledu jsem podmínil tím, že uvidím chybu přímo v otevřeném formuláři, pojmenované úkoly, stejný stav na obou pohledech a žádné levé barevné pruhy u položek. [Rozhodnutí uživatele](dialog.md#8)

## 5. Rozdělte práci a zkontrolujte skutečný výsledek výběru technologií

Pro `$rgx-roadmap` jsem popsal dva výsledky. Nejdřív se musí dát přijmout rezervace a odmítnout souběh ve stejném sále. Potom se má dát u téže rezervace provést příprava a poznat, kdy je hotová. Před předáním chci zkusit návaznost obou kroků na jediném záznamu. Rigel vytvořil dvě závislé iterace `receive-reservation` a `prepare-reservation`. [Zadání dvou kol](dialog.md#9)

Rigel nejdřív navrhl `web/nextjs` a předběžnou kontrolu v průběžné odpovědi popsal jako úspěšnou. V souboru `result.json` ale byl stav `passed: false`. Kontrola zranitelností skončila kódem 0. Licenční kontrola skončila kódem 2 a zablokovala celý profil. Uvedla například `LGPL-3.0-or-later` u části binárních balíčků knihovny sharp a `MPL-2.0` u části dalších balíčků. To popisuje výsledek v nastavené projektové politice. Asistent blokaci následně rozpoznal, zkusil `web/vanilla` bez externích balíčků a tento profil prošel. Frontend proto vzniká z webových standardů a bez shadcn/ui. [Přesné výstupy kontroly](evidence.md)

**Vaše kontrola.** Ptejte se na výsledek celé kontroly i každé části. Přijetí licence nebo přechod na jiný základ může změnit, jakou knihovnu rozhraní půjde použít. Srovnejte nový návrh s původním cílem. V pilotu obě kola, desktop i mobil zůstaly v roadmapě.

## 6. První iterace – kde přesně začíná kolize

Spustil jsem `$rgx-spec` bez ID. Rigel sám vybral první připravenou iteraci `receive-reservation`. Jeho otázka změnila konkrétní pravidlo. Pokud první zkouška končí v 18:00 a druhá v 18:00 začíná, mohou v jednom sále navazovat? Potvrdil jsem, že ano. Ve stejném sále se nesmějí skutečně překrýt ani o minutu. Stejný čas v jiném sále je povolený. [Otázka k hranici intervalu](dialog.md#11) · [Odpověď a předložená specifikace](dialog.md#12)

Ve specifikaci vznikly konkrétní dvojice. K existující rezervaci 18:00–20:00 ve Velkém sále je pokus 17:00–19:00 ve Velkém sále kolizní. Termín 16:00–18:00 je povolený. Termín 18:00–20:00 v Malém sále je také povolený. U kolize má rozepsaný záznam zůstat ve formuláři. Příprava patří k druhému kroku. První specifikace počítá s daty v místním profilu prohlížeče, bezpečným odmítnutím poškozených dat a se zkouškou chyby zápisu.

Kontrolní příkaz nejprve odmítl příliš rozšířený formát vazeb datových rizik na scénáře. Asistent vazby opravil. Potom runner vyžádal rozhodnutí o náhledu přímo pro toto kolo. Asistent přenesl odklad z projektu dřív, než se zeptal na samostatné potvrzení. Ve své schvalovací zprávě jsem tedy výslovně potvrdil i odklad v této iteraci. [Skutečné kontrolní příkazy](evidence.md) · [Schválení přesné verze](dialog.md#13)

## 7. Ptejte se na případ, který běžná ukázka neodhalí

V `$rgx-plan` jsem se zeptal na situaci, kdy dvě karty aplikace zkusí ve stejném okamžiku zarezervovat stejný čas. Rigel zvolil místní databázi IndexedDB. Plán počítá s tím, že se kontrola a uložení udělají jako jedna transakce. Přestože obě karty před otevřením formuláře viděly volno, při zápisu druhé se již musí znovu prověřit uložený stav. To je jiná zkouška než dvě kliknutí po sobě v jedné kartě. [Otázka k souběhu a plán](dialog.md#14)

Rigel plán zapsal jako `design.md`, `tasks.md` a mapu `plan-coverage.json`. Kontrolní checkpoint prošel a jako další krok runner uvedl implementaci. V plánu se mělo ověřit mimo jiné první zobrazení a validace, povolení navazujících časů, nezávislost sálů, zotavení po obnovení a chyby čtení a zápisu. Přehled dne a formulář se měly stejně použít na široké i úzké obrazovce. [Uložené úkoly](evidence.md)

## 8. Otevřete první skutečný výstup v prohlížeči

Přes `$rgx-implement receive-reservation` jsem požádal o první schválené kolo a smyšlený den s několika rezervacemi. Rigel vytvořil aplikaci, její Makefile a místní server. Kroky `rigel scaffold`, `make doctor`, `make install` a kontrola připravenosti prošly bez úpravy licenčních pravidel. První běžící návrh jsem otevřel běžným `make run` na zkušebním portu 4271. Snímky jsou z kódu napsaného Rigelu před další uživatelskou připomínkou. [Implementační zadání](dialog.md#15) · [Připravenost](evidence.md)

![První běžící desktopový přehled Zkušeben se třemi rezervacemi](images/app-first-desktop.webp)

[První běžící přehled na telefonu](images/app-first-mobile.webp) · [První skutečná chyba v otevřeném mobilním formuláři](images/app-first-mobile-collision.webp)

Na každé šířce jsem otevřel **Nová rezervace**, zapsal „Zkouška Křižovatka“ a zkusil Velký sál od 17:00 do 19:00. Program odmítl překryv. Hláška byla tentokrát uvnitř dialogu, vyplněný název se neztratil a počet záznamů se nezměnil. Po opravě na 16:00–18:00 se rezervace uložila. Ve druhém sále prošel termín 18:00–19:00 a oba nové termíny zůstaly po obnovení. Opakování na 1440, 390 a 320 px nevykázalo přetékání ani chybu stránky. Dva současné pokusy o tutéž volnou rezervaci ve stejném prohlížeči skončily jedním zápisem a jedním odmítnutím.

| Odhalená chyba | Jak jsem na ni přišel | Co jsem chtěl opravit |
| --- | --- | --- |
| Hláška o kolizi neurčuje konfliktní rezervaci. | Ve formuláři se objevila obecná zpráva o obsazeném sále, ale název **Sbor Harmonie** v ní nebyl. | Vidět, s jakým záznamem se rezervace střetla, a moci opravit čas bez ztráty návrhu. |
| Poškozený záznam se objeví jako běžná rezervace. | V samostatném testovacím profilu se zobrazil smyšlený neexistující sál s časem 25:00. | Nepoužít ho a ukázat srozumitelné upozornění. |
| Datum po půlnoci je včerejší. | Prohlížeč jsem při testu nastavoval na 00:15 pražského času. Do nového formuláře se předvyplnil předchozí den. | Pro denní přehled i formulář použít místní pracovní datum. |

[Samostatný záznam z prohlížeče](evidence.md) · [Připomínka do implementace](dialog.md#16)

Zkusil jsem také doslova instrukce z první odpovědi. Přehodit termín 19:00–20:30 do Malého sálu nestačilo, protože ukázková Kapela Sever ho v tomto čase už obsadila. V obou případech správně zůstaly tři původní záznamy. V návodu fungoval jako volný termín pro Malý sál například 18:00–19:00.

Rigel zkusil výchozí port 3000, který byl obsazený. Běžící verzi otevřel na 3001. První kontrolu uložení zastavila jiná věc. Adaptér očekával jedinou rezervaci, ale aplikace přidala tři ukázkové záznamy. Po úpravě přípravy dat prošlo pět formálních položek. Tentýž adaptér ale předával pro pozdržení souběžných zápisů prázdné funkce. Jeho zelená hláška sama o sobě skutečný souběh nedokládá; zvlášť jsem ho proto odzkoušel ze dvou skutečných karet. [Spuštění, test a opakování postupu](evidence.md)

## 9. Opravte skutečnou příčinu, pak teprve přejděte k ověření

Po první opravě běžící aplikace znovu pojmenovala střet se **Sborem Harmonie**, nepoužila poškozený záznam jako rezervaci a v pražské zkoušce po půlnoci vyplnila správný den. Na všech třech šířkách jsem zopakoval kolizi, navazující termín a volné místo v druhém sále. Zapsal jsem také výstup z oddělené zkoušky dvou karet. [Záznam opakovaných zkoušek](evidence.md)

Při dalším průchodu jsem zadal rezervaci na zítřek. Viděl jsem potvrzení **Rezervace byla uložena**, ale pod dnešním datem se neukázala a přehled neobsahoval ovládání pro přechod na jiný den. V první dávce testů se i scénář „otevře formulář“ dal splnit bez prohlížeče v pomocném úložišti. Výsledek `make verify` tedy sám o sobě nedokládal, že člověk umí novou rezervaci najít.

Samostatná kontrola odmítla i právě dokončený implementační checkpoint. Rigel nejprve zapsal značku aktuální revize, potom ji samotnou přidal jako další commit. Aktuální identifikátor už se s označenou revizí neshodoval. Pro spolehlivý kontrolní bod nejdřív uzavřete zdrojovou revizi, pak uložte výsledek kontroly. Kontrolní soubor má odkazovat na už existující stav. [Pokus na zítřek a zastaralý checkpoint](evidence.md) · [Druhá zpráva s opravami](dialog.md#17)

Oprava doplnila volbu **Zobrazit den**. Po uložení zítřejší zkoušky se přehled přepnul na zítřek. Přes volbu data šlo přejít zpět a později ji znovu najít. Zkoušky formuláře, zachování dat a odmítnutého zápisu dostaly pojmenované testy v Chromiu. Při zkoušce souběhu nechal upravený adaptér běžet skutečný zámek úložiště. Po uložení poslední revize jsem zvenčí zopakoval formální kontrolu úložiště, aby doklad odkazoval na stejnou revizi. Prošlo všech pět případů. [Výstup aktuálního prohlížeče a kontrola úložiště](evidence.md)

![Přepracovaný přehled vygenerovaný Rigelu, včetně ovládání dne na desktopu](images/app-booking-desktop.webp)

[Konkrétní konflikt uvnitř mobilního formuláře](images/app-booking-mobile-error.webp) · [Zítřejší rezervace otevřená na telefonu](images/app-booking-mobile-tomorrow.webp)

## 10. Zkontrolujte, co testy skutečně zkoušejí

Před `$rgx-verify receive-reservation` jsem v běžném terminálu spustil ověření nad konkrétní revizí `eaaa284` se zapnutými prohlížečovými testy. Formální scénáře S1–S7 i kontrola úložiště prošly. U každého scénáře se ještě vyplatí podívat, co přesně dokládá. Například samotný pojmenovaný test překryvu pracoval s pomocným úložištěm. Skutečné dvě karty a finální stav databáze jsme ověřili odděleně v běžící aplikaci. Pro cíle sestavení a lintu runner výslovně uvedl kontrolu syntaxe; kontrola dokumentace ověřila vstupní soubory. [Výpis ověření a seznam scénářů](evidence.md)

### Nezávislá kontrola našla chybu v uložených rezervacích

Při review jsme se vrátili k zítřejšímu termínu. V jednom čistém profilu jsme dnes uložili rezervaci zítřejšího Velkého sálu od 18:00 do 20:00. Po přechodu hodin na následující den a obnovení aplikace k ní přibyl ukázkový Sbor Harmonie na stejný sál a čas. Chyba byla v doplňování ukázkových dat po každém novém dni. Běžný formulář termín správně chránil, ale tato druhá cesta ukládání ne. [Před půlnocí a po obnovení](evidence.md)

Při vizuálním review se na prvních osmi záběrech nic z běžného průchodu nerozbilo. Další zkouška s názvem souboru dlouhým 92 znaků bez mezery ale roztáhla dokument na 1052 px u viewportů 390 i 320 px. Zkouška prázdného názvu potvrdila, že je vidět společný souhrn, ale zpráva není přiřazená ke konkrétnímu poli. Recenzent kódu také našel záznam s nemožným datem, který se sice nezobrazí, ale zmizí bez upozornění. Důvod je ve filtrování platného dne ještě před zkouškou chybných dat. Nezávislí hodnotitelé přijetí nepodpořili. [Nálezy review](evidence.md)

V `$rgx-review` jsem předal výsledky obou samostatných kontrol. Asistent je správně zapsal jako `changes-requested`. Příkaz `review --check` vrátil kód 2. `rigel status` však kvůli revizím obaleným zpětnými apostrofy v záznamu nepoznal, že nálezy patří aktuální verzi, a navrhl doplnit kladné rozhodnutí. Asistent se řídil skutečnými nálezy a vrátil mě k `$rgx-implement`. V této situaci je důležité nezměnit zamítnutí na `pass` jen kvůli formátu polí. [Zápis review a stav runneru](evidence.md) · [Předání nálezů](dialog.md#19)

V opravě Rigel navázal ukázková data jen na první naplnění úložiště, přesunul kontrolu vadných řádků před volbu dne a přiřadil chyby ke správným polím. V opakované zkoušce zůstala po změně kalendářního dne přesně jedna skutečná rezervace. Neplatné záznamy se skryly a zobrazilo se varování. Po prázdném odeslání dostalo jméno vlastní zprávu a fokus. Zkouška názvu se 104 znaky bez mezer nepřetekla na 320, 390 ani 1440 px. Zavírací tlačítko mělo v měření 44 × 44 px. [Zadání opravy](dialog.md#20) · [Opakování nálezů](evidence.md)

**Když je výchozí port obsazený.** V tomto běhu na 3000 už běžel jiný místní proces. Zvolil jsem samostatný volný port pomocí `PORT=4271 make run` a otevřel adresu vypsanou v terminálu. Při opakování udržujte pro stejnou zkoušku stejnou adresu. Místní úložiště v prohlížeči vede samostatná data i pro různé porty.


### Zopakujte krajní situaci přímo v místě, kde nastala

Samotné datum a čas jako text už aplikace kontrolovala. Review zkusilo porušená data, ve kterých místo textu přišlo pole s jedinou položkou, třeba `["15:30"]`. Kontrola formátu ho původně přijala, později ale při řazení program nedokázal porovnat čas. Po opravě na revizi `8bab8ee` nezávislá zkouška v Chromiu vložila oba druhy vadných záznamů, u času i data. Oba se skryly, zůstaly tři platné rezervace, varování ukázalo dva neplatné záznamy a stránka se načetla bez chyby. [Zadání opravy](dialog.md#21)

Podobnou past odhalila kontrola vzhledu. Dlouhý název se v přehledu už vešel, ale při kolizi se stejný název objevil uvnitř dialogu v jiném textu. Dialog při šířce 320 i 390 px vodorovně přetékal. Pro opakování jsem založil rezervaci s dlouhým názvem bez mezer a potom se s krátkým názvem pokusil uložit překrývající čas do stejného sálu. Tak se zkouší tok v chybovém stavu přímo uvnitř otevřeného formuláře. [Zadání opravy dialogu](dialog.md#22) · [Měření chybového stavu](evidence.md)


Rigel opravil zalomení a do prohlížečových testů aplikace přidal kolizi s dlouhým názvem. Při našem průchodu měly dialogy šířku 352 px na displeji 390 px a 282 px na displeji 320 px. Obsah chybové hlášky se vešel do přiděleného prostoru. Nezávislé vizuální review stejné revize `03860be` dosáhlo průměru 4,70 z 5. V profilu iPhone 13 našlo ještě drobný posun nativních časových polí uvnitř dialogu na 320 px. Text chyby a akce šly použít. [Opravené zalomení](evidence.md#long-conflict-name-after-the-fix--dlouhý-název-v-dialogu-po-opravě)

### Občas červený test může odhalit chybu v testu samotném

Tentýž checkout `03860be` měl v odpovědi Rigelu zelenou kontrolu úložiště. Při dalším spuštění čekal test přesný název „První karta“, zatímco v prohlížeči zápis vyhrála „Druhá karta“. V úložišti zůstal jeden záznam, jak má aplikace zajistit. Proto jsem vrátil k opravě test, aby doložil, že oba požadavky skutečně čekají na zápis a jen jeden se uloží. Pevná pauza nebo jméno vybrané podle pořadí kliknutí takovou záruku neposkytuje. [Zachycený neúspěšný pokus](evidence.md#storage-overlap-flake--nestabilní-test-souběhu) · [Zadání opravy](dialog.md#23)


V revizi `c533469` test skutečně držel otevřený zápis a čekal, až si o zápis řekne každá karta. Po uvolnění ověřil jednu viditelnou chybu a jeden uložený záznam po obnovení obou karet. Obvyklý kontrolní příkaz prošel třikrát za sebou, nezávislé opakování dalších třikrát a celá sada 17 testů prošla. Test by sám neodhalil, kdyby si každá karta přečetla jeden jiný platný záznam. Oddělená instrumentovaná zkouška zachytila dva skutečné požadavky a po obnovení stejný jediný výsledek v obou kartách. [Opakování opravy](dialog.md#23) · [Nezávislé zkoušky a rozsah důkazů](evidence.md#independent-booking-delta--nezávislá-kontrola-oprav)

Ve stejné úpravě Rigel zmenšil minimální šířku vstupů času. Na 320 × 568 px v profilu iPhone 13 finální review naměřilo dialog 282/282 px, dříve 282/299 px. Celá stránka držela 320 px. Prošla všechna čtyři vyžádaná zobrazení na počítači i úzké obrazovce. Nezávislé skóre bylo 4,72 z 5. Nativní časové pole v této emulaci stále používá AM/PM. [Ověření přesného commitu](dialog.md#24)

![Rezervace po skutečném uložení v ověřené desktopové verzi prvního kola](images/booking-verified-desktop.webp)

[Chyba při kolizi na ověřeném mobilním zobrazení](images/booking-verified-mobile.webp) · [Mobilní přehled po uložení](images/booking-verified-mobile-outcome.webp)


### Vložte přesné výsledky review a znovu zkontrolujte kontrolní bod

Asistent ve zprávě napsal, že kontrolní bod zapsal. Ve skutečném terminálu ale `review --record` skončilo kódem 2. Pole jako `Revision` obsahovalo identifikátor ve zpětných apostrofech a část strukturovaného záznamu neodpovídala formátu, který runner vyžaduje. Tady jsem zasáhl jako pozorovatel testu. Převedl jsem pole a doklady do očekávaného tvaru podle skutečných samostatných reportů, scénářů a snímků. Verdikt reviewerů, jejich skóre ani kód aplikace se tím nezměnily. Teprve nový `--record` a následný `--check` prošly. [Co odpověděl asistent](dialog.md#25) · [Odmítnutí a opakovaný zápis](evidence.md#review-format-repair--oprava-formátu-review)


## 11. Převezměte chování i vzhled

V `$rgx-accept receive-reservation` jsem ještě nic neschválil. Rigel nejdřív předložil přesnou revizi `c533469`, skutečné snímky formuláře a chyby na obou šířkách a kroky pro opakování. Zeptal se zvlášť, zda přijímám chování, a zvlášť, zda přijímám vzhled. To je užitečné, i když review dopadlo dobře. Člověk, který aplikaci používá, může kolizi uznat jako správně vyřešenou a zároveň odmítnout její zobrazení na svém telefonu. [Předložení obrazovek a dvě otázky](dialog.md#26)


V roli pracovníka centra jsem v další zprávě výslovně potvrdil obě rozhodnutí pro stejný commit. Rigel zapsal `acceptance.md` a uložil přijatá pravidla do místní složky `.rigel/specs/changes/`. Kontrolní příkaz prošel. Teprve samostatným `$rgx-archive receive-reservation` se k tomu připojila běžná projektová dokumentace `docs/development.md` a `docs/operations.md` a zachovala se revize, snímky, testy a doklady. [Výslovné převzetí](dialog.md#27) · [Samostatná archivace](dialog.md#28)

## 12. Navazujte na stejnou rezervaci

Po archivaci jsem poslal `$rgx-spec` bez identifikátoru. Rigel z připraveného pořadí vybral `prepare-reservation`, která závisí na dokončeném příjmu rezervace. V tomto kroku se řeší příprava u uloženého termínu. Pravidla pro překryv obou sálů zůstávají součástí ověřeného základu, přes který musí projít i druhá změna. [Zadání bez ID](dialog.md#29)


Rigel začal konkrétní otázkou, zda mají přípravné úkoly vznikat ručně, z předvolby, nebo z trvalých šablon. Zvolil jsem ruční úkoly. U konkrétní zkoušky recepční napíše „18 židlí“, „Stojan“ a „2 mikrofony“ a poznámku o bočním vchodu. Prázdný seznam nesmí přejít do stavu **Připraveno**. Pak se Rigel zeptal, kdo smí úkoly měnit. Technik pouze označuje a vrací splnění, recepční mění názvy a poznámku. Pokud technik u připravené zkoušky zruší některé splnění, stav **Připraveno** musí zmizet. Oba pracovní pohledy zůstávají místní a bez účtů. [První doplňující otázka](dialog.md#29) · [Druhá otázka](dialog.md#30) · [Rozhodnutí o odškrtávání](dialog.md#31)

Ještě před schválením druhé specifikace jsem u runneru vyzkoušel přeskočit na implementaci, regresi a předání. Všechny tři kontroly skončily kódem 2. Implementace směřovala k plánu, celková regrese k připravené specifikaci a předání k regresi. [Pokus o přeskočení](evidence.md#second-iteration-phase-order--pořadí-druhé-iterace)


V návrhu se mísily dva odlišné případy. Prázdný seznam je platný, přidaná položka složená z mezer je chyba. A vrátit zatržení v jedné kartě samo neověřuje napětí mezi dvěma otevřenými pohledy. Zeptal jsem se, co se stane, když mám na recepci otevřený starší formulář, technik mezitím změní zatržení a já potom uložím jen poznámku. Rigel přidal dva přímé scénáře. S10 odmítá prázdný název a S11 při uložení poznámky zachovává novější zatržení technika. [Připomínka a výsledek](dialog.md#32)

Použil jsem `$rgx-ui prepare-reservation` a výslovně odložil další maketu. Rozhraní má navázat na převzatou podobu, příprava má být dostupná přímo u rezervace a na telefonu má jít rychle odškrtávat. Rigel odklad uložil jako `deferred`. Při návratu ke specifikaci jsem nechal zkontrolovat, že `Persistence: browser-local` je na vlastním řádku, jinak runner může přeskočit vyžadování příslušných dokladů. Ověřil také tři strojově čitelné vazby pro neplatný vstup, neúspěšný zápis a uložení zastaralé úpravy. Ke schválení předložil přesný otisk začínající `80a39991`. [Odklad náhledu](dialog.md#33) · [Předložený rozsah a verze](dialog.md#34)


## 13. Naplánujte ověření dřív, než vznikne rozhraní

Až po výslovném potvrzení otisku Rigel zapsal schválení. V samostatném `$rgx-plan prepare-reservation` naplánoval změnu uloženého záznamu v jediné transakci. Při uložení recepčního formuláře se mají načíst nejnovější hodnoty zatržení a spojit je s editovanými texty a poznámkou. Zkouška souběhu má otevřít dva skutečné pohledy na stejnou rezervaci. Pro každý z 11 scénářů plán určil pojmenovaný test a u původního příjmu rezervací požadoval kontrolu proti schválenému základu. [Zápis schválení](dialog.md#35) · [Plán a jeho výstupy](dialog.md#36)


## 14. Projděte mezi přehledem a přípravou jedné zkoušky

První běžící výstup druhého kola přidal přípravu přímo ke kartě rezervace. Nejdřív jsem se pokusil uložit Zkoušku Křižovatka do Velkého sálu od 17:00 do 19:00. Aplikace dál správně našla kolizi se Sborem Harmonie a nechala formulář otevřený. Změnil jsem termín na 16:00–18:00 a u nové rezervace zadal tři domluvené úkoly. Po přechodu na šířku telefonu jsem u téže rezervace přešel na **Technický pohled**, přečetl poznámku o bočním vchodu a postupně odškrtl přípravu. Po všech třech položkách se na telefonu i po obnovení desktopového přehledu zobrazilo **Připraveno**. Po odškrtnutí jednoho úkolu a obnovení zůstaly hotové dva ze tří. [Skutečné zadání implementace](dialog.md#37) · [První průchod mezi šířkami](evidence.md#first-booking-to-preparation-pass--první-průchod-od-rezervace-k-přípravě)

![První vygenerovaný desktopový editor přípravy otevřený nad denním přehledem](images/preparation-draft-desktop.webp)

[První telefonní checklist po dokončení tří úkolů](images/preparation-draft-mobile.webp)

Ne každý postup v editoru však fungoval. Stejnou poznámku jsem zadal **před** přidáním dalšího úkolu. Po kliknutí na **Přidat úkol** se rozpracovaná poznámka vyprázdnila. Potom jsem vyzkoušel obyčejný text s úhlovými závorkami, který má být doslova vidět v názvu a poznámce. Prohlížeč část textu místo toho vyložil jako formátování stránky. Oba problémy se zopakovaly na 1440, 390 i 320 px. Bezpečné zobrazení uživatelského textu a uchování rozpracované práce patří k opravám ještě před převzetím. [Opakování nálezů ve třech šířkách](evidence.md#draft-text-and-rendering--rozpracované-hodnoty-a-zobrazení-textu)


Třetí případ jsem zkoušel při simulovaném odmítnutí zápisu do místního úložiště. Technik viděl zprávu **Změnu se nepodařilo uložit**, ale úkol zůstal zatržený. Po obnovení byla položka zase nezaškrtnutá. Text i značka měly před obnovením ukazovat stejnou pravdu. Vrátil jsem druhé kolo k implementaci s těmito třemi konkrétními pozorováními a požadavkem, aby recepční úprava čerpala nejnovější stav až uvnitř společného zápisu. [Odmítnutý zápis v prohlížeči](evidence.md#failed-preparation-write--odmítnutý-zápis-přípravy) · [Zadání opravy](dialog.md#38)


První odpověď implementace označila druhé kolo za hotové. `make verify` prošel a dva nové prohlížečové testy běžely, ale pod jinými názvy než všech 11 scénářů uložených v plánu. Chyběl také adaptér, který zkouší přímo zápisy přípravy. Původní adaptér uměl ověřit rezervaci, sám však nedokládal změnu úkolů a poznámky. Do opravy jsem proto přidal i kontrolu skutečných názvů testů a podkladů pro úložiště. [Výstup implementace](dialog.md#37) · [Porovnání plánu se zdroji testů](evidence.md#draft-text-and-rendering--rozpracované-hodnoty-a-zobrazení-textu)


### Zopakujte i věci, které jste opravovat nechtěli

V opravné revizi `d7774c9` přestal po neúspěšném zápisu svítit neuložený úkol. Renderer přešel na textové uzly a rozepsané hodnoty se při změnách seznamu začaly číst přímo z editoru. Při dalším průchodu se však v technickém pohledu vůbec nezobrazila dříve uložená poznámka. V další zkoušce jsem nechal týž checklist otevřený ve dvou kartách. V první jsem označil **Stojan**, ve druhé **Židle**. Po obnovení obou karet zůstaly hotové jen Židle. A při stisku mezerníku se sice úkol uložil, ale fokus po překreslení utekl z úkolu na stránku. [První oprava](dialog.md#38) · [Ověření vedlejšího účinku](evidence.md#regressions-after-the-first-repair--regrese-po-první-opravě)

U nápravy jsem trval na samostatně viditelné poznámce bez editoru, na uložení jedné konkrétní změny místo celého zastaralého seznamu a na viditelném fokusu i **po** uložení. Test, který jen zjistí, že technik nevidí editor, by ztrátu poznámky přehlédl. Test, který zmáčkne mezerník a zkontroluje pouze značku, by přehlédl ztrátu fokusu. [Pojmenované zkoušky](dialog.md#39) · [Zadání následné opravy](dialog.md#40)


Na revizi `8dfe4ae` se poznámka vrátila a po obnovení obou karet už zůstaly hotové **Stojan** i **Židle**. Oba pohledy ukázaly stav **Připraveno**. Do pojmenovaných scénářů se přidala skutečná čitelnost poznámky, souběh checkboxů a kontrola fokusu po uložení s přechodem na další položku. Samostatně jsem ověřil, že se hranaté znaky v uživatelském textu zobrazují doslova a že se po odmítnutém zápisu checkbox vizuálně vrátí. [Výstup další opravy](dialog.md#40) · [Retest textu, poznámky a obou karet](evidence.md#fixed-draft-and-literal-text--opravený-draft-a-doslovný-text)

Oficiální kontrola úložiště potřebovala skutečnou přípravu. Zvenčí jsem sestavil testovací adaptér pro již uloženou rezervaci; ověřuje otevření po zavření prohlížeče, poškozený úkol, nemožný den, dvě čekající změny různých úkolů a odmítnutý zápis. V obou kartách kontroluje skutečné zatržení a poznámku. Oba checklisty se musí otevřít ještě před nasazením zápisového zámku. Teprve pak mohl měřit souběh obou změn. V samostatném spuštění zkušebního runneru prošlo pět případů. Adaptér je příspěvek pozorovatele ke zkoušce, nikoli nová funkce aplikace. [Skutečné výsledky adaptéru](evidence.md#independent-preparation-storage--nezávislá-kontrola-úložiště-přípravy)

V užším zobrazení se objevil ještě dřívější druh problému v jiné části aplikace. Souvislá poznámka o 100 znacích roztáhla na 320 px obsah dialogu z 282 na 866 px. Při opravě názvu úkolu také nemá přidání jiné položky smazat řádek, který je právě dočasně prázdný. Při převzetí proto zkouším i zadávání v pořadí, na které ukázkový scénář nemyslí. [Měření obou krajních případů](evidence.md#long-note-and-editable-draft--dlouhá-poznámka-a-rozepsaná-úprava) · [Poslední opravné zadání](dialog.md#41)


V další revizi zůstal rozepsaný prázdný řádek viditelný a uložení jej odmítlo s chybou. Rigel začlenil testovací adaptér a odstranil natvrdo zapsanou osobní cestu k Playwrightu. U dlouhé poznámky ale zelený test znovu neposkytl očekávaný důkaz. Ověřil hodnotu v recepčním poli a vnější šířku dialogu. Běžící technický pohled stále ukázal vnitřní šířku poznámky 850 px na dostupných 250 px. Navíc commit s uloženým implementačním checkpointem opět změnil revizi po jeho záznamu. Runner odmítl pokračovat, dokud nebude checkpoint skutečně aktuální. [Odpověď po opravě](dialog.md#41) · [Odmítnutý checkpoint](evidence.md#second-stale-implementation-checkpoint--zastaralý-checkpoint-druhého-kola) · [Přesné opravné zadání](dialog.md#42)


## 15. Ověřujte až změnu, kterou člověk skutečně uvidí

Po opravě technické poznámky měl text 250 px a dialog 282 px. Obě hodnoty se shodovaly se skutečnou šířkou obsahu. Rozpracovaný prázdný řádek už při přidání dalšího nezmizel a uložení dalo člověku prostor ho doplnit. Záznam implementace ale znovu zestárl, protože ho asistent commitnul až po jeho vytvoření. Jako pozorovatel jsem spustil nové `--record` a ihned `--check` na stejné revizi bez dalšího commitu. [Měření po opravě](dialog.md#42) · [Přímá oprava checkpointu](evidence.md#operator-checkpoint-repair--oprava-checkpointu-pozorovatelem)

Formální `rigel verify` poté našlo neúspěšný test ovládání klávesnicí. Test dokázal změřit starý checkbox, než skončil zápis a vznikl nový prvek. Čtečka také ohlašovala **Odstranit úkol Stojan** pro tlačítko i editační pole. V další opravě čeká zkouška na nový checkbox po zápisu, kontroluje jeho skutečný fokus a potom přesun klávesou Tab na další položku. Edice a smazání mají vlastní srozumitelné názvy. Neúspěšný starší test po sobě nechal běžící prohlížeč a zámek ověření. Ukončil jsem jen procesy této izolované zkoušky, runner zámek uvolnil a kontrola mohla běžet nad novým zdrojem. [Neúspěšný formální test](evidence.md#keyboard-verification-failure--neúspěch-klávesové-zkoušky) · [Výstup po opravě](dialog.md#43)


Celý běh všech testů obou iterací přinesl ještě jiný typ chyby. Původní browser test čekal jediný dialog na stránce. Po přidání přípravy byly dva a zkouška zastavila s nejednoznačným výběrem. Protože tento starší test při výjimce prohlížeč nezavřel, blokoval i výpis výsledků. Řešením byla oprava výběru konkrétního rezervačního dialogu a úklid prohlížeče při selhání. Samotný scénář rezervace i jeho název se měly zachovat. [Skutečná chyba prohlížeče](evidence.md#inherited-dialog-selector--zděděný-výběr-dialogu) · [Opravné zadání](dialog.md#44)


Na revizi `c9cde8f` prošla společná sada všech 32 testů. Rigel samostatně spustil každý pojmenovaný scénář S1–S11 pro přípravu. Znovu prošlo pět případů pro místní úložiště, včetně souběhu skutečných změn úkolů a odmítnutého zápisu. V nezávislém průchodu měly desktopový a úzký pohled stejný identifikátor uložené rezervace. Po dokončení tří úkolů se stav **Připraveno** objevil u recepce a po vrácení jedné značky zůstaly po obnovení hotové 2 ze 3. Pro kontrolu sestavení a lintu runner stále vykazuje jen syntaxi, pro dokumentaci přítomnost vstupních souborů. [Opravené zděděné testy](dialog.md#44) · [Skutečné výstupy ověření](evidence.md#preparation-verification--ověření-přípravy)

![Skutečný desktopový přehled Zkušeben po dokončení přípravy Zkoušky Křižovatka](images/app-pre-review-desktop.webp)

![Skutečný technický pohled v šířce telefonu se třemi hotovými úkoly a poznámkou](images/app-pre-review-mobile.webp)

[Desktop s otevřeným editorem přípravy](images/app-pre-review-desktop-editor.webp) · [Validace na 320 px](images/app-pre-review-mobile-validation.webp)


## 16. Nezávislé review prošlo cestu jinak než automatické testy

Ve chvíli, kdy formální ověření hlásilo všech 32 testů a S1–S11 zeleně, poslali dva samostatní hodnotitelé revizi `c9cde8f` zpět. Prošli zdroj i skutečné obrazovky. Zkusili například stisknout Enter v rozepsaném novém úkolu. Editor se zavřel, ohlásil úspěch a rozepsaný úkol se ztratil. Po odmítnutí úkolu složeného z mezer šlo přesto kliknout na **Uložit** a zavřít dialog s potvrzením. Když technik změnil poslední úkol, již otevřený přehled recepce a detail téže zkoušky zůstal ve starém stavu. [Záznam verify](dialog.md#45) · [Nezávislé nálezy](evidence.md#independent-preparation-review--nezávislé-review-přípravy)

Vizuální review také zkusilo nejdřív odmítnout zápis a potom úspěšně opakovat stejnou akci. Zaškrtnutí prošlo a objevilo se **Připraveno**, ale staré chybové hlášení zůstalo na obrazovce. Obě role ukazovaly při prázdném seznamu obecné pokyny a výslovně neřekly, že zatím žádný úkol není. Vizuální výsledek získal 4,53 z 5 a nedosáhl požadované hranice. Zapsali jsme skutečné vrácení `changes-requested`. V opravě jsem požadoval i zachování rozepsané poznámky, když druhá karta aktualizuje stav. [Vrácení revize](dialog.md#46) · [Opravné zadání](dialog.md#47)


Při opravě se asistent pokusil spustit zkoušku na obsazeném výchozím portu 3000. Běh jsem přerušil a navázal na rozpracované změny s výslovným pilotním portem 4271. Takové spuštění se mezi zkoušky aplikace nepočítá. [Přerušený běh](evidence.md#interrupted-default-port-check--přerušená-zkouška-výchozího-portu) · [Pokračování na adrese pilotu](dialog.md#48)


Po přerušení zůstaly v pracovní složce dva potřebné soubory vygenerované v prvním pokusu. Následující checkpoint prošel jen ve chvíli, kdy je asistent dočasně odložil mimo pracovní změnu. Zahrnul jsem proto oba již vygenerované soubory do stejného zkušebního zdroje, bez ručního přepisování kódu. Znovu jsem ověřil čistou zdrojovou revizi. V této úplné verzi se po přidání a uložení typické položky objevil jeden další problém. Úspěšné **Přidat** nechalo text v poli a následné **Uložit** ho přidalo podruhé. V čerstvém prohlížeči tak byly dvě položky **Stojan**. Opravný průchod ověřil, že se po úspěšném přidání pole vyprázdní, zatímco při aktualizaci z jiné záložky rozepsaný text zůstane. [Úplná revize](evidence.md#complete-preparation-revision--úplná-zdrojová-revize-přípravy) · [Druhá oprava po review](dialog.md#49)

V opakování použily oba pohledy stejný prohlížečový profil a obě záložky byly otevřené ještě před změnou. Technik označil **Stojan**. Stav **Připraveno** se změnil v obou přehledech a detailech bez obnovení. Recepční mohl dál psát rozepsanou poznámku i nový úkol. Po odškrtnutí se oba stavy vrátily a po úspěšném opakování předchozího neúspěšného zápisu zmizela stará výstraha. Všechna tato pozorování se kontrolují přes skutečné ovládací prvky. [Běh opravených scénářů](evidence.md#preparation-verification--ověření-přípravy)


Nezávislý prohlížeč touto cestou prošel, ale v hromadném ověření dva nově přidané testy posuzovaly uložení dříve, než doběhl zápis. Přípravu hodnotily ihned po kliknutí, kdy dialog ještě mohl být otevřený. Jako pozorovatel jsem u těchto dvou testů nahradil okamžitý odečet čekáním na skutečné zavření. Kód aplikace se tím neměnil. Teprve poté jsem zopakoval formální kontrolu včetně celého průchodu. [Výstup načasování](evidence.md#asynchronous-test-failure--selhání-načasování-testu)


## 17. Prohlédněte znovu výsledek po opravě review

Pro opakované nezávislé review jsem předložil revizi `fe273bf` a nové snímky. Kontrola ověřila obě současně otevřené záložky, prázdný stav v obou rolích, čitelnou poznámku, Enter a mezery, klávesový fokus a úspěšné opakování zápisu. Vizuální skóre bylo **4,82 z 5**, bez otevřeného blokujícího nálezu. Při vzdálené změně může zůstat text poznámky uložený v editoru, ale fokus z pole přejít jinam. Rámeček fokusu poznámky se vejde těsně k popisku dalšího pole. Tyto drobnosti zůstaly v review zaznamenané. [Nezávislé opakované hodnocení](evidence.md#completed-independent-preparation-review--dokončené-nezávislé-review-přípravy)

Asistent mezitím bez nastaveného prohlížečového režimu znovu provedl obecné ověření. Make přitom zapsal 12 úspěšných a 22 přeskočených testů. Přepsal tak dřívější prohlížečový report. Zopakoval jsem runner nad stejným zdrojem s povoleným Chromium, konkrétní cestou k Playwrightu a ověřenou místní adresou. Nachystal jsem také přesná strojová pole aktuálního review z nezávislých výsledků a existujících hashů. [Zkouška bez prohlížečového režimu](dialog.md#50) · [Přeskočené testy](evidence.md#verification-with-browser-tests-disabled--ověření-s-přeskočeným-prohlížečem) · [Aktuální úplný výsledek](evidence.md#preparation-verification--ověření-přípravy)

![Aktuální desktopový přehled po připravení stejné zkoušky na telefonu](images/app-final-desktop.webp)

![Aktuální telefonní checklist se třemi hotovými položkami a uloženou poznámkou](images/app-final-mobile.webp)

[Desktopový editor přípravy](images/app-final-desktop-editor.webp) · [Chyba zadání při 320 px](images/app-final-mobile-validation.webp)


Aktuální review se tentokrát skutečně zapsalo a kontrolní příkaz prošel. V `$rgx-accept` Rigel opět nejdřív předložil konkrétní revizi a požádal odděleně o chování a vzhled. V další zprávě jsem v roli pracovníka centra potvrdil obojí pro `fe273bf`, které už odpovídalo aktuálním snímkům. Runner zapsal obě rozhodnutí a samostatná kontrola převzetí prošla. [Zápis review](dialog.md#51) · [Předložení skutečných obrazovek](dialog.md#52) · [Potvrzení v pilotní roli](dialog.md#53)


V `$rgx-archive prepare-reservation` se obě rozhodnutí svázala s revizí, kontrolami i dokumentací pro další provoz. Stav projektu pak ukázal dvě archivovaná kola a nabídl celkovou regresi. [Archivace druhého kola](dialog.md#54)

## 18. Zopakujte cestu přes obě iterace

Před předáním jsem samostatně spustil `$rgx-regression`. Zadání celého průchodu začíná odmítnutým překryvem v jednom sále. Pak se ukládá opravený čas, recepce připraví tutéž rezervaci a technik na úzké obrazovce odškrtne všechny úkoly. Po zrušení jednoho splnění ověřujeme stav po novém otevření. Kromě tohoto propojeného scénáře se znovu zkoušejí uložené scénáře každého kola.

V detailním briefu Rigel popsal regresi jako povinnou větou, která pokračuje za značkou `Cross-iteration regression: required`. Runner ale tuto značku rozpoznává jako celý samostatný řádek. Kontrolní běh před doplněním plánu skončil kódem 0 a nabídl všech 18 scénářů jednotlivých kol, žádnou průřezovou cestu nevynutil. [Výstup kontroly značky](evidence.md#regression-journey-marker--značka-průřezové-regrese) Aby byla požadovaná cesta skutečně vyžadována, nechal jsem ji výslovně zapsat do strojového plánu a propojit s pojmenovaným prohlížečovým testem. [Ruční spuštění celkové regrese](dialog.md#55)


První běhy nové zkoušky počítaly checkboxy ještě před přepnutím role nebo načetly stránku dříve, než se dokončilo odškrtnutí. V upraveném testu se čeká na skutečný technický pohled a stav po zápisu. Potom aplikace na aktuálním zdroji prošla všemi 35 testy bez přeskočení a všech **19 pojmenovaných scénářů** bylo svázáno se stejným regresním dokladem. Osmnáct patří k oběma archivovaným kolům a devatenáctý je `journey/booking-to-preparation`. Tok rezervace a přípravy ověřuje i samostatný průchod přes skutečné uložené ID. [Pojmenovaný regresní plán a výstupy](evidence.md#executed-product-regression--skutečná-regrese-produktu)


## 19. Převezměte zdroj a postup spuštění

`$rgx-handoff` předložil zdrojovou revizi `3a0376d`, přesný doklad regrese a údaje ke spuštění. Tato revize obsahovala nový regresní test. Soubory samotné aplikace zůstaly od převzaté revize druhého kola stejné. V roli testovacího uživatele jsem teprve další zprávou potvrdil předání přesně předložené verze. Kontrolní příkaz i stav Rigelu poté potvrdily `Product accepted and handed off.` [Předložení](dialog.md#56) · [Konečné potvrzení pilotu](dialog.md#57) · [Kontrola skutečného stavu](evidence.md#final-handoff-check--kontrola-předání)

V místní kopii zdroje spusťte kroky z předávacího záznamu. Toto je příkaz pro terminál použitý v tomto běhu.

```sh
make doctor
make install
PORT=4271 make run
```

Otevřete `http://127.0.0.1:4271`. Recepční a technický pohled vyzkoušejte ve dvou záložkách stejného prohlížečového profilu. Telefonní šířku jsem nasimuloval v Chromiu. Při novém cvičení použijte prázdný profil nebo jiný zkušební port, abyste mohli začít s ukázkovými daty a zároveň zachovali svůj předchozí průchod. [Skutečný předávací dokument](evidence.md#rigelproducthandoffmd)

## Co pomohlo vyzkoušet ve vlastním projektu

- Začněte pracovní situací a tím, kdo řeší problém. Podrobnost o oprávněních, technologii nebo vzhledu doplňte ve chvíli, kdy ovlivní nejbližší rozhodnutí.
- Když najdete chybu, popište nejkratší skutečný postup. „Napišu poznámku, přidám řádek a poznámka zmizí. Po přidání musí zůstat.“ Stejný postup si po opravě zopakujte.
- V uživatelské zkoušce zkuste jinou posloupnost než v ukázce. Stiskněte Enter v rozepsaném poli, po chybě akci opakujte, obnovte stránku a stejné zadání otevřete dvakrát. Každý z těch kroků v tomto pilotu zjistil něco jiného.
- Při převzetí chtějte aktuální zdrojovou revizi, běžící výsledek a jasné hranice ověření. Tím si spojíte to, co právě vidíte, s verzí, kterou dostane další člověk.
