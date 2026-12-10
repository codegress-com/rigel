---
name: rgx-spec
description: Select, start or resume an iteration and obtain approval of its specification.
---

# Specify the iteration

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use only when invoked. Run `rigel context spec --json` with an ID only if the user names a specific iteration. In a roadmap workspace the runner selects the active iteration or the first ready item in approved order. If several are active, present the choices by title. Read the selected roadmap item, product brief, visual direction if present, and affected accepted specifications and code. Summarize the selected outcome and ask only the highest-impact missing question. If the iteration is already approved and no scope change was requested, report the current next action without reopening the approval. For an existing project without a roadmap, use `rigel context spec <new-slug> --json` for a new change or resume an existing ID. An earlier parent draft should finish its draft spec, then use its legacy import path.

1. State the smallest useful behavior, preserved behavior, and exclusions. Write each requirement as `- R1 Observable outcome` and each scenario as `- S1 [R1] Given the setup, when the user acts, then an observable result follows`. Use `[R1, R2]` for shared coverage. If this change intentionally replaces an archived behavior, identify the previous scenario with `- Supersedes <iteration>/S1` and include the replacement behavior in the presented scope.
2. Read the ledger with `rigel decisions --check --scope <id>`. Update an iteration-specific choice with `rigel decisions --scope <id> --set <key> --category access --status <status> --statement "<choice>" --intent "<user words>"`. Use category `privacy` for personal data. Separate `access-audience` (confirmed with `--access-mode local-only|restricted|public`) from `access-method`. Confirm the method only when the user has chosen how access is enforced. Ask for the missing material decision before approval, and keep it open until the user responds. Label reversible product defaults as assumptions. Record one `Visual impact: required` or `Visual impact: none` line. For visual work list agreed coverage as target slugs in `UI targets: desktop, narrow` or the appropriate device or platform names. For visual work add `UI states: initial, confirmation, error, outcome`, including intermediate states that apply. For browser-local data use `Persistence: browser-local` and define reopen, malformed data including impossible dates, overlapping writes and failed writes.
3. For nonvisual work run `rigel visual <id> none`. For visual work without a current selection or an explicitly approved deferral, stop and suggest `/rgx-ui <id>`. After that phase, incorporate the decision and resume this same skill. Keep the agreed shared UI direction as context.
4. Run `rigel approval <id> --links`. Show the exact version, scope and artifact links. Save the shown digest and record it with `rigel approval <id> --record <digest>` only after explicit approval. Suggest `/rgx-plan`.

End at the current manual step. A material scope or visual change returns here.

Use the ID and artifact paths returned by the runner. If context is blocked, stop and show its short message and next manual command in the user's language. Resolve the prerequisite before preparing or editing phase artifacts.

For new named-test specifications record one `Data impact: none`, `Data impact: write` or `Data impact: update` line. Use update when an action changes an existing record. For writes add distinct `- Risk invalid-input S2` and `- Risk failed-write S3` lines referencing approved scenarios. For updates also map `- Risk stale-update S4`. Describe the observed record state after failure and whether an existing edit survives.
