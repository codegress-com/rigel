# Rigel user guide

## First use

Install the skills with `rigel install-skills <directory>`, using the skills directory supported by your coding agent. Put Rigel's `bin/` directory on the agent's PATH. Invoke the skills with your agent's skill syntax. This guide uses `/rgx-…`.

For a new app, start with `/rgx-new`. Rigel asks what the app should achieve, who will use it, and how much technical detail you want. It saves the draft in `.rigel/drafts/<slug>/` in the parent directory selected for the future app. Use `/rgx-spec` for the first scope, then `/rgx-init` to confirm the stack and gather your logo, fonts, colors, and references. Initialization imports the draft into the new application as the `initial-scope` change. The original draft remains available in the parent directory.

To use an existing app, start with `/rgx-onboard`. Rigel describes observed behavior and gaps, then asks you to approve the initial baseline. It preserves any existing `AGENTS.md` and Makefile and produces a reference for missing Make targets. Use `/rgx-change` for the next feature or fix. Use the same command for subsequent work on an app initialized by Rigel.

## Work on a change

Invoke the phases manually. Commands can use the current change or a supplied change ID.

| Skill | Outcome |
| --- | --- |
| `/rgx-change` | Opens a change folder and specification draft. |
| `/rgx-spec` | Documents scope and testable scenarios. A second invocation can approve the final specification after setup or UI selection. |
| `/rgx-ui` | Shows three comparable rendered options for a first design or redesign, or one preview for a scoped visual change. Saves the decision and preview evidence for spec approval. |
| `/rgx-plan` | Maps requirements to tasks and checks. Records the plan against the exact approved spec and visuals. |
| `/rgx-implement` | Implements planned behavior, application tests, and docs and prepares a committed source revision. |
| `/rgx-verify` | Runs the Makefile and records the result for that revision. Captures task and target coverage, including UI evidence when relevant. |
| `/rgx-review` | Requests an independent review of requirements, code, project conventions, docs, and verification. |
| `/rgx-accept` | Asks you to accept the reviewed result and publishes the change's accepted behavior. |
| `/rgx-handoff` | Prepares the accepted source revision and build instructions for the team operating the application. |
| `/rgx-status` | Shows your draft or change state and the next available phase. |

For a visual change, review a rendered preview and approve the final scope with its selected design before planning. For a change with no visual effect, proceed from the specification directly to the plan after approval. If promised behavior changes, approve the new spec. After a source edit, rerun verification and independent review. Missing required coverage or an unavailable independent reviewer leaves the corresponding phase incomplete.

## Find project outputs

| Location | Contents |
| --- | --- |
| `AGENTS.md`, `Makefile` | Project operating instructions and standard development targets |
| `docs/` and the app's normal source and assets directories | Application documentation, source, tests, and brand assets |
| `.rigel/project.json`, `.rigel/engineering.md`, `.rigel/stack-guide.md` when present | Configured stack commands and development guidance |
| `.rigel/specs/` | Accepted baseline and accepted behavior by change |
| `.rigel/changes/<id>/` | Draft scope, chosen UI, plan, progress, review, acceptance, and handoff |
| `.rigel/reports/<id>/` | Verification result, Makefile log, and supported dependency scan output |

An adopting team can use its existing stack. The built-in generator profiles are Next.js for web, Expo for Android and iOS, and Tauri for Windows and macOS. Run `rigel profiles` and `rigel guide <profile>` for their setup and coverage. The final deliverable is the accepted source and build guidance.

If a previously installed Rigel skill differs from the current copy, the installer stops before overwriting it. Remove or back up the old Rigel skill folders you intend to replace, then reinstall. This preserves manual modifications to installed skills.
