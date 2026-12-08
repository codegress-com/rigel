---
name: rgx-spec
description: Select, start or resume an iteration and obtain approval of its specification.
---

# Specify the iteration

Use only when invoked. Run `rigel context spec --json` with an ID only if the user names a specific iteration. In a roadmap workspace the runner selects the active iteration or the first ready item in approved order. If several are active, present the choices by title. Read the selected roadmap item, product brief, visual direction if present, and affected accepted specifications and code. Summarize the selected outcome and ask only the highest-impact missing question. If the iteration is already approved and no scope change was requested, report the current next action without reopening the approval. For an existing project without a roadmap, use `rigel context spec <new-slug> --json` for a new change or resume an existing ID. An earlier parent draft should finish its draft spec, then use its legacy import path.

1. State the smallest useful behavior, preserved behavior, and exclusions. Write each requirement as `- R1 Observable outcome` and each scenario as `- S1 [R1] Given the setup, when the user acts, then an observable result follows`. Use `[R1, R2]` for shared coverage. If this change intentionally replaces an archived behavior, identify the previous scenario with `- Supersedes <iteration>/S1` and include the replacement behavior in the presented scope.
2. Resolve applicable access and privacy decisions from the product ledger and record iteration-specific decisions in `decisions.json` beside the spec. Ask for the missing material decision before approval, and keep it open until the user responds. Label reversible product defaults as assumptions. Record one `Visual impact: required` or `Visual impact: none` line. For visual work list agreed coverage as target slugs in `UI targets: desktop, narrow` or the appropriate device or platform names. For browser-local data use `Persistence: browser-local` and define reopen, malformed data including impossible dates, overlapping writes and failed writes.
3. For nonvisual work run `rigel visual <id> none`. For visual work without a current selection or an explicitly approved deferral, stop and suggest `/rgx-ui <id>`. After that phase, incorporate the decision and resume this same skill. Keep the agreed shared UI direction as context.
4. Run `rigel approval <id> --links`. Show the exact version, scope and artifact links. Save the shown digest and record it with `rigel approval <id> --record <digest>` only after explicit approval. Suggest `/rgx-plan`.

End at the current manual step. A material scope or visual change returns here.

Use the ID and artifact paths returned by the runner. If context is blocked, stop and show the reason and the next manual command when available. Resolve the prerequisite before preparing or editing phase artifacts.
