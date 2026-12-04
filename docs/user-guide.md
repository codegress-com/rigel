# Rigel user guide

## Start or adopt a project

Install the skills with `rigel install-skills <directory>`, using the skills directory supported by your coding agent. Make the shared `rigel` command available to the agent.

Invoke `rgx-new` for a new project. Rigel asks about the intended users, application goals, platforms, and preferred level of technical detail. With `rgx-onboard`, point Rigel at an existing repository. The skill gathers evidence from code, tests, and docs and asks you to confirm baseline behavior. An existing `AGENTS.md` is preserved, and an existing Makefile is accompanied by a reference for the expected targets.

## Work on a change

| Skill | Outcome |
| --- | --- |
| `rgx-change` | Opens a proposed change and creates its specification draft. |
| `rgx-spec` | Captures requirements and acceptance scenarios and records approval for the presented specification and visual references. |
| `rgx-init` | Creates a project from a selected stack manifest and gathers brand direction. |
| `rgx-ui` | Presents three comparable designs for a first visual direction or redesign and a focused preview for a scoped change. |
| `rgx-plan` | Translates the approved specification into tasks and checks. |
| `rgx-implement` | Updates source code, tests, and application documentation. |
| `rgx-verify` | Runs Makefile checks, records results, and captures visual evidence where applicable. |
| `rgx-review` | Requests an independent review of code, requirements, project rules, and verification evidence. |
| `rgx-accept` | Gets explicit acceptance and updates accepted specifications. |
| `rgx-handoff` | Prepares an accepted source revision and documentation for manual deployment. |
| `rgx-status` | Shows progress and the available next action. |

Start phases yourself. For visually significant work, approve the final specification with its chosen visual reference before implementation. Before verification, commit the application and its build configuration in its own Git repository. The verification command binds the Makefile result to that revision and to the approved specification. Rerun verification and review after any code change. Review evidence is incomplete when a separate reviewer or required evidence is unavailable.

Project specifications and change records live in `.rigel/specs/` and `.rigel/changes/`. Application code, assets, the root Makefile, `AGENTS.md`, and application documentation are regular project files.
