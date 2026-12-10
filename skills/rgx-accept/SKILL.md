---
name: rgx-accept
description: Obtain explicit user acceptance of reviewed behavior and publish the accepted specification.
---

# Accept the reviewed change

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. Start with `rigel context accept <id> --json`. Run `rigel checkpoint <id> review --check` and `rigel prepare accept <id>`. Run `rigel present-acceptance <id>` before asking for acceptance. Show the recorded revision, receipt and evidence. Walk the user through the accepted scenarios, show relevant visuals or reproducible steps, and disclose verified target coverage and limitations. Ask whether the observed outcome matches the approved spec.

When the runner prints `Visual decision: explicit user approval required`, show the actual implemented screen on desktop and a narrow target as images or give the user a running preview to open. Cover the primary task and a meaningful form or outcome. Invite a concrete choice about visual quality separately from functional acceptance. If the user has not seen the result, ask them to open it and wait. If they dislike the result, capture what they see and return to `/rgx-implement` for visual rework, or `/rgx-spec` if an approved design commitment needs to change. A functional pass, a high reviewer score or a deferred concept does not stand in for the user's visual decision.

Record acceptance only when the user explicitly accepts the presented revision. If they decline, record the stated reason and route to the relevant phase. Otherwise fill `acceptance.md` with the decision, revision, and evidence, and set exactly one `Decision: accepted` field. Record Revision, Presentation, Accepted by and Target coverage as separate fields. For a required visual decision, add `Visual decision: accepted` only after express approval of the running UI, and `Visual evidence reviewed: <targets and screenshots or preview examined>`. A user may confirm behavior and design together when both are explicit. If the receipt changed, present the reviewed revision again. In `baseline.md`, record enduring behavior and link the requirements this change supersedes. Run `rigel checkpoint <id> accept --record` to publish the accepted baseline in `.rigel/specs/changes/`.

Show the acceptance and baseline locations. In a roadmap workspace suggest `/rgx-archive <id>`. For a project without a roadmap suggest `/rgx-handoff <id>`. End this phase.

Use the ID and artifact paths returned by the runner. If context is blocked, stop and show its short message and next manual command in the user's language. Resolve the prerequisite before preparing or editing phase artifacts.
