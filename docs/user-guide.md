# Rigel user guide

[Home](../README.md) · [Install](install.md) · [Workflow reference](workflow.md) · [Troubleshooting](troubleshooting.md)

Use **agent chat** for skills such as `rgx-new`. The examples show slash syntax. Use the same name in your agent's skill picker or type a dollar mention if that is how it invokes skills. Use the **terminal** for shell commands such as `rigel profiles` and `make run`.

## Build your first app

Build a small browser reading list. At the end, you can add an article, mark it as read, and see the same state after refreshing in the same browser.

### 1. Describe your app and choose a direction

If this is your first session, [ask your assistant to set up Rigel](install.md#let-your-ai-assistant-set-up-rigel). Create an empty folder called `reading-list` in your file manager and open it in your assistant.

1. Run **`/rgx-init`**. Rigel prepares the workspace in this folder.
2. Run **`/rgx-new`**. Try “I want a web reading list for myself. I want to save an article with a title and link, mark it as read, and see the same list after refreshing. Keep it in my browser.”
3. Run **`/rgx-brief`** to clarify the main journeys and what will stay out of the first release. Suggest a visual style or let the assistant propose one.
4. Set up the [preview toolkit](install.md#set-up-the-preview-toolkit) and start **`/rgx-ui`**. Compare three directions using the same add-article task. Try a blank title and check the narrow screen before picking a direction.
5. Run **`/rgx-roadmap`**. For this app, approve two small iterations, **Add and reopen saved articles** followed by **Mark an article as read**. The assistant will check the suggested web starter before you approve it. If the starter's packages conflict with the license policy, the assistant will explain the packages involved and ask for a decision. A policy exception applies only to the project you approve.

### 2. Deliver an iteration

| What you type | What happens |
| --- | --- |
| `/rgx-spec` | Rigel starts the next ready iteration or resumes the open one. Confirm exactly what a user can do and how they will tell it works. |
| `/rgx-ui` and then `/rgx-spec` if needed | Review the concrete layout or interaction and approve the spec with that choice. |
| `/rgx-plan` | The assistant links each requirement to implementation tasks and tests. |
| `/rgx-implement` | Rigel sets up the app in the existing folder during the first iteration. The assistant writes the code, tests and relevant docs and commits the result. |
| `/rgx-verify` and `/rgx-review` | The runner checks the source, dependencies and applicable targets. A fresh reviewer compares the result with your agreement. |
| `/rgx-accept` | Try the scenarios yourself and accept the reviewed version when it meets the agreed requirements. |
| `/rgx-archive` | Rigel records the accepted iteration and its documentation. Start the next one with `/rgx-spec`. |

Use `make run` from the app folder to try the implementation. For the reading list, check the normal flow, validation and what happens after a page refresh. Use the same approved app folder throughout.

### 3. Check and receive the whole application

After both iterations are archived, run **`/rgx-regression`**. Add an article, mark it read, refresh and check that both the article and its state survive. Review the build, test and dependency results and any target limits. Run **`/rgx-handoff`** to accept the current application and receive its source, setup steps and verification evidence.

When you want a follow-up such as a filter, add it with **`/rgx-roadmap`** and start it with **`/rgx-spec`**.

## Adopt an existing app

1. **Open the repository and invoke `/rgx-onboard`.** Tell the agent where the app lives, especially in a monorepo. The agent should read the existing source, tests, and operating instructions before setting up Rigel.
2. **Review the baseline.** Correct any misunderstandings about current behavior and check which claims have evidence. Approve the version you reviewed to publish `.rigel/specs/adopted-baseline.md`.
3. **Review the Make targets and their scope.** Rigel preserves an existing `Makefile` and `AGENTS.md`. Use `.rigel/makefile-reference`, when present, as a mapping aid. Agree on the real commands, dependency inventory, and gaps before relying on verification.
4. **Open the first change with `/rgx-spec <id>`.** Use a short name such as `add-export` or let your assistant suggest one. If the change affects the UI, make the visual decision before final scope approval.

Adoption supports existing stacks beyond the built-in generators. Start with your repo's existing toolchain and document what each Make target actually checks. [Project Makefile reference](development.md#project-makefile-contract).

## Resume work and find outputs

Invoke **`/rgx-status`** in the app root or the draft's parent folder. Name the change ID if several are open. You can also run `rigel status` in the terminal. Use the reported phase to resume. If a change is blocked, the status message is the starting point for the [troubleshooting guide](troubleshooting.md#workflow-blockers).

The [project file map](workflow.md#where-rigel-keeps-your-work) shows where to find proposals, accepted behavior, verification reports, and handoffs.
