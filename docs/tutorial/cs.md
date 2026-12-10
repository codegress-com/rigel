[Rigel](../../README.md) · [English](README.md) · [Původní přepis chatu](chat-log.md)

# Od papírových lístků k přehledu oprav

Tento návod zachycuje běh Rigelu od prázdné složky. V chatu jsem vystupoval jako člověk z opravárenské dílny. Začal jsem jedinou větou a další informace jsem doplňoval podle otázek. Celý původní přepis je odkázaný nahoře.

**V tomto návodu**

[1. Instalace a první příkaz](#1-instalace-a-první-příkaz) · [2. První věta a následné otázky](#2-první-věta-a-následné-otázky) · [3. Návrh nejdřív vyzkoušejte](#3-návrh-nejdřív-vyzkoušejte) · [4. Domluvte jeden užitečný výsledek a chyby](#4-domluvte-jeden-užitečný-výsledek-a-chyby) · [5. Převod schválené specifikace na postup práce](#5-převod-schválené-specifikace-na-postup-práce) · [6. Otevřete běžící aplikaci normálním způsobem](#6-otevřete-běžící-aplikaci-normálním-způsobem)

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

Živý pilot je zatím ve vývoji a ověřování. Tento záznam nyní končí před převzetím a předáním.

[Starší výukový příklad: Výdejna vybavení](earlier-example-cs.md)
