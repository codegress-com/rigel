# Install Rigel

[Home](../README.md) · [First app](user-guide.md#build-your-first-app) · [Troubleshooting](troubleshooting.md)

## Quick setup

Install [Node.js 22 or newer](https://nodejs.org/en/download) with npm and [Python 3.11 or newer](https://www.python.org/downloads/). The same command works in the terminal on macOS and Linux and in PowerShell on Windows.

```sh
npx --yes @codegress/rigel@latest setup
```

This installs the `rigel` command globally with npm and adds the `rgx-*` skills to `~/.agents/skills` and `~/.claude/skills`. Use `--agent agents` or `--agent claude` to choose one. Use `--dry-run` to preview skill file changes before installing.

**Registry availability.** The npm commands require a published package. While the package is unpublished, use the [source checkout](#install-from-a-source-checkout).

### Install with your package manager

Each command installs the same CLI. Run `rigel setup --skills-only` afterwards to add the skills.

| Package manager | Command |
| --- | --- |
| npm | `npm install -g @codegress/rigel@latest` |
| pnpm | `pnpm add -g @codegress/rigel@latest` |
| Bun | `bun add -g @codegress/rigel@latest` |
| Yarn Classic (1.x) | `yarn global add @codegress/rigel@latest` |

### Check the installation

Open a new terminal and run `rigel profiles`. You should see `web/nextjs`, `mobile/expo`, and `desktop/tauri`.

| Agent skill directory | How to start |
| --- | --- |
| `~/.agents/skills` | Select `rgx-status` in the skill picker or type `$rgx-status` in agents that use dollar mentions. |
| `~/.claude/skills` | In Claude Code, type `/rgx-status`. |

For a different agent that loads `SKILL.md` files, run `rigel install-skills <directory>` with the directory it reads. Restart the agent before opening a new session. Run `rigel profiles` from its terminal to confirm it can see the command.

### Before you build an app

Install [Git](https://git-scm.com/install/) and Make so Rigel can run the app's checks. For the shared Make workflow on Windows, use WSL with the project and its tooling in the same environment. Follow the [stack guide](../README.md#pick-a-starting-stack) for the build tools your app needs. The first web app also uses [pnpm](https://pnpm.io/installation) and [OSV-Scanner](https://google.github.io/osv-scanner/installation/).

## Install from a source checkout

With Git, Node.js, npm, and Python installed, run the following in a terminal:

```sh
git clone https://github.com/codegress-com/rigel.git
cd rigel
node bin/rigel.cjs setup
```

The installer packages the checkout and installs that version globally. If you prefer to run directly from source on macOS or Linux, add the checkout's `bin` directory to PATH and use `rigel install-skills <directory>`.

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

Run the same setup command you used to install Rigel. If you used another package manager, update the package with it and run `rigel setup --skills-only`. For a source checkout, run `git pull --ff-only` in the checkout before repeating setup.

The skill installer backs up the old versions it replaces and preserves locally edited skills. If a local edit prevents an update, back it up separately before rerunning setup. Reopen the agent after updating.

[Build your first app](user-guide.md#build-your-first-app) · [Adopt an existing app](user-guide.md#adopt-an-existing-app)
