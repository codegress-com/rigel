# Rigel user guide

Start here once Rigel is installed. [Installation guide](install.md).

- Starting with an idea? [Build your first app](#build-your-first-app).
- Have a project already? [Bring an existing app](#adopt-an-existing-app).
- Returning to your work? [Find the next step](#resume-work-and-find-outputs).

Use the **agent chat** for steps such as `/rgx-new`. If your agent uses a skill picker or `$` mentions, select the same skill name there. Use the **terminal** for commands such as `rigel profiles` and `make run`. Start one phase at a time.

## Build your first app

You will build a small web reading list. You can add an article, mark it as read, and see the same list after refreshing the page. The list stays in one browser.

### 1. Start a brief

Choose a folder for your projects. To follow the example exactly, paste `mkdir -p "$HOME/projects"` into the terminal, then open that `projects` folder in your coding agent. Rigel will create a `reading-list` folder inside it later.

In the agent chat, run `/rgx-new` and give the goal in your own words. For this walkthrough you can say:

> I want a web reading list. I should be able to add an article, mark it as read, and see the list after refreshing. I prefer plain language and want help choosing sensible defaults. Create the app as `reading-list` under my `projects` folder.

Rigel asks who will use the app and what matters for the first version. It saves the brief at `~/projects/.rigel/drafts/reading-list/brief.md`. Start `/rgx-spec` in the same session and ask it to draft the first scope. Read the resulting `spec.md` beside the brief. Check that the draft covers adding an article, marking it as read, refreshing, and what happens if required information is missing.

### 2. Initialize the app and choose the visual direction

Run `/rgx-init`. For this example, confirm `web/nextjs` and the new destination `~/projects/reading-list`. Tell the agent whether you have logos, fonts, colors, or references. For example, “I have no existing brand. Use a calm editorial style, make the add action easy to find, and keep it readable on a phone.”

Rigel imports the draft as `initial-scope` and creates the app's `Makefile`, `AGENTS.md`, and `.rigel/stack-guide.md`. Switch the agent workspace to the new app root if the session still points to the parent. Shared project notes let you continue in a new session. Ask the agent to run `make doctor`, `make install`, and `rigel readiness` before building. If the starting stack conflicts with the license policy, review the named packages and scope with the agent and decide how to proceed. Some findings can come from development tools or other operating systems in the same inventory.

Run `/rgx-ui initial-scope`. Open the preview links and try adding an article in each of the three rendered layouts. Compare how easily you can do the same task on a phone and a desktop. Ask for revisions or pick a design and explain what you want to keep. Rigel records your choice in `.rigel/changes/initial-scope/ui.md` with the previews under `ui/`. For a later change without visual impact, ask the agent to record that in the specification and present it for approval.

### 3. Approve the specification and build

| Run in the agent chat | What you do | What Rigel produces |
| --- | --- | --- |
| `/rgx-spec initial-scope` | Read what the app will do and check the chosen design. Check what happens when you add an article, leave fields blank, mark it read, and refresh. Say “I approve this version” when it matches what you want. | A saved approval for that exact version of the spec and its visuals. |
| `/rgx-plan initial-scope` | Check the proposed steps and flag an important missed case. If the change affects the agreed behavior, return to `/rgx-spec`. | `design.md` and `tasks.md`, with tasks and checks tied to the requirements. |
| `/rgx-implement initial-scope` | Ask the agent to build the app and save that version as a local Git commit ready for verification. | Source code, app docs, and implementation notes. |

### 4. Verify, review, and accept

| Run in the agent chat | What you do | What Rigel produces |
| --- | --- | --- |
| `/rgx-verify initial-scope` | Review the build, test, vulnerability, and license results. Make sure required checks ran and any failed or missing check is visible. | A verification log and structured results tied to the app commit and approved spec in `.rigel/reports/initial-scope/`. |
| `/rgx-review initial-scope` | Use a separate reviewer context. If your agent cannot start an independent review, open a fresh session or use a human reviewer and provide the approved spec, diff, and verification evidence. | `review.md` with findings and a passing, incomplete, or changes-requested decision. |
| `/rgx-accept initial-scope` | Add an article in the app, mark it as read, and refresh. Tell the agent whether the result matches the approved spec. Say that you accept it when you are satisfied. | `acceptance.md` and the accepted specification in `.rigel/specs/changes/initial-scope.md`. |
| `/rgx-handoff initial-scope` | Retrieve the accepted source commit, build instructions, and any documented limits. The receiving team handles deployment or store submission. | `.rigel/changes/initial-scope/handoff.md`. |

If a check or review finds a defect, fix it with `/rgx-implement`, then run verification and review again. If the fix changes the agreed behavior or chosen design, return to `/rgx-spec` for fresh approval and check the plan before implementing it.

To run the completed app yourself, open a terminal at its root:

```sh
cd "$HOME/projects/reading-list"
make doctor
make install
make run
```

Open the local address displayed by the development server. Press Ctrl+C in that terminal when you want to stop it. To continue building the app, use `/rgx-change` with a specific goal such as adding a read/unread filter. Work through the same specification, plan, implementation, and acceptance steps for its new change ID.

## Adopt an existing app

1. Open a local agent session at the root of your existing Git repository and run `/rgx-onboard`. Tell the agent if it is a monorepo or where the application lives.
2. Review the baseline the agent proposes. It should show which behaviors it observed in code, tests, or docs, and identify any gaps. Confirm or correct those observations. Approve the baseline explicitly to publish it under `.rigel/specs/`.
3. Review the app's Makefile with the agent. Rigel preserves existing `AGENTS.md` and Makefile files and can write `.rigel/makefile-reference` to help map the standard targets. Agree on any missing project commands, dependency inventories, and coverage limits. A baseline can be accepted with known gaps. Required missing checks still leave verification incomplete.
4. Invoke `/rgx-change`. Describe a feature or fix and use its new change ID from `/rgx-spec <id>` onward. For UI work, use `/rgx-ui <id>` before final spec approval.

Adoption works with existing stacks outside the built-in generator catalog. A stack guide is available for [Next.js](../stacks/web/nextjs/guide.md), [Expo](../stacks/mobile/expo/guide.md), and [Tauri](../stacks/desktop/tauri/guide.md).

## Resume work and find outputs

Use `/rgx-status` in the app root or draft parent when you return to a project. With several changes in flight, name the ID you want to inspect.

| If a phase is blocked | How to continue |
| --- | --- |
| The approval or plan is stale | Review the current specification and finish `/rgx-spec` or `/rgx-plan` again, as indicated by status. |
| Verification needs a clean Git revision | Ask the agent to identify your working changes. Commit the intended app changes and rerun `/rgx-verify` from the app root. |
| A build, test, or dependency check fails | Read `verify.log` and check which targets actually ran. For dependency issues, inspect the CVE or license report for that change. Record missing coverage and address the cause before review. |
| A reviewer raises a blocking finding | Track it in `review.md`, address it in the appropriate earlier phase, and collect fresh verification and review evidence. |

| Location | What to look for |
| --- | --- |
| `<parent>/.rigel/drafts/<slug>/` | Brief, draft specification, and brand notes before initialization |
| `AGENTS.md` and `Makefile` | Project instructions and standard development targets |
| `docs/` and the app's source and asset directories | App documentation, source, tests, and brand assets |
| `.rigel/project.json`, `.rigel/engineering.md`, `.rigel/stack-guide.md` | Configured stack commands and development guidance. The stack guide is present for detected catalog profiles. |
| `.rigel/specs/` | Accepted baseline and accepted behavior by change |
| `.rigel/changes/<id>/` | Spec, UI previews, plan, implementation notes, review, acceptance, and handoff |
| `.rigel/reports/<id>/` | Verification result, Makefile log, and supported dependency scan output |

For terminal commands and verification records, see the [development guide](development.md). If a workflow still leaves you stuck, share the phase and what you expected to happen. [Ask a question](https://github.com/codegress-com/rigel/issues/new?template=question.yml).
