# Build an app with Rigel

[Home](../README.md) · [Install](install.md) · [Troubleshooting](troubleshooting.md)

Build a small reading list you can open in a browser. First you'll add and keep links, then you'll add the ability to mark links as read. You can use the same sequence with an idea of your own.

## Build your first app

### 1. Open a folder and start Rigel

1. [Install Rigel](install.md) and [set up the browser preview toolkit](install.md#set-up-the-preview-toolkit).
2. Create an empty folder named `reading-list`. Open **that folder** in your AI coding assistant.
3. Start the `rgx-init` skill in the assistant's chat. In Codex, type `$rgx-init` or select it in the skill picker. In Claude Code, type `/rgx-init`. Use the same method for the later skills in this guide.
4. Once initialization is complete, start `rgx-new`.

You start each skill yourself. To see the next step at any point, use `rgx-status` from your app folder. The terminal equivalent is `rigel status`.

![Terminal excerpt confirming Rigel workflow contract 2 and showing rgx-new as the next step](images/rigel-terminal.webp)

### 2. Describe the app and decide where to start

```mermaid
flowchart LR
  A["Prepare the app"] --> B["Build and accept one piece"]
  B -->|"More work"| B
  B -->|"All pieces accepted"| C["Test and hand off"]
  classDef brand fill:#08021A,stroke:#32C9E0,color:#fff
  class A,B,C brand
```

| Start this skill | What to do in the conversation |
| --- | --- |
| `rgx-new` | Say: “I want a small personal reading list. I should be able to save a link and later mark it as read.” Answer the questions the assistant asks and confirm the short summary. |
| `rgx-brief` | Walk through a real example. You paste an article link, give it a title, reopen the browser later, and find it again. Say whether it needs accounts or sharing. For this example, keep the list on one browser and device. |
| `rgx-ui` | Give any logos, colors or examples you have. If you have none, say so. Look at the proposed layouts, including narrow-screen views, and choose a direction for the whole app. |
| `rgx-roadmap` | Check the proposed order and tools. For this example, use the simple web profile (`web/vanilla`) if it fits the confirmed brief. Ask for two pieces: **Save and reopen links**, then **Mark links as read**. Approve the roadmap once that split matches what you want. |

### 3. Build, try, and accept the first piece

| Start this skill | What you do and what Rigel records |
| --- | --- |
| `rgx-spec` | The first ready roadmap item supplies the starting scope. Agree on specific examples, such as saving a title and valid link, rejecting an invalid link, and seeing saved links after reopening the page. Rigel writes the specification. |
| `rgx-ui`, then `rgx-spec` | For a visible change, try or inspect its concrete design. Request adjustments if needed. Return to `rgx-spec` to approve the exact behavior and chosen visual evidence. If there is no visual change, approve the scope in `rgx-spec`. |
| `rgx-plan` | Review the build steps and how the agreed examples will be tested. The assistant writes the plan and tasks. |
| `rgx-implement` | Let the assistant build the approved piece. On the first iteration, it creates the app files. The assistant updates the app documentation and records the version you will test. |
| `rgx-verify` | Ask the assistant to show the results. Rigel runs the project's tests and configured dependency vulnerability and license checks. Resolve blocking findings before moving on. |
| `rgx-review` | Read the findings from an independent review of the code, requirements, project rules and evidence. After a fix, rerun verification and review. |
| `rgx-accept` | Open the running app with the assistant's help. Save a link, try an invalid link and reopen the page. Accept it when the agreed behavior works for you. |
| `rgx-archive` | Close the accepted piece. Rigel retains the decisions, evidence, and links to the updated app documentation. |

To open the reading list yourself, run `make run` in its folder after the assistant completes the first implementation. Open the local URL printed in your terminal. Keep the terminal open while you try the app. Press **Control+C** there to stop it.

If a skill stops, read its next-action message or use `rgx-status`. Rigel checks the earlier work required by the step you are starting.

### 4. Repeat for the next piece

Start `rgx-spec` again. It can pick the next ready roadmap item, **Mark links as read**, without an ID. If there are multiple active changes, tell the assistant which one you mean. Agree on what happens when you mark a link as read and whether that choice persists after reopening. Repeat the same cycle through `rgx-archive`.

### 5. Test the whole app and hand it off

1. Start `rgx-regression`. This checks the current app across both pieces, including previously agreed behavior. If a check fails, work through the reported issue and run it again.
2. Start `rgx-handoff`. Try the finished app and review the current source, build instructions, results, and remaining limitations. Confirm final acceptance when you're satisfied. The handoff supplies the source and instructions a team needs to take it from here.

## Adopt an existing app

1. Open the existing repository's main folder in your assistant and start `rgx-onboard`.
2. Ask the assistant to show what it observed about the app, how it runs, and which behaviors it could verify. Confirm the baseline and correct assumptions before approving it.
3. Start `rgx-status` to see the next step. Use `rgx-spec` to define a scoped change from that baseline and follow the same build and review cycle.

## Resume work and find outputs

Reopen the same app folder and run `rgx-status`. To return to a particular change, tell the assistant its title or ID. Ask the assistant to open the relevant file if you prefer to read it alongside the chat.

- **Product decisions and roadmap:** `.rigel/brief.md` and `.rigel/product/`
- **Current change and reports:** `.rigel/changes/` and `.rigel/reports/`
- **Accepted behavior and archived work:** `.rigel/specs/` and `.rigel/archive/`
- **App instructions and source:** The app's `README.md`, `Makefile`, and `docs/` alongside its code

[Workflow reference](workflow.md) · [Troubleshooting](troubleshooting.md)
