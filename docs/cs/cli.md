[Rigel](../../README.md) · [Reference](reference.md) · [English](../en/cli.md)

# Příkazy Rigelu v terminálu

Pro běžnou práci použijte [dovednosti v chatu](reference.md). Tyto příkazy používají dovednosti i pokročilí uživatelé terminálu. Nápovědu k nainstalované verzi zobrazí `rigel -h`, `rigel --help` nebo `rigel COMMAND --help`. Hranaté závorky označují volitelný argument a čárky ve složených závorkách nebo svislá čára oddělují možnosti. Výchozí hodnota `--root` je aktuální složka. Příkazy pro schválení a záznam vyžadují odpovídající podklady.

## Instalace a zjištění stavu

### `rigel setup`

Nainstaluje CLI a dovednosti. Výchozí volba přidá dovednosti oběma hostům do domovské složky. Volba `--skills-only` vynechá CLI, `--skills-root` zvolí jinou základní složku a `--dry-run` zobrazí plán instalace.

```text
rigel setup [--agent agents|claude|both] [--skills-only] [--skills-root DIRECTORY] [--dry-run]
```

### `rigel install-skills`

Přidá dovednosti do určené složky. Volba `--dry-run` zobrazí plánované změny.

```text
rigel install-skills [--dry-run] destination
```

### `rigel contract`

Vypíše verzi smlouvy mezi CLI a dovednostmi, případně ověří zadanou verzi.

```text
rigel contract [required]
```

### `rigel doctor`

Zkontroluje místní nástroje a běhové prostředí projektu.

```text
rigel doctor [--root ROOT]
```

### `rigel profiles`

Vypíše dostupné profily technologií.

```text
rigel profiles
```

### `rigel guide`

Zobrazí příručku vybraného profilu.

```text
rigel guide profile
```

### `rigel validate-catalog`

Zkontroluje manifesty technologických profilů.

```text
rigel validate-catalog
```

### `rigel status`

Ukáže stav projektu a dostupný další krok.

```text
rigel status [root]
```

### `rigel preview-guide`

Vypíše pravidla pro místní náhled v prohlížeči.

```text
rigel preview-guide
```

### `rigel check-docs`

Prověří, zda má repozitář požadované vstupní stránky dokumentace.

```text
rigel check-docs [root]
```

### `rigel self-check`

Zkontroluje evidované závislosti samotného Rigelu v určené kategorii.

```text
rigel self-check {cve,licenses}
```

## Založení nebo převzetí projektu

### `rigel init`

Připraví pracovní prostor. Volitelný profil a parametry rozpracovaného zadání podporují starší způsob založení projektu.

```text
rigel init [--root ROOT] [--parent PARENT] [--draft DRAFT] [profile] [destination]
```

### `rigel onboard`

Připraví soubory Rigelu v existujícím projektu.

```text
rigel onboard [root]
```

### `rigel baseline`

Zobrazí nebo zaznamená zkontrolovaný výchozí stav existujícího projektu.

```text
rigel baseline [--root ROOT] [--record REVIEWED_DIGEST | --check]
```

### `rigel product`

Otevře vstupy pro vybranou fázi produktu.

```text
rigel product [--root ROOT] {new,brief,ui,roadmap,handoff}
```

### `rigel profile-preflight`

Vyhledá a prověří startovní projekt před schválením plánu. Výjimka k licenci vyžaduje důvod.

```text
rigel profile-preflight [--root ROOT] [--allow-license SPDX_ID] [--reason REASON] profile
```

### `rigel roadmap`

Zkontroluje nebo zaznamená plán produktu.

```text
rigel roadmap [--root ROOT] [--check | --record REVIEWED_DIGEST]
```

### `rigel scaffold`

Vytvoří aplikaci pro schválenou úvodní iteraci.

```text
rigel scaffold [--root ROOT] [id]
```

### `rigel context`

Ukáže vstupy a podmínky fáze. Volba `--json` vrátí strukturovaný výstup.

```text
rigel context
  [--root ROOT]
  [--json]
  {spec,ui,plan,implement,verify,review,accept,handoff,init,new,brief,roadmap,regression}
  [id]
```

### `rigel decisions`

Čte, ověřuje nebo upravuje evidenci rozhodnutí. Pole rozhodnutí patří k `--set` a parametr `--applies-to` lze opakovat.

