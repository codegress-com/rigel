[Rigel](../../README.md) · [English](README.md) · [Původní přepis chatu](chat-log.md)

# Od papírových lístků k přehledu oprav

[Přečtěte si podrobný průchod se skutečnými rozhodnutími, chybami a výstupy každé fáze](workbook-cs.md)

Tento návod zachycuje běh Rigelu od prázdné složky. V chatu jsem vystupoval jako člověk z opravárenské dílny. Začal jsem jedinou větou a další informace jsem doplňoval podle otázek. Celý původní přepis je odkázaný nahoře.

**V tomto návodu**

[1. Instalace a první příkaz](#1-instalace-a-první-příkaz) · [2. První věta a následné otázky](#2-první-věta-a-následné-otázky) · [3. Návrh nejdřív vyzkoušejte](#3-návrh-nejdřív-vyzkoušejte) · [4. Domluvte jeden užitečný výsledek a chyby](#4-domluvte-jeden-užitečný-výsledek-a-chyby) · [5. Převod schválené specifikace na postup práce](#5-převod-schválené-specifikace-na-postup-práce) · [6. Otevřete běžící aplikaci normálním způsobem](#6-otevřete-běžící-aplikaci-normálním-způsobem) · [7. Zjistěte, co přesně prošlo](#7-zjistěte-co-přesně-prošlo) · [8. Ověřte jednu přesnou verzi](#8-ověřte-jednu-přesnou-verzi) · [9. Požádejte o nezávislou kontrolu](#9-požádejte-o-nezávislou-kontrolu) · [10. Převezměte výsledek iterace a uzavřete ji](#10-převezměte-výsledek-iterace-a-uzavřete-ji) · [11. Zopakujte zkoušky na celé aplikaci](#11-zopakujte-zkoušky-na-celé-aplikaci) · [12. Převezměte konkrétní verzi a návod](#12-převezměte-konkrétní-verzi-a-návod)

## 1. Instalace a první příkaz

Otevřete místní relaci v Codexu nebo Claude Code. Na macOS nebo Linuxu otevřete Terminál, ve Windows použijte pro celý postup WSL. Pro webovou aplikaci potřebujete Node.js 22, Python 3.11 nebo novější, Git a Make. Všechno nastavte v prostředí, ve kterém pracuje asistent. [Podrobná instalace](../install.md) popisuje npm, instalaci bez npm i přípravu prohlížeče pro náhledy.

Běžná instalace a kontrola v terminálu:

```sh
npx --yes @codegress/rigel@latest setup
rigel contract 2
```

Očekávejte `Rigel workflow contract: 2`. V asistentovi otevřete novou místní relaci v prázdné složce aplikace. Dovednost spustíte v chatu. Vyberte ji z nabídky, napište `$rgx-init` v Codexu nebo `/rgx-init` v Claude Code.

**Co se stalo v našem běhu:** Po `$rgx-init` asistent hlásil, že příkaz `contract` není dostupný, a zastavil se. V jeho terminálu se spouštěla starší instalace. Po nastavení cesty k aktuálnímu Rigelu a opakování příkazu asistent připravil složku a nabídl `$rgx-new`. Když vám kontrola funguje v běžném terminálu, ale selže v chatu, ověřte ji také v terminálu asistenta.

## 2. První věta a následné otázky

> **Já:** Vedeme v opravárenské dílně příjem věcí na papíře. Potřebuju mít přehled, co lidé přinesli a jestli už je to k vyzvednutí.
>
> **Asistent:** Jaké údaje chcete při příjmu zapisovat?
>
> **Já:** Jméno nebo přezdívka, popis věci a stav stačí. Kontakt je volitelný. Cenu ani termín teď řešit nepotřebuju.

Podle nabídnutého dalšího kroku jsem spustil `$rgx-brief`. Asistent se doptal, kdo smí aplikaci používat a vidět údaje zákazníků. Odpověděl jsem, že jen lidé z dílny u jednoho počítače, bez přístupu zvenku a v první verzi bez účtů.

![Snímek vykreslený z původní konverzace o údajích při příjmu](images/live-chat.webp)

Rigel uložil úvodní zadání, podrobný brief a rozhodnutí o místním přístupu. Zkontrolujte, že záznam zachoval i to, co jste výslovně odložili. Skutečné jméno nebo telefon může být citlivý údaj. Při vývoji a zkoušení použijte smyšlené údaje.

[Ukázky skutečného briefu a rozhodnutí](live-outputs.md)

## 3. Návrh nejdřív vyzkoušejte

Požádal jsem Rigel o návrh bez vlastního loga a barev. Obsluha má na první pohled vidět stav každé věci. První pokus o vykreslení se zastavil, protože chyběly skutečné snímky srovnávacích rozhraní. Přidal jsem čtyři skutečné reference a příkaz, který asistent vypsal, jsem spustil v běžném terminálu. Prostředí asistenta totiž nemohlo otevřít místní webový port.

První opakování našlo nefunkční kontrolu obsahu, druhé zkoušelo sledovat tři věci najednou a třetí ukázalo, že po kliknutí na **Hotovo** se nic nezmění. Vrátil jsem přesný výstup a popsal akci, kterou chci zkusit. Po opravách vykreslení vypsalo `Verified captures` a vytvořilo záznam o ověření.

Nezávislá kontrola našla další mezery. Po označení opravy za hotovou zůstávalo tlačítko aktivní, hledání ani filtr nereagovaly, jedna varianta vynechala údaje o kontaktu a v režimu telefonu se stránka chovala jako při šířce 980 px. Požádal jsem o opravy a výběr vzhledu nechal otevřený. Potvrzení z vykreslovače dokládá, že proběhly jeho kontroly. Pořád je potřeba projít skutečnou činnost uživatele a porovnat ji s dohodnutým zadáním.

Poslední pokus o vykreslení opraveného konceptu opět selhal. Výběr jsem výslovně odložil a požádal o nezávislou kontrolu skutečné aplikace před převzetím.

![Pracovní snímek neschváleného srovnávacího návrhu výdejny oprav](images/live-concept.webp)


## 4. Domluvte jeden užitečný výsledek a chyby

V `$rgx-roadmap` jsem požádal o jedno souvislé kolo: přijmout věc, najít ji a označit za hotovou. Rigel navrhl jednoduchý webový profil `web/vanilla` a jednu iteraci **Přijetí a dokončení opravy**. Před schválením ověřil startovací profil. Roadmapu jsem potvrdil a spustil `$rgx-spec`.

> **Asistent:** Mají přijaté věci zůstat uložené i po zavření a znovuotevření aplikace?
>
> **Já:** Ano, po zavření a znovuotevření musí seznam zůstat. Uložení má být jen na tomhle počítači, bez účtů a bez přístupu zvenku. Chci zkusit i prázdný formulář a najít jednu věc, aniž to ovlivní ostatní.

Specifikace přidala případy neúspěšného uložení a konfliktu starého zápisu. Z obecného zadání tak vznikly konkrétní zkoušky. Po odeslání prázdného formuláře se nesmí objevit nová oprava. Při hledání „kávovar“ má zůstat jen odpovídající položka. Také pro tuto část jsem výslovně potvrdil, že se bude hodnotit až běžící aplikace.

## 5. Převod schválené specifikace na postup práce

Po zapsání vizuálního rozhodnutí Rigel předložil nový otisk specifikace. Výslovně jsem schválil verzi zobrazenou v chatu. **Schválení specifikace** umožní vytvořit plán. **Převzetí** přijde až po zkoušce aplikace a kontrole výsledků.

Spustil jsem `$rgx-plan`. Plán zvlášť řeší založení webu, místní ukládání, příjem a hledání, úzké zobrazení, testy a dokumentaci. Zeptejte se, který úkol a test ověřuje důležitý požadavek. Tady má svůj případ prázdný formulář, neúspěšný zápis i konflikt se starší úpravou. Když asistent řekne „testy prošly“, víte, kde najít konkrétní zkoušku.

První pokus přes `$rgx-implement` jsem přerušil. Prostředí asistenta nemohlo založit Git a následně odmítlo několik zápisů souborů. Stejné založení projektu a předběžnou kontrolu jsem spustil v běžném terminálu a znovu otevřel asistenta přímo ve složce projektu se stejnou schválenou specifikací a plánem.

~~~sh
rigel scaffold core-repair-flow
make doctor
make install
rigel readiness
~~~

Když relaci potřebujete restartovat, otevřete stejnou složku a ověřte stav přes `rgx-status`. Schválené zadání a plán nechte na místě, aby na ně asistent mohl navázat.

## 6. Otevřete běžící aplikaci normálním způsobem

Druhý pokus přes `$rgx-implement` hlásil sedm úspěšných testů. Aplikaci jsem otevřel přes `make run`, stejně jako pozdější obsluha v dílně. Stránka byla bez stylů a **Přidat věc** nereagovalo. Prohlížeč zobrazil hlavní stránku i hlavní skript, ale dva další soubory vrátily chybu HTTP 404.

![První spuštěná verze bez stylů a s nefunkční akcí Přidat věc](images/live-broken-start.webp)

> Server mi běží v běžném Terminálu, ale stránka je bez stylů a Přidat věc nereaguje. Prohlížeč pro storage.js a styles.css ukazuje 404, i když automatické testy prošly. Prosím oprav skutečné spuštění z make run a přidej zkoušku, která by takovou chybu zachytila.

Asistent oba soubory doplnil do seznamu, odkud je server obsluhuje, a přidal automatickou kontrolu těchto cest. Po restartu už šlo přidat opravu, najít právě jeden výsledek, dokončit jen tento záznam a najít ho i po zavření a znovuotevření prohlížeče. Na šířce 390 px nebylo nutné posouvat do strany.

Zkusil jsem také dokončení klávesou **Enter**. Fokus spadl zpět na stránku. Záměrně poškozený ukázkový záznam s nemožným datem 31. února se přesto zobrazil bez varování. Stránka se navíc prohlašovala za anglickou, i když bylo rozhraní české. Tato tři zjištění jsem poslal do dalšího kola implementace.

## 7. Zjistěte, co přesně prošlo

Příkaz Rigelu pro ověření dat v prohlížeči potřebuje testovací soubor uložený ve zdrojové revizi. První odpověď uváděla místo cesty nesprávně `browser-local`. Po vytvoření `tests/browser-storage.cjs` jsem mohl zkoušet znovuotevření, poškozený zápis, nemožné datum, souběžné ukládání a vynucenou chybu zápisu. Několik opakování odhalilo chyby v očekáváních samotného adaptéru. Například zobrazení chyby při uložení počítal mezi změny uložených dat.

V prohlížeči nakonec prošlo všech pět případů úložiště. Pak jsem na stejné stránce zkusil přidat dvě opravy po sobě. To pořád nefungovalo: po uložení první zůstal nově otevřený formulář zamčený. Nezávislá kontrola navíc zjistila, že po chybě změny stavu zmizel celý seznam i po úspěšném opakování. Vedle prvního úspěchu bylo potřeba zkusit i další činnost a zotavení po chybě.

Při zkoušení vlastního projektu si položte tři otázky. Ověřil test běžící obrazovku, nebo jen jednu funkci v kódu? Zachová chyba původní data? Zvládnu po ní bez restartu udělat další krok?

## 8. Ověřte jednu přesnou verzi

Aplikaci jsem uložil jako místní revizi `31ec86b`. Na této verzi Rigel zaznamenal 12 testů v `make verify`, pět skutečných zkoušek úložiště v prohlížeči a výsledky S1–S8. Spustil jsem `$rgx-verify core-repair-flow` a požádal o zapsání výsledků a omezení do `verification.md`. Záznam ověření patří konkrétní verzi kódu. Po následné změně je potřeba zkoušky zopakovat.

![Desktopová verze s dokončenou opravou a zobrazeným potvrzením](images/live-confirmation.webp)

![Úzká verze po obnovení stránky se stále uloženou dokončenou opravou](images/live-reopened.webp)

Automatická kontrola sestavení a lintu ověřila syntax uvedených souborů. Kontrola dokumentace ověřila, že očekávané vstupní soubory mají obsah. Široké a úzké zobrazení jsme zkoušeli v Chromiu. Oznámení změny stavu jsme ověřili v jeho stromu přístupnosti. Výstup hlasové čtečky nebyl součástí zkoušky. Když asistent hlásí „prošlo“, ptejte se, jaký přesně byl rozsah.

## 9. Požádejte o nezávislou kontrolu

V `$rgx-review core-repair-flow` jsem předal výsledky dvou nezávislých kontrol stejné revize. Kontrola kódu si zopakovala souběh otevřených karet, rychlé uložení dvou věcí a nový pokus po chybě zápisu. Vizuální kontrola prošla všech 12 skutečných snímků širokého a úzkého zobrazení. Žádné závažné zjištění nezůstalo otevřené.

První odpověď v chatu tvrdila, že kontrolu Rigel úspěšně zaznamenal. Když jsem ověřil skutečný příkaz, skončil kódem 2 a odmítl zápis. Poslal jsem asistentovi přesnou hlášku. Opravil formát výsledku a doplnil vazby požadavků na zdrojové soubory. Teprve potom oba příkazy `rigel checkpoint core-repair-flow review --record` a `rigel checkpoint core-repair-flow review --check` skončily kódem 0. Při podobném rozporu požádejte asistenta, ať příkaz spustí znovu a ukáže výsledek.

[Záznam ověření a nezávislé kontroly](live-outputs.md)

## 10. Převezměte výsledek iterace a uzavřete ji

Přes `$rgx-accept core-repair-flow` jsem nejdřív požádal o přesnou revizi a seznam zkoušek. V další zprávě jsem stejnou revizi výslovně přijal. Uvedl jsem, co jsem zkusil v běžící aplikaci. Přidal jsem dvě opravy po sobě, našel a dokončil Petra, po znovuotevření záznam našel a po vynucené chybě zápisu úspěšně uložil zachovaný formulář. Rigel zapsal `acceptance.md` a potvrdil přijetí kontrolním příkazem.

Potom jsem spustil `$rgx-archive core-repair-flow`. Rigel uložil stav uzavřené iterace pro stejnou revizi a připojil `docs/operations.md`. Kořenový `README.md` zůstal ve zdrojovém kódu. Archiv přijal jako přílohu jen dokumenty ze složky `docs/`. Pro vlastní aplikaci si včas připravte v této složce návod ke spuštění a práci s daty.

## 11. Zopakujte zkoušky na celé aplikaci

Po archivaci jsem spustil `$rgx-regression`. Rigel znovu provedl projektové kontroly a všech osm archivovaných scénářů S1–S8 na stejné revizi. Teprve po záznamu výsledků s kontrolním dokladem doporučil `$rgx-handoff`. V tomto projektu byla jedna iterace. Pokud jich máte víc, projděte i jednu důležitou cestu, která jejich výsledky propojuje. Třeba vyhledejte starší záznam, který jste vytvořili před poslední změnou.

## 12. Převezměte konkrétní verzi a návod

Při `$rgx-handoff` jsem dostal revizi, návod ke spuštění a otisk předání. Potvrdil jsem tuto revizi a otisk až v další zprávě. Rigel předání zapsal a kontrolní příkaz i stav projektu ho potvrdily.

![Závěrečné potvrzení a odpověď Rigelu, snímek vykreslený z přepisu](images/live-handoff.webp)

Návod pro dílnu začíná příkazy `make doctor`, `make install` a `make run`. Výchozí adresa je `http://127.0.0.1:3000` na stejném počítači. Při zkoušce jsem použil jiný lokální port, 4197. Předání popisuje, kde zůstávají záznamy. Jsou v konkrétním profilu prohlížeče, bez zálohy aplikace. Smazáním dat webu o ně obsluha přijde. Takové omezení si s budoucím uživatelem vyjasněte nejpozději před potvrzením předání.

[Skutečné záznamy regrese a předání](live-outputs.md) · [Český přepis konverzace](chat-log.md) · [Zkrácený anglický překlad](chat-log-en.md)

[Starší výukový příklad: Výdejna vybavení](earlier-example-cs.md)
