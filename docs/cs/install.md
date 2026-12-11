[Rigel](../../README.md) · [Dokumentace](README.md) · [English](../en/install.md)

# Nainstalujte Rigel

## Než začnete

Potřebujete [Node.js](https://nodejs.org/en/download) 22 nebo novější s npm a [Python](https://www.python.org/downloads/) 3.11 nebo novější. Pro tvorbu aplikace přidejte [Git](https://git-scm.com/install/) a Make. Ve Windows použijte pro celý postup [WSL](https://learn.microsoft.com/en-us/windows/wsl/install). Asistenta i složku aplikace otevřete uvnitř tohoto prostředí.

Na macOS a Linuxu otevřete Terminál, ve Windows PowerShell, nebo terminál Linuxu, pokud používáte WSL. Každý příkaz vložte samostatně a potvrďte klávesou **Enter**.

## Instalace přes npm

1. V terminálu spusťte:

   ```sh
   npx --yes @codegress/rigel@latest setup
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
