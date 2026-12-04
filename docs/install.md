# Install Rigel

Rigel runs locally from a Git checkout. You install its command-line runner and copy the skills into your coding agent's skills directory once. The examples below use a macOS or Linux shell and keep the Rigel checkout separate from the applications you build.

## 1. Check prerequisites

Have Git, GNU Make under the `make` command, and Python 3.11 or newer available in your terminal. If Make is missing, install GNU Make with your operating system's package manager. Your coding agent must be able to read local skills and run terminal commands. [Install Python](https://www.python.org/downloads/), [install Git](https://git-scm.com/install/).

New projects from the built-in catalog also require Node.js and pnpm. The generated Makefile uses OSV-Scanner for vulnerability and license checks. Prepare these tools before working through the first web app. Mobile builds and desktop builds have additional requirements in their respective stack guides. [Install Node.js](https://nodejs.org/en/download), [install pnpm](https://pnpm.io/installation), [install OSV-Scanner](https://google.github.io/osv-scanner/installation/).

## 2. Install the terminal command

Run these in your terminal. Use a GitHub account with repository access if Git prompts you to sign in.

```sh
git clone https://github.com/codegress-com/rigel.git "$HOME/rigel"
export PATH="$HOME/rigel/bin:$PATH"

rigel --help
rigel doctor
rigel profiles
```

You should see command help, a tool availability report, and profiles for `web/nextjs`, `mobile/expo`, and `desktop/tauri`. `rigel doctor` reports common tools. The generated app's `make doctor` knows which tools that app needs.

The `export` applies to the current shell. Add the same line to `~/.zshrc` for zsh or `~/.bashrc` for interactive Bash if you want it in new shells. Keep the checkout in place because the runner reads its templates, policies, and stack profiles there.

## 3. Install and confirm the skills

Choose the command for your local agent's personal skills directory. Run it in the same terminal.

| If your agent loads skills from | Run in the terminal | Start in the agent chat |
| --- | --- | --- |
| `~/.agents/skills` | `rigel install-skills "$HOME/.agents/skills"` | Select `rgx-new` from the skills picker. In a prompt with `$` skill mentions, type `$rgx-new`. |
| `~/.claude/skills` | `rigel install-skills "$HOME/.claude/skills"` | Type `/rgx-new`. |

For another compatible agent, pass its local skills directory to `rigel install-skills` and use its skill picker or invocation syntax. The installer should report `Installed 13 skills`. Start or reopen a local agent session and confirm that `rgx-status` appears in the picker. On an empty workspace, running it should report that there is no Rigel project state. [Agent skills guide](https://learn.chatgpt.com/docs/build-skills), [Claude Code skills guide](https://code.claude.com/docs/en/skills).

Check that the agent's integrated terminal can run `rigel profiles` as well. If the agent was launched from a desktop icon and cannot see your shell's PATH, use the absolute path to the checkout's `bin/rigel` in the session. For instance, tell the agent “Use the Rigel runner at `/Users/me/rigel/bin/rigel` for this session,” replacing the path with yours. Use the same approach in each new session until its environment includes Rigel.

Continue with the [first app walkthrough](user-guide.md#build-your-first-app), or [adopt an existing repository](user-guide.md#adopt-an-existing-app).

## Fix installation problems

| Symptom | What to check |
| --- | --- |
| `rigel: command not found` | Run `"$HOME/rigel/bin/rigel" --help` to locate the checkout. If that works, add its `bin/` directory to PATH or use the absolute executable path. |
| Rigel cannot find a supported Python | Install Python 3.11 or newer. If it is installed outside PATH, set `RIGEL_PYTHON` to its absolute executable path. For a generated app's Makefile, pass `PYTHON=/path/to/python` to Make. |
| Clone reports a missing repository or access denied | Confirm the remote URL and that your terminal's Git credentials can read the repository. |
| The agent cannot find an `rgx-*` skill | Confirm the installer copied the skill into the directory that your local agent reads, and start a fresh session. Use the agent's picker or mention syntax. |
| `make doctor` reports a missing app tool | Install the named prerequisite in the environment where the app's Makefile runs, then rerun `make doctor` from the app root. |

## Update Rigel

Update the runner with `git -C "$HOME/rigel" pull --ff-only`, then repeat your original `rigel install-skills` command. The installer stops when an installed skill differs from its source. Move the old Rigel skill folders you want to replace to a backup directory outside the skills directory, then run the installer again. Keep any local edits in the backup for comparison.
