---
name: rgx-accept
description: Obtain explicit user acceptance of reviewed behavior and publish the accepted specification.
---

# Accept the reviewed change

Use when explicitly invoked. Start with `rigel context accept <id> --json`. Run `rigel checkpoint <id> review --check` and `rigel prepare accept <id>`. Run `rigel present-acceptance <id>` before asking for acceptance. Show the recorded revision, receipt and evidence. Walk the user through the accepted scenarios, show relevant visuals or reproducible steps, and disclose verified target coverage and limitations. Ask whether the observed outcome matches the approved spec.

Record acceptance only when the user explicitly accepts the presented revision. If they decline, record the stated reason and route to the relevant phase. Otherwise fill `acceptance.md` with the decision, revision, and evidence, and set exactly one `Decision: accepted` field. Record Revision, Presentation, Accepted by and Target coverage as separate fields. If the receipt changed, present the reviewed revision again. In `baseline.md`, record enduring behavior and link the requirements this change supersedes. Run `rigel checkpoint <id> accept --record` to publish the accepted baseline in `.rigel/specs/changes/`.

Show the acceptance and baseline locations. In a roadmap workspace suggest `/rgx-archive <id>`. For a project without a roadmap suggest `/rgx-handoff <id>`. End this phase.

Use the ID and artifact paths returned by the runner. If context is blocked, stop and show the reason and the next manual command when available. Resolve the prerequisite before preparing or editing phase artifacts.
