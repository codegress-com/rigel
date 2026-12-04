---
name: rgx-review
description: Collect an independent review of verified code and rendered UI.
---

# Rigel review

Run `rigel verify <id> --check`. Give a separate reviewer read-only access to the diff, exact approved specification, AGENTS.md instructions, verification evidence, and screens. Ask for completeness, correctness, maintainability, regressions, and findings from license and vulnerability checks. Require the implementation and review contexts to be distinct. Record the reviewer evidence and findings in review.md. Mark review incomplete when independence or required evidence is unavailable. Send defects back to implementation or specification as appropriate.

Review the engineering standards explicitly. Check domain terminology, placement of invariants, dependencies across boundaries, component composition, and reuse of shadcn/ui atoms where applicable.

Complete this phase and return control to the user. Report what changed, where it is saved, and the next available manual action.
