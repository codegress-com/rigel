# Rigel user guide

[Home](../README.md) · [Install](install.md) · [Workflow reference](workflow.md) · [Troubleshooting](troubleshooting.md)

Use **agent chat** for skills such as `rgx-new`. The examples show slash syntax. Use the same name in your agent's skill picker or type a dollar mention if that is how it invokes skills. Use the **terminal** for shell commands such as `rigel profiles` and `make run`.

## Build your first app

Build a small browser reading list. At the end, you can add an article, mark it as read, and see the same state after refreshing in the same browser.

### 1. Describe the first version

If this is your first session, [ask your assistant to set up Rigel](install.md#let-your-ai-assistant-set-up-rigel). In your file manager, create a folder called `projects` in your home folder and open it in your assistant. You can also ask the assistant to create the folder for you.

Invoke **`/rgx-new`** in that folder. You can paste this prompt.

> Build a web reading list for my own use. I want to add an article with a title and link, mark it as read, and keep the list after refreshing. Store it in my browser. Use plain language and suggest sensible defaults. Create the app as `reading-list` under my `projects` folder.

Follow with **`/rgx-spec`** to draft the scope. Check that the draft describes required fields, what happens on refresh, and how the app should handle unavailable or invalid saved data. The brief and draft spec live under `~/projects/.rigel/drafts/reading-list/`. When the draft is ready, `rigel status` points to `/rgx-init`.

### 2. Set up the app and choose a design

1. Invoke **`/rgx-init`**. Confirm `web/nextjs` and `~/projects/reading-list`. Give the agent visual references or a starting direction, such as a quiet editorial layout with an easy-to-find add action.
2. Open the **new app root** in the agent once it is created. The proposal is now called `initial-scope`. Setup runs `make doctor`, `make install`, and `rigel readiness` here. If the fresh scaffold reports `Blocked by licenses`, review the package inventory with the project owner before continuing. [Resolve a readiness finding](troubleshooting.md#dependency-readiness).
3. Make sure the [preview toolkit](install.md#set-up-the-preview-toolkit) is installed. Invoke **`/rgx-ui initial-scope`**, open the three rendered layouts, and try the same add-article task on desktop and a narrow screen. Try submitting a blank title as well. Choose the option that makes the task clearest or ask for a revision.

Your selection is recorded in `.rigel/changes/initial-scope/ui.md`. The comparable previews are in the change's `ui/` directory.

### 3. Approve, plan, and build

1. **`/rgx-spec initial-scope`** — read the exact requirements and selected design. Check adding, validation, marking as read, and keeping that state on refresh. Say “I approve this version” once they describe the app you want.
2. **`/rgx-plan initial-scope`** — review the implementation and test plan. Ask how it will prove the list persists and recovers from malformed data.
3. **`/rgx-implement initial-scope`** — have the agent build the agreed behavior and create the local Git commit that will be verified.

### 4. Try the app and take delivery

Start the app from its root. If setup is already complete in this checkout, `make run` starts the development server.

```sh
cd "$HOME/projects/reading-list"
make run
```

Open the local address it prints. Add an article, mark it as read, and refresh. Check that the article and its read state survive. Try a blank title and confirm the form explains the problem and keeps your other input. Press Ctrl+C in the terminal to stop the server.

| Invoke in the agent | What to look for |
| --- | --- |
| `/rgx-verify initial-scope` | Which build, test, and dependency checks ran. Confirm the results cover the approved reading list behavior. |
| `/rgx-review initial-scope` | An independent review of the approved scope, source changes, and results. Where your agent cannot start an independent review, use a fresh reviewer session or a human reviewer. |
| `/rgx-accept initial-scope` | The current reviewed revision and the scenarios you tried. Accept it explicitly when it meets the approved scope. |
| `/rgx-handoff initial-scope` | The accepted commit, build and run instructions, evidence, and known limits. The receiving team handles deployment or store submission. |

For a subsequent improvement, invoke **`/rgx-change`** with a specific goal such as adding a read/unread filter. Use its new change ID through the [change workflow](workflow.md).

## Adopt an existing app

1. **Open the repository and invoke `/rgx-onboard`.** Tell the agent where the app lives, especially in a monorepo. The agent should read the existing source, tests, and operating instructions before setting up Rigel.
2. **Review the baseline.** Correct any misunderstandings about current behavior and check which claims have evidence. Approve the version you reviewed to publish `.rigel/specs/adopted-baseline.md`.
3. **Review the Make targets and their scope.** Rigel preserves an existing `Makefile` and `AGENTS.md`. Use `.rigel/makefile-reference`, when present, as a mapping aid. Agree on the real commands, dependency inventory, and gaps before relying on verification.
4. **Open the first change with `/rgx-change`.** Take its ID into `/rgx-spec <id>`. If the change affects the UI, make the visual decision before final scope approval.

Adoption supports existing stacks beyond the built-in generators. Start with your repo's existing toolchain and document what each Make target actually checks. [Project Makefile reference](development.md#project-makefile-contract).

## Resume work and find outputs

Invoke **`/rgx-status`** in the app root or the draft's parent folder. Name the change ID if several are open. You can also run `rigel status` in the terminal. Use the reported phase to resume. If a change is blocked, the status message is the starting point for the [troubleshooting guide](troubleshooting.md#workflow-blockers).

The [project file map](workflow.md#where-rigel-keeps-your-work) shows where to find proposals, accepted behavior, verification reports, and handoffs.