```text
rigel decisions
  [--root ROOT]
  [--scope SCOPE]
  [--check | --set DECISION_ID]
  [--category {access,privacy,product}]
  [--status {open,assumed,confirmed,not-applicable}]
  [--statement STATEMENT]
  [--intent INTENT]
  [--access-mode {local-only,restricted,public}]
  [--applies-to APPLIES_TO]
```

## Plánování, implementace a ověření změny

### `rigel change`

Otevře návrh změny.

```text
rigel change [--root ROOT] id
```

### `rigel prepare`

Doplní chybějící pracovní dokumenty ze šablon.

```text
rigel prepare
  [--root ROOT]
  {draft,brand,onboarding,spec,ui,plan,implement,verify,review,accept,handoff}
  [id]
```

### `rigel checkpoint`

Zkontroluje nebo zaznamená vstupy a podklady pro fázi.

```text
rigel checkpoint [--root ROOT] (--record | --check) [id] {plan,implement,review,accept,handoff}
```

### `rigel approval`

Zobrazí, ověří nebo zaznamená vstupy schválené specifikace. Volba `--links` vypíše odkazy.

```text
rigel approval [--root ROOT] [--links] [--record REVIEWED_DIGEST | --check] [id]
```

### `rigel progress`

Zobrazí nebo změní stav úkolu v záznamu průběhu. Stavy jsou `pending`, `complete` a `blocked`.

```text
rigel progress [--root ROOT] [--set TASK STATE] [id]
```

### `rigel visual`

Zobrazí nebo vytvoří náhled, případně zaznamená rozhodnutí a podklady o vzhledu.

```text
rigel visual
  [--root ROOT]
  [--kind {first,scoped}]
  [--playwright PLAYWRIGHT] id
  {pending,none,deferred,selected,render,links,quality,command}
  [value]
```

### `rigel storage-check`

Ověří ukládání dat v prohlížeči pomocí zadaného adaptéru.

```text
rigel storage-check [--root ROOT] [--playwright PLAYWRIGHT] id url adapter
```

### `rigel source-recovery`

Zobrazí podklady k obnově pro zadané cesty zdrojového kódu.

```text
rigel source-recovery [--root ROOT] paths [paths ...]
```

### `rigel readiness`

Prověří nastavené seznamy závislostí podle pravidel projektu. Volba `--check` jen ověří platnost existujících výsledků.

```text
rigel readiness [--root ROOT] [--check]
```

### `rigel verify`

Spustí ověření nebo pomocí `--check` zkontroluje stávající záznam.

```text
rigel verify [--root ROOT] [--check] [id]
```

### `rigel scenario-run`

Spustí scénář a spojí výsledek s aktuálním ověřením. Za `--command` zadejte na konci příkaz i jeho argumenty.

```text
rigel scenario-run [--root ROOT] [--command ...] scope scenario
```

### `rigel present-acceptance`

Zobrazí podklady pro převzetí zkontrolované změny.

```text
rigel present-acceptance [--root ROOT] [id]
```

### `rigel archive`

Uzavře převzatou iteraci a zaznamená zadanou dokumentaci. Volbu `--doc` lze opakovat.

```text
rigel archive [--root ROOT] [--doc DOC] [id]
```

### `rigel regression`

Zobrazí, spustí nebo zaznamená regresní ověření aktuální revize produktu.

```text
rigel regression [--root ROOT] [--check | --record]
```

### `rigel product-handoff`

Zobrazí nebo zaznamená konečné předání produktu.

```text
rigel product-handoff [--root ROOT] [--check | --record REVIEWED_DIGEST]
```

## Příkazy Make

Ve vygenerovaném projektu můžete spustit `make help`, `make doctor`, `make install`, `make run` (také `make dev` a `make start`), `make build`, `make lint`, `make test`, `make docs`, `make cve` (také `make check-cve`), `make licenses` (také `make check-licenses`) a `make verify`. Expo přidává `make build-android` a `make build-ios`. Next.js přidává `make ui-init`. V převzatém projektu se řiďte jeho souborem Makefile a evidovaným rozsahem ověření.

Ve zdrojové složce Rigelu se základní příkazy Make vztahují na samotný Rigel. Příkazy `make run ARGS='profiles'` a `make dev ARGS='profiles'` volají CLI ze zdrojů. Příkaz `npm run test:package` otestuje balíček npm.
