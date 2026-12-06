---
name: rgx-new
description: Start a short product conversation and write the first brief in the prepared workspace.
---

# Start the project brief

Use when explicitly invoked. Run `rigel product new` at the workspace root. Use any information the user already gave. Assume Rigel will guide and carry out development. Infer the preferred technical depth from the conversation and speak in product language. If experience is unclear, begin in plain language.

Ask one question at a time about the missing decision that would most change the first useful behavior or prevent a costly mistake. For example, ask who uses the app, what they need to do, or which device they have, only if the answer is still missing and material. A team of users is no reason to ask who will develop the app. Offer a reversible default for smaller choices. Leave branding, tooling, implementation, and a full discovery checklist for later phases. If access or privacy comes up, write the user's exact intent in `.rigel/product/decisions.json` as `open` until the user settles a concrete choice. For example, “only our volunteers” confirms the audience and leaves the access mechanism open. Preserve that distinction in the recap. Offer a recommendation as a proposal and wait for confirmation before describing it as the plan.

Record the outcome, intended users, known boundaries, working preferences and conversation language in `.rigel/brief.md`. Use a working display name when the user has not supplied one. Surface the working name alongside the compact recap at the end. Suggest `/rgx-brief` and end this phase.
