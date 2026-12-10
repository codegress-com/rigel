[Rigel](../../README.md) · [English](earlier-example.md)

# Postavte si výdejnu vybavení

Projdete jednou aplikací od prvního rozhovoru až po předání. Dobrovolníci žádají o vybavení, koordinátor upravuje objednané množství a výdejna eviduje výdej i částečné vrácení. V každém ze tří kol si vyzkoušíte hotový kus aplikace.

**Kam dál:** [Instalace a otevření projektu](#1-instalace-a-otevření-projektu) · [Zadání](#2-popis-práce) · [Návrh a rozsah](#3-návrh-a-rozsah) · [Vývoj a převzetí](#4-vývoj-a-převzetí) · [Závěrečný test a předání](#5-závěrečný-test-a-předání) · [Jak pokračovat](#6-jak-pokračovat)

První věta zadání a výsledky pocházejí z pilotu Výdejna. Další zprávy můžete zkopírovat do svého rozhovoru. V pilotu jsme využili smyšlená data, jeden počítač a schválení v roli zadavatele. Snímky jsou z běžící aplikace.

## 1. Instalace a otevření projektu

Na macOS a Linuxu otevřete Terminál. Ve Windows pro tento návod použijte terminál Ubuntu v [prostředí WSL](https://learn.microsoft.com/cs-cz/windows/wsl/install). Ve stejném prostředí budete potřebovat [Node.js 22](https://nodejs.org/en/download), [Python 3.11 nebo novější](https://www.python.org/downloads/), Git a Make. Pro tento příklad zvolte alespoň Node.js 22.13 kvůli vestavěné podpoře SQLite. V Codexu nebo Claude Code otevřete místní relaci.

**V terminálu** spusťte instalaci a ověřte, že příkaz odpovídá tomuto návodu.

```sh
npx --yes @codegress/rigel@latest setup
rigel contract 2
```

Očekávejte `Rigel workflow contract: 2`. Pokud druhý příkaz chybí, otevřete nový terminál. Samostatný návod pokrývá [instalaci bez npm](../install.md#install-without-npm) i [jednorázovou přípravu prohlížeče pro náhledy](../install.md#set-up-the-preview-toolkit).

Založte prázdnou složku `equipment-desk` a otevřete ji v asistentovi. Po instalaci dovedností asistenta restartujte. Dovednost `rgx-init` spustíte **v chatu**. Vyberte ji z nabídky, v Codexu napište `$rgx-init` nebo v Claude Code `/rgx-init`. Stejně spustíte i další dovednosti v knize.

Spusťte `rgx-init`. Příkaz `rigel status` v terminálu z této složky má nyní ukázat `Next: /rgx-new`. V chatu můžete použít `rgx-status`.

## 2. Popis práce

Spusťte `rgx-new` a popište nápad jednou větou. Pilot začal takto:

> Chci v komunitní půjčovně rychle vědět, co je na příští akci volné, co už máme slíbené a co se ještě nevrátilo.

Počkejte, až se asistent doptá na obsluhu a její práci. Pak spusťte `rgx-brief`. Popište příklady a rozhodněte, co by si jinak mohl vyložit více způsoby.

> V pondělí rezervuju dva ze tří skládacích stolů. Druhá akce se s první časově překrývá a chce další dva. Ukaž, jak mě výdejna upozorní a jak můžu opravit počet bez ztráty zadaných dat.

> Den vrácení už se do rezervace nepočítá. Vydaný kus po termínu ale blokuje sklad, dokud se nevrátí. Potřebujeme evidovat částečná vrácení. Začněme s jedním místním koordinátorem a smyšlenými údaji.

V souboru `.rigel/brief.md` zkontrolujte cíl, v `.rigel/product/detail.md` konkrétní pravidla. Když asistent navrhne účty, e-maily nebo veřejný provoz, zeptejte se, který domluvený úkol to vyžaduje. Výslovně ujasněte přístup k datům a jejich umístění.

## 3. Návrh a rozsah

Spusťte `rgx-ui` pro celkový vzhled. Vysvětlete, co potřebuje obsluha udělat, i na telefonu.

> Chci vidět dostupnost a termín přímo u vybavení. Na úzké obrazovce má být další akce dostupná bez posouvání do strany. V návrzích použij stejnou rezervaci a stejný nedostatek vybavení.

Ptejte se, co vám jednotlivé návrhy usnadní. Vyberte ten, ve kterém najdete problém a dokážete ho opravit. Pak spusťte `rgx-roadmap` a potvrďte tři výsledky v tomto pořadí:

1. **Rezervace.** Zkontrolovat sklad a uložit rezervaci, která nepřekračuje kapacitu.
2. **Úpravy.** Změnit nebo zrušit rezervaci a po zrušení uvolnit sklad.
3. **Výdej.** Vydat vybavení, převzít část zpět a vidět kusy po termínu.

Pilot použil jednoduchý webový profil `web/vanilla`. Během plánování zkontrolujte navržené nástroje a předpoklady. V `.rigel/product/roadmap.json` najdete pořadí a návaznosti. Schvalte je, pokud odpovídají tomu, jak chcete výsledek zkoušet.

## 4. Vývoj a převzetí

### Rezervace skladu

1. **`rgx-spec`.** Bez identifikátoru vybere první připravenou část. Domluvte platnou rezervaci, chybné datum a překročení skladu při překryvu. Ujasněte, co se smí změnit při neúspěšném uložení.
2. **`rgx-ui` a pak `rgx-spec`.** Projděte konkrétní formulář a upozornění na nedostatek. Schvalte specifikaci až po sladění vzhledu a pravidel.
3. **`rgx-plan` a pak `rgx-implement`.** Zkontrolujte, že každý domluvený příklad má test. Pak spusťte vývoj první části.
4. **`rgx-verify` a pak `rgx-review`.** Ptejte se, co se ověřilo a na jaké verzi kódu. Nezávislá kontrola má projít požadavky, kód, testy i vzhled. Ptejte se i na vynechané kontroly. Po opravě spusťte ověření a kontrolu znovu.
5. **`rgx-accept` a pak `rgx-archive`.** V terminálu ve složce projektu spusťte `make run` a otevřete vypsanou adresu. Proveďte zkoušku níže. Přijměte výsledek, pokud funguje, a uzavřete kolo archivací. Po zkoušce zastavte aplikaci pomocí **Ctrl+C**.

**Zkuste sami.** Rezervujte dva ze tří stolů. Na stejné dny požádejte o další dva, potom snižte druhý požadavek na jeden kus a uložte. Obnovte stránku. Odmítnutý pokus se mezi rezervacemi nemá objevit. Opravená rezervace má zůstat.

![Běžící formulář vysvětluje překročení dostupné kapacity](images/depot-capacity.webp)

Specifikace pilotu popsala pod `S2` chybná data a nadlimitní souběžnou poptávku. Pod `S3` máme selhání zápisu do historie. Rozpracovaná rezervace v takovém případě nesmí snížit volnou kapacitu. První případ zkusíte v aplikaci. U druhého si nechte ukázat, jak test ověřil stav po chybě.

### Úpravy, výdej a vrácení

Po archivaci spusťte znovu `rgx-spec`. Pokud pracujete na více změnách najednou, uveďte název nebo ID. U každé části zopakujte postup od specifikace po archivaci.

- **Úpravy.** Otevřete stejnou rezervaci ve dvou kartách. Uložte změnu v první a zkuste uložit jinou změnu v druhé. Očekávejte zprávu o konfliktu a vlastní rozpracované údaje. Zrušte rezervaci a ověřte, že se kapacita uvolnila.
- **Výdej.** Vydejte dva stoly. Vraťte jeden, znovu otevřete rezervaci a vraťte druhý. Kontrolujte, kolik kusů chybí. Zkuste vrátit více kusů, než jste vydali. Aplikace má problém vysvětlit a zachovat počet kusů.

![Běžící mobilní pohled s výsledkem po vrácení vybavení](images/depot-return.webp)

## 5. Závěrečný test a předání

Po archivaci tří kol spusťte `rgx-regression`. Nechte ověřit jednu rezervaci od založení přes úpravu, výdej a částečný návrat až k uzavření. Porovnejte výsledek s dříve schválenými scénáři. V pilotu znovu prošlo 13 archivovaných scénářů a jedna souvislá cesta v širokém a úzkém okně Chromia. Pro svůj projekt si vyžádejte záznam skutečně provedených kontrol.

Spusťte `rgx-handoff`. Otevřete hotovou aplikaci a zkontrolujte verzi, postup spuštění, výsledky testů a omezení. Předávejte zdrojový kód, návod v `README.md` a provozní dokumentaci i záznam `.rigel/product/handoff.md`. Pilot je místní aplikace pro jednoho koordinátora se smyšlenými daty. Pro ostrý provoz zůstávají rozhodnutí o prostředí, datech a přístupu.

## 6. Jak pokračovat

- **Nevíte, kde jste skončili?** Otevřete stejnou složku a spusťte `rgx-status`. Zeptejte se na další příkaz a soubor nebo rozhodnutí, na které se čeká.
- **Měníte schválené chování?** Vraťte se k `rgx-spec`. Zadejte například: „Den vrácení se nově do kapacity počítá. Ukaž, které termíny, testy a obrazovky tím změníme.“
- **Chcete lepší reakci rozhraní?** Popište činnost a překážku. „Po opravě počtu zůstává stará chyba a nevím, jestli už je nová hodnota správně“ lze rovnou reprodukovat.
- **Asistent hlásí, že vše prošlo?** Vyžádejte si verzi kódu a rozsah testů, kontrol zranitelností a licencí. Pokud kontrola neproběhla nebo ověřuje jen zápis kódu, nechte to uvést u převzetí i předání.
- **Hledáte výstupy?** Specifikace, plán a revizi rozpracované části hledejte v `.rigel/changes/<id>/`, důkazy v `.rigel/reports/`, přijaté požadavky v `.rigel/specs/` a návody pro aplikaci v jejím vlastním `docs/`.

[Prohlédněte si výstupy ze skutečného pilotu](pilot-outputs.md)

[Podrobná instalace](../install.md) · [Řešení problémů](../troubleshooting.md) · [Přehled příkazů a výstupů](../workflow.md)
