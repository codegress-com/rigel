# Troubleshooting

[Home](../README.md) · [Install](install.md) · [First app](user-guide.md#build-your-first-app) · [Workflow reference](workflow.md)

## Installation

- **`rigel contract 2` fails.** Rerun setup and open a fresh terminal. If you have more than one Rigel installation, run `command -v rigel` on macOS, Linux, or WSL, or `Get-Command rigel` in PowerShell, to see which command the terminal used.
- **The terminal cannot find `rigel`.** Open a new terminal and check that your package manager’s global bin directory is on PATH. With npm, run `npm prefix -g`. On macOS and Linux the executable lives in the `bin` subdirectory of that prefix. On Windows the command shim lives in the prefix itself. For a direct source checkout, use `bin/rigel` on macOS or Linux, or `bin/rigel.cmd` on Windows. [Set the launcher path](install.md#install-without-npm).
- **The runner requires a newer Python.** Install Python 3.11 or newer. Point `RIGEL_PYTHON` to an absolute path when the interpreter is outside PATH. For an app's Makefile, use `make PYTHON=/absolute/path/to/python doctor`.
- **The clone reports access denied.** Check the clone URL and the GitHub account used by Git.
- **The agent cannot find an `rgx-*` skill.** Confirm the installer copied it into the directory the agent reads. Open a fresh local session and use its picker or supported mention syntax.
- **`make doctor` reports a missing app tool.** Install the named prerequisite in the environment where the app runs, then retry from the app root.

## Dependency readiness

1. Run `make doctor` and `make install` from the app root to check tools and create or update its lockfiles.
2. Run `rigel readiness` and read the output. If generated, the detailed reports are `.rigel/reports/readiness/cve.json` and `licenses.json`.
3. If a finding blocks readiness, identify the package and inventory it comes from. It may apply to development tooling or a different platform. Agree with the project owner on a dependency change or an explicit project policy decision. Rerun readiness when the dependencies or policy change.

The Next.js starter can report `Blocked by licenses` at roadmap preflight or after installation. For example, the inventory can include `caniuse-lite` under `CC-BY-4.0` or optional `lightningcss` binaries under `MPL-2.0`. Use the actual report to determine which dependency brought in the package and where it is used. For a new project, use the roadmap's project-only policy proposal after the owner reviews the findings. In an existing project, record the approved policy in its development docs and `.rigel/project.json`, then rerun `rigel readiness`.

An adopted project with a custom stack can require extra Make target wiring. Missing inventories or unavailable scanners leave a coverage gap. [Project Makefile reference](development.md#project-makefile-contract).

## UI previews

- **The renderer cannot load Playwright or Chromium.** Follow the [preview toolkit setup](install.md#set-up-the-preview-toolkit). If the module lives elsewhere, have the agent pass its module directory with `--playwright`.
- **A preview renders empty or a journey fails.** Ask the agent to check the local assets and the error printed by `rigel visual <id> render`. The renderer serves files locally and blocks external browser requests. Fix the preview and rerender before choosing a design.
- **A preview changed after review.** Revisit `rgx-ui` to render and select the current version. Present the updated spec and visual materials with `rgx-spec` for a fresh approval.

## Workflow blockers

Start with `rgx-status` at the app root, or at the parent of an uninitialized draft. Name the change ID if you have several open.

| Status or error | What to do |
| --- | --- |
| **No Rigel state** | Open the right app root or draft parent. For a new app, open an empty folder and start `rgx-init`. For an existing codebase, open its root folder and start `rgx-onboard`. |
| **The next iteration cannot start** | Run `rgx-status`. Approve the current roadmap, resume the active iteration, or archive a required predecessor. Older drafts continue through the legacy import documented in the development guide. |
| **Approval or plan is stale** | Review what changed. Rerun `rgx-spec <id>` or `rgx-plan <id>` as indicated. |
| **Verification needs a clean source revision** | Inspect the working tree. Commit the intended application changes, then retry `rgx-verify <id>` from the top of the app's Git repository. |
| **Verification failed** | Read `verify.log` in the change's report directory to see the failing command and where the run stopped. Fix the cause and rerun. |
| **Review is incomplete or requests changes** | Find the gap or blocking finding in `review.md`. Arrange a separate reviewer context if needed. After an implementation fix, rerun verification and review. |

If you're still stuck, share the phase, expected outcome, and relevant error text. Remove private data and secrets from any copied output. [Ask a question](https://github.com/codegress-com/rigel/issues/new?template=question.yml).
