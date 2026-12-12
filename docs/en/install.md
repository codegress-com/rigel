[Rigel](../../README.md) · [Documentation](README.md) · [Česky](../cs/install.md)

# Install Rigel

## Install with a coding assistant

Open a local chat in Codex, Claude Code, or another coding assistant that can run commands on your computer. Copy the whole block and paste it into the assistant’s chat.

```text
Install Rigel on this computer and connect it to this coding assistant. Check my
operating system and whether Node.js 22+, npm, Python 3.11+, Git, and Make are
available. For the full workflow on Windows, use WSL and keep the assistant, tools, and
project there. Tell me if I need to do a prerequisite step myself.

Run the official npm setup for my host. For Codex use npx --yes @codegress/rigel@alfa
setup --agent agents; for Claude Code use npx --yes @codegress/rigel@alfa setup
--agent claude. For another assistant that loads SKILL.md, use the official npm package
and run rigel install-skills with the directory this assistant reads; tell me if skill
loading is unsupported. If npm is unavailable and I have the official Rigel checkout,
use its Python launcher and install-skills instead.

Check rigel contract 2 in a fresh terminal. Tell me where the skills went and how to
restart the assistant and find rgx-status. Stop once setup is verified and tell me to
use rgx-init in an empty app folder. Do not initialize a project yet.
```

If the assistant cannot run commands locally or cannot complete setup, follow the terminal steps below.

## Before you start

You need [Node.js](https://nodejs.org/en/download) 22 or later with npm and [Python](https://www.python.org/downloads/) 3.11 or later. To build an app, also install [Git](https://git-scm.com/install/) and Make. On Windows, use [WSL](https://learn.microsoft.com/en-us/windows/wsl/install) for the full guided workflow and open your assistant and app folder inside that environment.

Open Terminal on macOS or Linux, PowerShell on Windows, or your Linux terminal if you use WSL. Run each command separately and press **Enter** after it.

## Install with npm

Use the `alfa` tag to install the prerelease documented here.

1. In your terminal, run:

   ```sh
   npx --yes @codegress/rigel@alfa setup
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
