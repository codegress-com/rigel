[Rigel](../../README.md) · [Podrobný průchod](workbook-cs.md) · [English](visual-rework.md)

# Jak se změnil vzhled evidence oprav

Revize `31ec86b` prošla dohodnutými provozními zkouškami. Po zhlédnutí výsledku autor projektu vzhled odmítl. Dřívější vizuální review ho sice hodnotilo jako vyhovující, ale jeho skóre neodráželo toto rozhodnutí. Výukový běh zůstává zachovaný včetně obou skutečností.

## Srovnání na stejných datech

Oba snímky vznikly v Chromiu při šířce 1280 px. V obou je stejných pět smyšlených oprav, z toho dvě hotové. První je původní revize. Druhý je pozdější vizuální přepracování workshopu, místní revize `b42f9b1`. Změnu jsem provedl po zpětné vazbě a prohlédl v běžící aplikaci.

**Původní verze**

![Původní seznam oprav při šířce 1280 px a stejných pěti položkách](images/rework-original-desktop.webp)

**Vizuální přepracování**

![Přepracovaný seznam oprav při šířce 1280 px se čtyřmi pojmenovanými sloupci a integrovaným hledáním](images/rework-desktop.webp)

| Co brzdilo práci | Jak se změnila obrazovka | Jak si to ověřit |
| --- | --- | --- |
| Bez nadpisů sloupců je pomalejší spojit kontakt, stav a akci. | Společná tabulková osnova se čtyřmi sloupci a předmětem opravy jako hlavním textem položky. | Na dvou podobných řádcích najděte správnou věc a její stav bez čtení všech buněk. |
| Hledání působilo odděleně od seznamu. | Pole hledání a aktuální počet výsledků patří do stejné oblasti jako seznam. | Vyhledejte „kávovar“, potom nesmyslný text. Počty i prázdný stav odpovídají obsahu. |
| Na úzké obrazovce se údaje a tlačítka rozpadaly do dlouhého sloupce. | Stav stojí vedle předmětu. Kontakt a akce mají stabilní místo. Formulář má popisky, chyby u polí a zřetelné uložení. | Při šířce 390 px otevřete formulář a zkuste uložit prázdný. |
| V původní obrazovce bylo obtížnější odlišit vytvoření od běžné akce na řádku. | **Přidat věc** má hlavní barvu a dokončení jedné věci méně výrazné tlačítko. | Dokončete kávovar. Vedlejší položky zůstanou beze změny. |

[Přepracovaný seznam na telefonu](images/rework-mobile.webp) · [Přepracovaný formulář s chybou na telefonu](images/rework-mobile-form.webp)

## Co bylo znovu ověřeno

- `make verify` spustil 12 testů. Chování po běžném startu ověřily samostatné zkoušky v prohlížeči.
- V Chromiu prošlo všech pět existujících případů úložiště. Zopakoval jsem prázdný formulář, hledání, potvrzení dokončení, obnovu stejného profilu, souběh otevřených karet a úspěšné opakování po vynucené chybě zápisu.
- Šířky 320, 390, 768, 1024 a 1280 px prošly bez vodorovného přetékání nebo chyb stránky. Prázdný formulář vždy přesunul fokus k prvnímu poli. Pro srovnání jsem zachytil oba běhy se stejnými pěti záznamy.

Přepracovaná revize čeká na rozhodnutí o vzhledu. Původní předání je doložené pro revizi `31ec86b`.

## Změna v Rigelu

Po této zpětné vazbě vznikl návrh úpravy workflow v [samostatném PR](https://github.com/codegress-com/rigel/pull/21). Při vizuální změně v režimu kontroly designu vypíše představení k převzetí skutečné snímky po cílech a stavech. Rigel odmítne zapsat nové převzetí, dokud není zvlášť zaznamenané výslovné přijetí vzhledu a důkaz, který uživatel viděl. Implementační postup žádá zkalibrovat první funkční obrazovku a opravit vizuální potíže dřív, než se rozšíří zbytek.

Na záznamech kopie původního pilotu příkaz vypsal všech 12 skutečných snímků a zastavil pokus o nové převzetí bez pole `Visual decision` návratovým kódem 2. Kontrola původního archivovaného předání nadále prošla. Automatická kontrola ověřuje přítomnost rozhodnutí a důkazů. O vzhledu rozhoduje člověk po prohlédnutí obrazovky.
