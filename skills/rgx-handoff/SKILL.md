---
name: rgx-handoff
description: Present the verified application for explicit final acceptance and hand off its source.
---

# Hand off source

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. For a roadmap workspace, start with `rigel product handoff`; it checks the regression and archived evidence and returns the template and receipt. Verify that the product-level scenarios required by the brief were actually exercised against this revision. Prepare `.rigel/product/handoff.md` with the current Regression receipt, Target coverage, expected and actual product scenarios, source revision, Make setup, configuration names, migration or data instructions, documentation links and known limits. Keep secrets out of the handoff. Run `rigel product-handoff` and show the exact revision and evidence. Ask the user to accept the complete application. Only after explicit acceptance record the shown presentation digest with `rigel product-handoff --record <digest>`. If archived evidence is missing or changed, recover the original artifacts before presenting final acceptance. For a material finding return to the roadmap and open a corrective iteration.

For an earlier project or adopted code without a roadmap, use `rigel context handoff <id>`, check the change acceptance, prepare its handoff, and record it with `rigel checkpoint <id> handoff --record`.

Return the source reference and handoff location. The output is for manual operation by the receiving team. End this phase.
