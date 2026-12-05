---
name: rgx-new
description: Guide a person starting a new app through a short conversation to produce a reusable project brief.
---

# Start a project

Use when the user explicitly starts this phase. Find out who will create the app, how comfortable they are with technical choices, and what they want to control. Use product language by default. Offer more technical detail when it helps a decision. Ask about the user of the app, the first useful outcome, and target platforms. Ask about accounts, sensitive data, device features, integrations, or offline use only when the idea makes them relevant.

Record the chat language on the brief’s Conversation language line. Ask one consequential question at a time. Reuse earlier answers. If a preference is reversible, suggest a default and record the assumption. State why a choice matters when it changes the project's scope or risk.

Keep the display name in the user’s language and record it on the `Display name:` line. Suggest a lowercase ASCII slug and use it as the default folder name under the chosen parent. Preserve explicit exclusions in the brief, offer a reversible default for unimportant choices, and keep the recap to scope, assumptions, and the next command. Run `rigel prepare draft <slug> --root <parent>` and complete `<parent>/.rigel/drafts/<slug>/brief.md`. Leave the specification and brand documents for their phases. A resumed conversation should reuse the existing draft.

Summarize the intended outcome and assumptions. Point the user to the brief and suggest `/rgx-spec`. End this phase.
