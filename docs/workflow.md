# Workflow reference

[Home](../README.md) · [First app](user-guide.md#build-your-first-app) · [Troubleshooting](troubleshooting.md)

A **draft** describes a new app before it has a repository. A **change** proposes one set of behavior in an initialized app. A **baseline** records behavior you have accepted.

## Enter the workflow

- **New app** — Start with `rgx-new`, draft the scope with `rgx-spec`, and run `rgx-init`. Initialization imports the draft as `initial-scope`.
- **Existing app, first use of Rigel** — Approve the observed baseline in `rgx-onboard`, then open a scoped proposal with `rgx-change`.
- **App already in Rigel** — Propose an improvement with `rgx-change` or resume an open change with `rgx-status`.

## From scope to handoff

![Follow the arrows from scope to approval, build, verification and independent review, acceptance, and handoff. Lime marks the two user decisions.](../assets/docs/change-workflow.svg)

1. **Scope.** Use `rgx-spec <id>` to describe observable scenarios. For UI work, use `rgx-ui <id>` to compare three rendered options for a first design or redesign, or one for scoped work.
2. **Approve.** Return to `rgx-spec <id>` and explicitly approve the presented spec and its visual decision.
3. **Build.** Use `rgx-plan <id>` to map tasks to requirements, then `rgx-implement <id>` to build and commit locally.
4. **Check.** Use `rgx-verify <id>` to check the required targets. Use `rgx-review <id>` to record an independent verdict for the same revision.
5. **Accept.** Use `rgx-accept <id>` to review the agreed scenarios and explicitly accept the result. Rigel publishes the accepted behavior.
6. **Hand off.** Use `rgx-handoff <id>` to give the receiving team the accepted revision, reproducible build instructions, and known limits.

If a test or review finds an implementation issue, fix it and run verification and review again. If the agreed behavior or selected visuals change, return to `rgx-spec` for fresh approval and check the plan before implementing.

## Where Rigel keeps your work

![The app root contains source, Makefile, AGENTS.md, and docs. Inside .rigel, specs holds accepted behavior, changes holds work by ID, and reports holds verification evidence.](../assets/docs/project-files.svg)

- **Before initialization** — Find the brief under `<parent>/.rigel/drafts/<slug>/`.
- **Run or configure the app** — Start with the app's `README.md`, `Makefile`, and `docs/`. The `.rigel/project.json` file contains commands and inventory settings. Read `.rigel/engineering.md` and the stack guide when present.
- **Find accepted behavior** — Look under `.rigel/specs/` for the adopted baseline or under `.rigel/specs/changes/` for accepted changes.
- **Resume or hand off a change** — Open `.rigel/changes/<id>/` for the proposal, previews, plan, review, and `handoff.md`.
- **Check the evidence** — Find `verify.log` and `verification.json` under `.rigel/reports/<id>/`. The readiness result is in `.rigel/reports/readiness/`.

Generated projects ignore local report contents in Git. Share the relevant evidence separately when a reviewer or receiving team works from a different checkout.

[Technical workflow specification](../.rigel/specs/workflow.md) · [Runner and evidence reference](development.md)
