---
name: rgx-regression
description: Verify the current application revision across archived iterations.
---

# Verify the application

Use when explicitly invoked. Run `rigel regression` at the application root. The command requires the approved roadmap's iterations to be archived and runs the application's Make verification with dependency and test evidence. Report failures, missing target coverage and what actually ran. For a product regression or a missed requirement, use `/rgx-roadmap` for an explicit corrective iteration.

After Make passes, the runner lists the required archived scenarios. Re-run each on the current revision with `rigel scenario-run _product <iteration-id>/<scenario-id> --command <test-executable> <arguments>`. Inspect the assertions and logs. Also cover material end-to-end paths across iteration boundaries on the agreed targets. Link reproducible results, expected and actual behavior, and limits. Complete the printed `.rigel/product/regression.md` with that receipt, actual Target coverage, executable scenario evidence, and a single `Decision: pass` line when the scenarios pass. Run `rigel regression --record` to bind the scenario notes to the current Make result. Report the outcome and suggest `/rgx-handoff` once the intended product checks pass. End this phase.
