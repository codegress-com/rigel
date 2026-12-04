---
name: rgx-verify
description: Run the project Makefile against approved source and capture actual verification and target coverage.
---

# Verify implemented behavior

Use when explicitly invoked. Run `rigel checkpoint <id> plan --check` and `rigel prepare verify <id>` at the application's Git root. Run `rigel verify <id>`. Use its machine-readable result and Makefile log. If a required check failed or stopped early, report explicitly what ran, what failed, and what was skipped.

Complete `verification.md` with expected versus actual scenario results, commands, platforms, and any limits. If the spec calls for visual evidence, inspect the implemented UI on the intended target and store screenshots or traces under the change's `implemented-ui/` folder. For responsive work capture the equivalent desktop and narrow states for comparison with the approved reference. Keep reviewed previews in `ui/` stable. Include responsive, failure, keyboard or touch, and platform-specific checks required by this change. Check the actual CVE and license reports and their inventory coverage.

Rerun after changing application source. Run `rigel verify <id> --check` before suggesting independent review. An unavailable required target, incomplete scope, or failed check keeps this phase open even when the Makefile passed. Report the evidence paths and suggest either implementation fixes or `/rgx-review <id>`. End this phase.
