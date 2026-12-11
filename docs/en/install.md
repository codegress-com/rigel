[Rigel](../../README.md) · [Documentation](README.md) · [Česky](../cs/install.md)

# Install Rigel

## Before you start

You need [Node.js](https://nodejs.org/en/download) 22 or later with npm and [Python](https://www.python.org/downloads/) 3.11 or later. To build an app, also install [Git](https://git-scm.com/install/) and Make. On Windows, use [WSL](https://learn.microsoft.com/en-us/windows/wsl/install) for the full guided workflow and open your assistant and app folder inside that environment.

Open Terminal on macOS or Linux, PowerShell on Windows, or your Linux terminal if you use WSL. Run each command separately and press **Enter** after it.

## Install with npm

1. In your terminal, run:

   ```sh
   npx --yes @codegress/rigel@latest setup
   ```

2. Open a new terminal and run `rigel contract 2`. When the command succeeds, restart your assistant.
3. In the assistant's chat, try `$rgx-status` in Codex or `/rgx-status` in Claude Code. The assistant should recognize the skill.

## Install from source without npm

Download or clone the repository with an account that has access. On macOS, Linux or WSL, open a terminal in the checkout:

```sh
chmod +x ./bin/rigel
export PATH="$PWD/bin:$PATH"
rigel contract 2
rigel install-skills "$HOME/.agents/skills"
```

For Claude Code, use `"$HOME/.claude/skills"` in the last command. Make the checkout's `bin` path available to new sessions and restart your assistant. See [native Windows and browser preview setup](../install.md) (English).

To update an npm installation, repeat the setup command. For a source installation, update the checkout and reinstall the skills. Then [build a reading list](tutorial.md).
