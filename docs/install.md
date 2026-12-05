# Install Rigel

[Home](../README.md) · [First app](user-guide.md#build-your-first-app) · [Troubleshooting](troubleshooting.md)

Install the `rigel` runner and the `rgx-*` skills once. The runner goes in your terminal. The skills appear in your coding agent.

## 1. Check what you need

- **For Rigel** — Git, Python 3.11 or newer, Make available as `make`, and a local coding agent that loads skills and can run shell commands. These examples use a macOS or Linux shell.
- **For the [first web app](user-guide.md#build-your-first-app)** — Node.js, pnpm, and OSV-Scanner. For mobile or desktop, use the toolchain in the corresponding [stack guide](../README.md#pick-a-starting-stack).
- **For UI previews** — the Playwright toolkit and its Chromium browser. Install them before the UI step in the first app tutorial. [Set up the preview toolkit](#set-up-the-preview-toolkit).

[Python downloads](https://www.python.org/downloads/) · [Git installation](https://git-scm.com/install/) · [Node.js downloads](https://nodejs.org/en/download) · [pnpm installation](https://pnpm.io/installation) · [OSV-Scanner installation](https://google.github.io/osv-scanner/installation/)

## 2. Add the terminal command

```sh
git clone https://github.com/codegress-com/rigel.git "$HOME/rigel"
export PATH="$HOME/rigel/bin:$PATH"

rigel --help
rigel doctor
rigel profiles
```

You should see command help, a tool report, and three profiles: `web/nextjs`, `mobile/expo`, and `desktop/tauri`. The app's own `make doctor` checks the requirements for its profile.

To keep the command available in new terminals, add the `export PATH` line to `~/.zshrc` for zsh or `~/.bashrc` for interactive Bash. Keep the checkout in place so the runner can find its templates and stack guides.

## 3. Connect your coding agent

Run this command if your agent reads **`~/.agents/skills`**.

```sh
rigel install-skills "$HOME/.agents/skills"
```

Select `rgx-status` in its picker or type `$rgx-status` if it uses dollar mentions.

For **Claude Code**, install into its skills directory.

```sh
rigel install-skills "$HOME/.claude/skills"
```

Type `/rgx-status` in chat.

For another compatible agent, pass its skills directory to `rigel install-skills` and use its invocation syntax. The installer reports `Installed 13 skills`. Start a fresh local agent session in an empty workspace and invoke `rgx-status`. The response should indicate there is no Rigel project state.

Check that the agent's terminal can also run `rigel profiles`. If it cannot see your shell's PATH, use the absolute path to the checkout's `bin/rigel`. For example, tell the agent “Use the Rigel runner at `/Users/me/rigel/bin/rigel` for this session,” replacing the path with yours. [Installation fixes](troubleshooting.md#installation).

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

```sh
git -C "$HOME/rigel" pull --ff-only
```

Preview the update by adding `--dry-run` to the original `rigel install-skills` command. Run it again without the flag to update known Rigel versions. The installer backs up replaced skills and stops before overwriting local edits. Move any edited skill to a separate backup or choose another destination. Reopen the agent after updating.

[Build your first app](user-guide.md#build-your-first-app) · [Adopt an existing app](user-guide.md#adopt-an-existing-app)
