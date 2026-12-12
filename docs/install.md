# Install Rigel

[Home](../README.md) · [First app](tutorial/README.md) · [Troubleshooting](troubleshooting.md)

Rigel has two parts. The `rigel` command runs in a terminal. The `rgx-*` skills run in the chat of your local AI coding assistant. A skill guides the assistant through one step, such as gathering requirements or testing the app.

## Let your AI assistant set up Rigel

Copy a ready-to-use installation prompt in [English](en/install.md#install-with-a-coding-assistant) or [Czech](cs/install.md#instalace-pomocí-asistenta).

## Install from a terminal with npm

### 1. Get the prerequisites

Install [Node.js 22 or newer](https://nodejs.org/en/download), including npm, and [Python 3.11 or newer](https://www.python.org/downloads/). To build and test your first app, you also need [Git](https://git-scm.com/install/) and Make. Ask your assistant to help install Make if `make --version` reports a missing command.

Open Terminal from Spotlight on macOS, or the app menu on Linux. On Windows, use the [Windows Subsystem for Linux (WSL)](https://learn.microsoft.com/en-us/windows/wsl/install) for the full guided workflow. Open your Linux distribution from the Start menu and use the same Linux environment for the assistant, tools, and app folder. If you only need the CLI on native Windows, you can run the npm command in PowerShell.

### 2. Install the command and skills

Paste this into the terminal and press **Enter**.

The `alfa` tag installs the prerelease documented in this guide.

```sh
npx --yes @codegress/rigel@alfa setup
```

Setup installs the `rigel` command and the skills under `~/.agents/skills` and `~/.claude/skills`. To install for just one location, add `--agent agents` or `--agent claude`.

If you choose a different package manager, install the CLI with the corresponding command and then run `rigel setup --skills-only`.

| Package manager | Install the CLI |
| --- | --- |
| npm | `npm install --global @codegress/rigel@alfa` |
| pnpm | `pnpm add --global @codegress/rigel@alfa` |
| Bun | `bun add --global @codegress/rigel@alfa` |
| Yarn Classic (1.x) | `yarn global add @codegress/rigel@alfa` |

### 3. Check that Rigel is ready

Open a new terminal and run:

```sh
rigel contract 2
```

Expect `Rigel workflow contract: 2`. Then restart your coding assistant so it sees the new skills. Find `rgx-status` in its skill picker, type `$rgx-status` in Codex, or type `/rgx-status` in Claude Code. Seeing the skill confirms that the assistant can start it.

If either check fails, see [installation troubleshooting](troubleshooting.md#installation).

## Install without npm

This route installs Rigel itself with Python. You can still add Node.js later for web app tooling or visual previews.

1. With a GitHub account that has access, open the [Rigel repository](https://github.com/codegress-com/rigel) and select **Code** > **Download ZIP**. Extract it to a folder you can keep. If you use Git, you can clone the repository instead.
2. Install [Python 3.11 or newer](https://www.python.org/downloads/).
3. Open a terminal in the extracted folder containing `bin` and `docs`. If needed, ask your assistant to open that folder and run the steps below.

### macOS, Linux, and WSL

```sh
chmod +x ./bin/rigel
export PATH="$PWD/bin:$PATH"
rigel contract 2
```

For future sessions, add the full path to Rigel's `bin` folder to your shell startup file, such as `~/.zshrc` for zsh or `~/.bashrc` for interactive Bash. Ask your assistant to help identify the right file.

### Native Windows

In PowerShell, run:

```powershell
$rigelBin = (Resolve-Path .\bin).Path
$env:Path = "$rigelBin;$env:Path"
rigel.cmd contract 2
```

For future sessions, open **Edit environment variables for your account** from the Start menu. Add the absolute path of the `bin` folder to your user **Path**. Reopen the terminal and assistant. Use the WSL steps above when your assistant runs inside WSL.

### Connect your assistant

Run the command that matches your assistant. In PowerShell, use `rigel.cmd` in place of `rigel`.

- Codex or an assistant that uses the shared skills directory: `rigel install-skills "$HOME/.agents/skills"`
- Claude Code: `rigel install-skills "$HOME/.claude/skills"`

For another agent that reads `SKILL.md` files, give `rigel install-skills` the directory your agent uses. Restart the assistant and check for the `rgx-status` skill.

## Set up the preview toolkit

Install this once if you want Rigel to show visual previews and check browser behavior for a web app. Run the following in a macOS, Linux, or WSL terminal with Node.js and npm ready. The toolkit stays in your home folder.

```sh
rigel_preview="$HOME/.local/share/rigel-preview"
npm install --prefix "$rigel_preview" --no-audit --no-fund playwright@1.58.2
"$rigel_preview/node_modules/.bin/playwright" install chromium
```

For other stack-specific tools, see [Pick a starting stack](en/reference.md#starting-stacks). Your assistant can identify the prerequisites for the app you describe.

## Update Rigel

Repeat the npm setup command and reopen your terminal and assistant. For a Python-only installation, update your local source folder or extract a new ZIP, update your **Path** if the folder moved, and rerun `install-skills`. The installer backs up skills it replaces and preserves locally edited skills.

[Build your first app](tutorial/README.md) · [Adopt an existing app](user-guide.md#adopt-an-existing-app)
