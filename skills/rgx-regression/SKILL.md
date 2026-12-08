---
name: rgx-regression
description: Verify the current application revision across archived iterations.
---

# Verify the application

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. Run `rigel context regression --json` at the application root. If blocked, show the short message and next manual command. Then run `rigel regression`. The command requires the approved roadmap's iterations to be archived and runs the application's Make verification with dependency and test evidence. Report failures, missing target coverage and what actually ran. For a product regression or a missed requirement, use `/rgx-roadmap` for an explicit corrective iteration.

After Make passes, the runner lists the required archived scenarios. Re-run each on the current revision with `rigel scenario-run _product <iteration-id>/<scenario-id>`. Supply `--command` only for cases labeled as earlier coverage. Inspect the assertions and logs. Also cover material end-to-end paths across iteration boundaries on the agreed targets. Link reproducible results, expected and actual behavior, and limits. Complete the printed `.rigel/product/regression.md` with that receipt, actual Target coverage, executable scenario evidence, and a single `Decision: pass` line when the scenarios pass. Run `rigel regression --record` to bind the scenario notes to the current Make result. Report the outcome and suggest `/rgx-handoff` once the intended product checks pass. End this phase.

If the detailed brief marks cross-iteration regression as required, save at least one named journey in `.rigel/product/regression-plan.json` before running regression. Map each lowercase journey slug to an object with `outcome` and `test` (the same `runner`, `file`, and `name` fields as plan coverage). Run each printed `journey/<slug>` with `rigel scenario-run _product journey/<slug>`. Commit the test file and rerun regression whenever this plan changes.
