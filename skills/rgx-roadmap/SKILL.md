---
name: rgx-roadmap
description: Present an ordered roadmap of usable increments and record user approval.
---

# Order the iterations

Use when explicitly invoked. Run `rigel product roadmap`; read the product brief, agreed direction if applicable, and current roadmap. Use `rigel profiles` and the matching guide to suggest a stack based on the user's target. Explain only the choices that materially affect the outcome.

Write `.rigel/product/roadmap.json` with a supported `profile` and ordered `iterations`. Each item has a stable lowercase `id`, a short user-facing `title`, an observable `outcome`, and `depends_on` containing IDs of earlier items. Deliver usable journeys in small increments. Keep optional scope out of the committed roadmap until it is chosen. Keep opened items' IDs, outcomes and dependencies intact. Record follow-up work as a new item, especially after closing an iteration.

Run `rigel roadmap` and present the ordered outcomes, dependencies, and stack. After explicit approval record the exact shown digest with `rigel roadmap --record <digest>`. Suggest `/rgx-spec` and end this phase.
