[Rigel](../../README.md) · [Dokumentace](README.md) · [English](../en/install.md)

# Nainstalujte Rigel

## Instalace pomocí asistenta

Otevřete místní relaci v Codexu, Claude Code nebo jiném asistentovi, který umí na vašem počítači spouštět příkazy. Zkopírujte celý blok a vložte ho do chatu asistenta.

```text
Nainstaluj Rigel na tento počítač a připoj ho k tomuto asistentovi. Zkontroluj operační
systém a dostupnost Node.js 22+, npm, Pythonu 3.11+, Gitu a Make. Pro celý postup na
Windows použij WSL a pracuj s asistentem, nástroji i projektem v tomto prostředí. Řekni
mi, pokud některý krok musím provést sám.

Spusť oficiální instalaci přes npm pro tohoto asistenta. Pro Codex použij npx --yes
@codegress/rigel@alfa setup --agent agents, pro Claude Code npx --yes
@codegress/rigel@alfa setup --agent claude. U jiného asistenta, který umí načíst
SKILL.md, použij oficiální balíček npm a spusť rigel install-skills s cestou ke složce
tohoto asistenta. Pokud dovednosti nepodporuje, řekni mi to. Když npm není k dispozici a
mám oficiální kopii Rigelu, použij její spouštěč v Pythonu a install-skills.

Ověř rigel contract 2 v novém terminálu. Napiš, kam se dovednosti uložily, jak asistenta
restartovat a jak v něm najít rgx-status. Po ověření instalace mi řekni, že dalším
krokem je rgx-init v prázdné složce aplikace. Projekt zatím nezakládej.
```

Pokud asistent nemůže spouštět místní příkazy nebo instalaci nedokončí, použijte níže uvedený postup pro terminál.

## Než začnete

Potřebujete [Node.js](https://nodejs.org/en/download) 22 nebo novější s npm a [Python](https://www.python.org/downloads/) 3.11 nebo novější. Pro tvorbu aplikace přidejte [Git](https://git-scm.com/install/) a Make. Ve Windows použijte pro celý postup [WSL](https://learn.microsoft.com/en-us/windows/wsl/install). Asistenta i složku aplikace otevřete uvnitř tohoto prostředí.

Na macOS a Linuxu otevřete Terminál, ve Windows PowerShell, nebo terminál Linuxu, pokud používáte WSL. Každý příkaz vložte samostatně a potvrďte klávesou **Enter**.

## Instalace přes npm

Značka `alfa` nainstaluje testovací vydání popsané v tomto návodu.

1. V terminálu spusťte:

   ```sh
   npx --yes @codegress/rigel@alfa setup
   ```

2. Otevřete nový terminál a spusťte `rigel contract 2`. Pokud příkaz projde, restartujte asistenta.
3. V chatu zkuste `$rgx-status` v Codexu nebo `/rgx-status` v Claude Code. Asistent by měl dovednost rozpoznat.

## Instalace ze zdrojů bez npm

Stáhněte nebo naklonujte repozitář pomocí účtu, který k němu má přístup. Na macOS, Linuxu nebo ve WSL otevřete terminál ve složce se zdrojovým kódem:

```sh
chmod +x ./bin/rigel
export PATH="$PWD/bin:$PATH"
rigel contract 2
rigel install-skills "$HOME/.agents/skills"
```

Pro Claude Code v posledním příkazu použijte `"$HOME/.claude/skills"`. Zpřístupněte cestu ke složce `bin` i novým relacím a restartujte asistenta. Podrobnosti k [nativním Windows a nástroji pro náhledy](../install.md) jsou anglicky.

Při aktualizaci přes npm zopakujte příkaz setup. Při instalaci ze zdrojů aktualizujte složku a znovu nainstalujte dovednosti. Potom si [vytvořte seznam článků k přečtení](tutorial.md).
