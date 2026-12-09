---
name: rgx-accept
description: Obtain explicit user acceptance of reviewed behavior and publish the accepted specification.
---

# Accept the reviewed change

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. Start with `rigel context accept <id> --json`. Run `rigel checkpoint <id> review --check` and `rigel prepare accept <id>`. Run `rigel present-acceptance <id>` before asking for acceptance. Show the recorded revision, receipt and evidence. Walk the user through the accepted scenarios, show relevant visuals or reproducible steps, and disclose verified target coverage and limitations. Ask whether the observed outcome matches the approved spec.

Record acceptance only when the user explicitly accepts the presented revision. If they decline, record the stated reason and route to the relevant phase. Otherwise fill `acceptance.md` with the decision, revision, and evidence, and set exactly one `Decision: accepted` field. Record Revision, Presentation, Accepted by and Target coverage as separate fields. If the receipt changed, present the reviewed revision again. In `baseline.md`, record enduring behavior and link the requirements this change supersedes. Run `rigel checkpoint <id> accept --record` to publish the accepted baseline in `.rigel/specs/changes/`.

Show the acceptance and baseline locations. In a roadmap workspace suggest `/rgx-archive <id>`. For a project without a roadmap suggest `/rgx-handoff <id>`. End this phase.

Use the ID and artifact paths returned by the runner. If context is blocked, stop and show its short message and next manual command in the user's language. Resolve the prerequisite before preparing or editing phase artifacts.
