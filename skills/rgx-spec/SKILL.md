---
name: rgx-spec
description: Write or revise testable requirements, then obtain explicit approval of the final scope and visual references.
---

# Specify the change

Use only when invoked. Run `rigel context spec [id]` first. Use the displayed draft or change paths and move the conversation into the recorded language. Files and machine fields keep the repository language.

1. State the smallest useful behavior, preserved behavior and exclusions. Assign IDs to requirements and observable scenarios. Ask only the highest-impact missing question.
2. Record one `Visual impact: required` or `Visual impact: none` line. For browser-local data use `Persistence: browser-local` and define reopen, malformed data including impossible dates, overlapping writes and failed writes.
3. In a parent draft, save the spec, rerun `rigel context spec <draft-id>` and give its next action. Stop before asking for final approval or preparing UI. After initialization, use the actual imported change ID.
4. In an initialized change, record `rigel visual <id> none` for explicitly nonvisual work. For a required preview use the recorded selection or explicit deferral from `/rgx-ui <id>`. Update the single Visual impact section and remove pending wording and old draft IDs.
5. Run `rigel approval <id> --links`. Show the exact version, scope and artifact links. Save the output digest before asking for approval. After explicit approval, record the saved digest using `rigel approval <id> --record <digest>`. Re-present if anything changed.

End at the current manual step. A material scope or visual change returns here.
