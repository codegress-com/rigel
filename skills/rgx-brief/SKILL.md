---
name: rgx-brief
description: Clarify the product journeys, boundaries, and success criteria before planning iterations.
---

# Clarify the product

Start with one command: `rigel contract 2 && rigel context brief --json`. If the contract check fails, stop and ask the user to run setup again from the installation source that supplied these skills. On a blocker, show its short message and next manual command and stop.

Reuse the brief and ledger in `discovery`; read the brief file only when the runner omits its contents. Capture the journeys, material failure paths, target environments, access and data boundaries. Ask one question only when the answer changes the plan. A chat language does not establish interface locale or device targets. Label inferred behavior as a proposal. Use `rigel decisions --set <id> --category access --status <status> --statement "<specific choice>" --intent "<user words>"` for access or use category `privacy` for personal data. Keep `--intent` verbatim. Separate `access-audience` (confirmed with `--access-mode local-only|restricted|public`) from `access-method`. Confirm the method only when the user has chosen how access is enforced. Allow `open` or `assumed` while a concrete choice is unresolved. Use `confirmed` after the user chooses. Add `--applies-to <id>` for an iteration-specific choice. Validate with `rigel decisions --check` before completing.

Finish the returned detail and brand documents. Record exactly one `Product UI: required` or `Product UI: none` line. Recap the confirmed outcome briefly. Give `/rgx-ui` for a visible interface, or `/rgx-roadmap` for a nonvisual product.

Keep routine tool progress out of the conversation. Show one question or a short recap and the next manual action.

When the core user journey joins several roadmap iterations, identify it in the detailed brief and enter `Cross-iteration regression: required`. Explain the expected outcome in the user's language.
