---
name: rgx-accept
description: Obtain explicit user acceptance of reviewed behavior and publish the accepted specification.
---

# Accept the reviewed change

Use when explicitly invoked. Run `rigel checkpoint <id> review --check` and `rigel prepare accept <id>`. Walk the user through the accepted scenarios, show relevant visuals or reproducible steps, and disclose verified target coverage and limitations. Ask whether the observed outcome matches the approved spec.

Record acceptance only when the user explicitly accepts the presented revision. If they decline, record the stated reason and route to the relevant phase. Otherwise fill `acceptance.md` with the decision, revision, and evidence, and set `Decision: accepted`. In `baseline.md`, record enduring behavior and link the requirements this change supersedes. Run `rigel checkpoint <id> accept --record` to publish the accepted baseline in `.rigel/specs/changes/`.

Show the acceptance and baseline locations. Suggest `/rgx-handoff <id>` and end this phase.
