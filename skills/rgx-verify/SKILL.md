---
name: rgx-verify
description: Run the project Makefile against approved source and capture actual verification and target coverage.
---

# Verify implemented behavior

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. Run `rigel context verify <id> --json` before preparing notes. If the app has no source commit, return to implementation and do not prepare verification. Run `rigel checkpoint <id> plan --check` and `rigel prepare verify <id>` at the application's Git root. Run `rigel verify <id>`. Use its machine-readable result and Makefile log. If a required check failed or stopped early, report explicitly what ran, what failed, and what was skipped.

For changes with `named_tests: true`, run `rigel scenario-run <id> <scenario-id>` for each case after Make passes. Rigel runs the planned test and checks its framework result. Use `--command <executable> <arguments>` only for earlier coverage receipts. Inspect actual assertions and target coverage; report missing devices or checks as blockers.

Complete `verification.md` with expected versus actual scenario results, commands, platforms, and any limits. If the spec calls for visual evidence, inspect the implemented UI on the intended target and store screenshots or traces under the change's `implemented-ui/` folder. Write `coverage.json` there as an object mapping each agreed target slug to its relative PNG or Playwright trace. For example, record `{"desktop":"desktop.png","narrow":"narrow.png"}` for responsive work. For responsive work capture the equivalent desktop and narrow states for comparison with the approved reference. Keep reviewed previews in `ui/` stable. Include responsive, failure, keyboard or touch, and platform-specific checks required by this change. Use the current verification receipt and compact results in `verify.log`. Use `rigel readiness --check` before quoting earlier readiness. Read only the relevant scan findings. Capture the implemented initial, intermediate and outcome states on each agreed target so the reviewer can compare them with the selected preview. Give images to the reviewer as images.

Rerun after changing application source. Run `rigel verify <id> --check` before suggesting independent review. An unavailable required target, incomplete scope, or failed check keeps this phase open even when the Makefile passed. Report the evidence paths and suggest either implementation fixes or `/rgx-review <id>`. End this phase.

Use the ID and artifact paths returned by the runner. If context is blocked, stop and show its short message and next manual command in the user's language. Resolve the prerequisite before preparing or editing phase artifacts.

Read the build, lint and docs target coverage printed by Rigel. A syntax-only check reports its file. A documentation entry-point check covers presence and nonempty text. Treat unreported or command-only coverage as limited to its actual evidence. Explain any missing analysis rather than presenting it as checked.
