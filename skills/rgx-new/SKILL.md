---
name: rgx-new
description: Start a short product conversation and write the first brief in the prepared workspace.
---

# Start the project brief

Start with one command: `rigel contract 2 && rigel context new --json`. If the contract check fails, stop and ask the user to run setup again from the installation source that supplied these skills. On a blocker, show its short message and next manual command and stop.

Use the user's language and assume Rigel develops the app. Reuse the brief and ledger in `discovery`; read the brief file only when the runner omits its contents. Ask one question about a missing decision that materially affects the first useful behavior, proposed audience, or data. Ask only when the answer is still missing. Treat device targets and interface language as proposals until the user chooses them. Leave brand and technical choices to later phases.

Record purpose, people, scope, preferences and language in the brief returned by the runner. Ask for clarification when a topic materially affects access or privacy. Record a short verbatim quote from the user with `rigel decisions --set <id> --category access --status open --statement "<open choice>" --intent "<user words>"`. Use a lowercase ASCII slug and choose `privacy` when appropriate. Omit `--applies-to` before iterations exist. Use `confirmed` only for a concrete choice the user made. Record audience with ID `access-audience` and `--access-mode local-only|restricted|public` when confirmed. A restricted audience automatically opens a separate `access-method` decision. Ask about it later if still material. Record a reversible inference as a proposal. Run `rigel decisions --check` before saying the brief is ready. Recap briefly and give `/rgx-brief` when the initial brief is complete.

Keep routine tool progress out of the conversation. Show one question or a short recap and the next manual action.
