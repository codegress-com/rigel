# Get started with Rigel

[Home](../README.md) · [First app](user-guide.md#build-your-first-app) · [Troubleshooting](troubleshooting.md)

## Let your AI assistant set up Rigel

### I already have an assistant

Open your local coding assistant and paste the message below. Use a session that can open files and run commands on your computer. You can paste the message in any language.

> Help me set up Rigel on this computer. Use the [Rigel installation guide](https://github.com/codegress-com/rigel/blob/main/docs/install.md) and tell me what you need from me in plain language, one step at a time. Check what is already installed. Use the installation option that fits my computer and register the skills for this assistant. If the npm package is unavailable or I want to install without npm, use the Python-only instructions from the guide. Ask before changing my PATH, installing a prerequisite, or modifying existing skills. If you need me to open a new session, tell me where to open it and exactly what to paste. Once Rigel is ready and the skills are visible, ask me what I want my app to help me do.

After setup, open the folder where you want to work in your assistant. If the assistant asks you to start a new session, paste **“Run Rigel's rgx-init in this folder. Then help me describe the app one question at a time.”** For an existing codebase, open its folder and paste **“Use Rigel to help me adopt this project.”** If your assistant offers a skill picker, choose `rgx-init` for a new app or `rgx-onboard` for existing code.

GitHub access is currently required to open the source and its guide. If you already have the Rigel files, open that folder first so your assistant can read `docs/install.md`. The npm commands become available once the package is published.

### I need an assistant

On **macOS or Windows**, the [Claude desktop app](https://code.claude.com/docs/en/overview) is one option. Install the app for your system, sign in, and open the **Code** tab with a local session. On **Linux**, the same guide lists the desktop option for Ubuntu and Debian and the terminal option for other supported distributions. Follow the assistant's setup instructions, then paste the message above.

## Install from a terminal with npm

Install [Node.js 22 or newer](https://nodejs.org/en/download) with npm and [Python 3.11 or newer](https://www.python.org/downloads/). The same command works in the terminal on macOS and Linux and in PowerShell on Windows.

```sh
npx --yes @codegress/rigel@latest setup
```

This installs the `rigel` command globally with npm and adds the `rgx-*` skills to `~/.agents/skills` and `~/.claude/skills`. Use `--agent agents` or `--agent claude` to choose one. Use `--dry-run` to preview skill file changes before installing.

**Registry availability.** Until the package is published, use [Install without npm](#install-without-npm).

### Install with your package manager

Each command installs the same CLI. Run `rigel setup --skills-only` afterwards to add the skills.

| Package manager | Command |
| --- | --- |
| npm | `npm install -g @codegress/rigel@latest` |
| pnpm | `pnpm add -g @codegress/rigel@latest` |
| Bun | `bun add -g @codegress/rigel@latest` |
| Yarn Classic (1.x) | `yarn global add @codegress/rigel@latest` |

### Check the installation

Open a new terminal and run `rigel contract 2`. It should print `Rigel workflow contract: 2`. If the check fails, install the runner and skills again from the same source. Run `rigel profiles` to see the available stacks.

| Agent skill directory | How to start |
| --- | --- |
| `~/.agents/skills` | Select `rgx-status` in the skill picker or type `$rgx-status` in agents that use dollar mentions. |
| `~/.claude/skills` | In Claude Code, type `/rgx-status`. |

For a different agent that loads `SKILL.md` files, run `rigel install-skills <directory>` with the directory it reads. Restart the agent before opening a new session. Run `rigel profiles` from its terminal to confirm it can see the command.

### Before you build an app

Install [Git](https://git-scm.com/install/) and Make so Rigel can run the app's checks. For the shared Make workflow on Windows, use WSL with the project and its tooling in the same environment. Follow the [stack guide](../README.md#pick-a-starting-stack) for the build tools your app needs. The first web app also uses [pnpm](https://pnpm.io/installation) and [OSV-Scanner](https://google.github.io/osv-scanner/installation/).

## Install without npm

This route uses [Python 3.11 or newer](https://www.python.org/downloads/) for Rigel and its skills. Keep the Rigel folder in a permanent location so the assistant can find the launcher, skills, and templates.

1. Open the [Rigel repository](https://github.com/codegress-com/rigel) with a GitHub account that has access. Choose **Code → Download ZIP**, then extract it. If you use Git, you can clone the repository instead.
2. Open a terminal in the extracted folder, the one that contains `bin` and `docs`.
3. Follow the steps for your operating system.

### macOS and Linux

Make the launcher available in the current terminal and check that it runs.

```sh
chmod +x ./bin/rigel
export PATH="$PWD/bin:$PATH"
rigel profiles
```

Add the absolute path to this `bin` directory to your shell startup file, such as `~/.zshrc` for zsh or `~/.bashrc` for interactive Bash. Use the same path in your assistant's environment if it starts with a separate PATH.

### Windows

In PowerShell, add the launcher to the current terminal and check that it runs.

```powershell
$rigelBin = (Resolve-Path .\bin).Path
$env:Path = "$rigelBin;$env:Path"
rigel.cmd profiles
```

For future sessions, open **Edit environment variables for your account** from the Start menu and add the value of `$rigelBin` as a new entry in your user **Path**. Reopen your terminal and assistant. If your assistant runs inside WSL, follow the macOS and Linux steps inside WSL instead.

### Connect your assistant

Run the command for your assistant in the same terminal. Agents that use `~/.agents/skills` use the first command. Claude Code uses the second. On Windows, use `rigel.cmd` in place of `rigel`.

```sh
rigel install-skills "$HOME/.agents/skills"
rigel install-skills "$HOME/.claude/skills"
```

Restart the assistant and open a fresh session. Use its skill picker or type the mention it supports, such as `$rgx-status` or `/rgx-status`. If the skill opens but the assistant cannot find the command, give it the absolute path to the Rigel launcher from the extracted folder.

## Set up the preview toolkit

With Node.js and npm available, install the pinned toolkit outside your app so it stays out of the application's dependencies.

```sh
rigel_preview="$HOME/.local/share/rigel-preview"
npm install --prefix "$rigel_preview" \
  --no-audit --no-fund playwright@1.58.2
"$rigel_preview/node_modules/.bin/playwright" \
  install chromium
```

The agent can use this Playwright module when rendering `rgx-ui` previews. [Preview contract](development.md#visual-preview-contract).

## Update Rigel

Run the same setup command you used to install Rigel. If you used another package manager, update the package with it and run `rigel setup --skills-only`. If you installed without npm, update the checkout with `git pull --ff-only` or extract the new ZIP to your chosen installation location, update the PATH entry if it moved, and rerun `install-skills` for your assistant.

The skill installer backs up the old versions it replaces and preserves locally edited skills. If a local edit prevents an update, back it up separately before rerunning setup. Reopen the agent after updating.

[Build your first app](user-guide.md#build-your-first-app) · [Adopt an existing app](user-guide.md#adopt-an-existing-app)
