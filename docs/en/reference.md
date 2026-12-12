[Rigel](../../README.md) · [Documentation](README.md) · [Česky](../cs/reference.md)

# Rigel reference

## Chat skills

In Codex, put `$` before the skill name. In Claude Code, put `/` before it. Other compatible assistants use their own skill picker or syntax.

| Skill | Purpose |
| --- | --- |
| `rgx-init` | Prepare an empty project folder for Rigel. |
| `rgx-new` | Discuss the product idea and write the first brief. |
| `rgx-brief` | Confirm user journeys, scope, and success criteria. |
| `rgx-ui` | Explore the product’s visual direction or preview a specific change. |
| `rgx-roadmap` | Approve a stack and the order of usable iterations. |
| `rgx-spec` | Start or resume an iteration and approve a testable specification. |
| `rgx-plan` | Turn the approved specification into implementation tasks. |
| `rgx-implement` | Implement the plan and prepare the source revision for verification. |
| `rgx-verify` | Run project checks and record the results against the revision. |
| `rgx-review` | Request an independent review of the implementation and evidence. |
| `rgx-accept` | Ask the user to accept the reviewed change and publish its specification. |
| `rgx-archive` | Close an accepted iteration and preserve its evidence. |
| `rgx-regression` | Run current product checks across archived iterations. |
| `rgx-handoff` | Present the verified product for final acceptance and hand off its source. |
| `rgx-status` | Show the current state and the next available step. |
| `rgx-onboard` | Inspect an existing app and ask the user to approve the baseline. |

## Project files

| Path | Contains |
| --- | --- |
| `.rigel/brief.md`, `.rigel/product/` | Brief, roadmap, shared visual direction and handoff |
| `.rigel/changes/<id>/` | Specification, plan and review of one change |
| `.rigel/reports/` | Verification and regression reports |
| `.rigel/specs/`, `.rigel/archive/` | Accepted behavior and archive records |
| App `README.md`, `Makefile` and `docs/` | App instructions and development commands |

Run `rigel --help` in the terminal for the installed CLI. See the [complete workflow](../workflow.md), [stack and coverage reference](../verification-coverage.md), and [development documentation](../development.md).

## Terminal commands

[Complete terminal command reference](cli.md)

## Starting stacks

Tell your assistant where the app should run and what you need it to do. It can suggest a stack, the tools used to build and run the app.

| Target | Starting points |
| --- | --- |
| Web | [Web standards](../../stacks/web/vanilla/guide.md) for a browser app with no server code, or [Next.js](../../stacks/web/nextjs/guide.md) when you need both browser and server features |
| Mobile | [Expo](../../stacks/mobile/expo/guide.md) for Android and iOS |
| Desktop | [Tauri](../../stacks/desktop/tauri/guide.md) for a desktop application |
