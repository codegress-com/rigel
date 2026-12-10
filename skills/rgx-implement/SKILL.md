---
name: rgx-implement
description: Build the approved change in task order and prepare its source revision for verification.
---

# Implement the change

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. Start with `rigel context implement <id> --json`. Run `rigel checkpoint <id> plan --check` and `rigel prepare implement <id>`. Read the accepted proposal, plan, applicable `AGENTS.md`, engineering policy, and relevant stack guide. Inspect Git state and protect the user's existing changes. For a roadmap workspace with no `.rigel/project.json`, run `rigel scaffold <id>` only after the plan check. The runner uses the approved stack and preflight inventories and preserves the workspace. Run `make doctor`, `make install`, and `rigel readiness` separately. Report or resolve blocked dependencies before implementing. Continue with the generated engineering and stack rules.

Follow task order. Before adding a module, component or dependency, check who owns the behavior and which project convention already serves it. Use the stack AGENTS map for placement. Build through the normal entry point and exercise the material failure at the owning boundary. Keep app-specific compositions above shared UI atoms and verify that the normal Make test target collected the new suite. Run focused Make targets as appropriate. For a dependency change, review the lockfile diff and run `rigel readiness` after the lockfile changes. It runs both checks even if one fails. Prefer built-in test facilities for small scopes and justify a new test dependency.

For a new or substantially changed screen, build the shared shell and one fully working representative task before expanding the remaining screens. With a deferred concept, start from the visual direction and calibrate the running slice at desktop and narrow widths. Use a rendered comparable reference to calibrate type hierarchy, surface contrast, aligned controls, density and action placement. Keep established tokens and primitives. Keep a single obvious primary action, use an inset chevron for selects and avoid decorative rails, badge clutter and leftover template copy. Show the real task, no-results or invalid form, and result. If the slice is visibly generic or the user requests visual changes, fix it before calling the interface ready for review.

Implement runnable checks for the approved scenarios using the project's test suite and commit them with the change. Update affected app docs in the regular project tree. Record each stable task ID using `rigel progress <id> --set T1 complete` or `blocked` and use `implementation.md` for implementation notes and local results. For browser-local persistence, commit the app-specific browser adapter along with the source, then use `rigel storage-check` against the local app. Follow the engineering contract for all five scenarios and record browser limits. Keep `design.md` and `tasks.md` stable while executing; a material design change goes back to planning, and a behavior change goes back to specification approval. Bring only intended application files into a local Git revision before verification, including the first time. If the environment blocks Git writes, use `rigel source-recovery <specific-paths...>` to give the user exact staging and commit commands. Wait for the revision before suggesting verification.

Report completed work and any remaining blockers. For a roadmap iteration or a change with `coverage: true`, run `rigel checkpoint <id> implement --record` after confirming the clean application commit. Then suggest `/rgx-verify <id>`. End this phase.

Use the ID and artifact paths returned by the runner. If context is blocked, stop and show its short message and next manual command in the user's language. Resolve the prerequisite before preparing or editing phase artifacts.
