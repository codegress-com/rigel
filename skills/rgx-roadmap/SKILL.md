---
name: rgx-roadmap
description: Present an ordered roadmap of usable increments and record user approval.
---

# Order the iterations

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. Run `rigel context roadmap --json`; show the blocker message and manual next command if blocked. Then read the product brief, agreed direction if applicable, and current roadmap. Use `rigel profiles` and the matching guide to suggest a stack based on the user's target. Explain only the choices that materially affect the outcome. For a new workspace without configured application code, run `rigel profile-preflight <profile>` before asking to approve the roadmap. It resolves the starter lockfiles and runs the default CVE and license checks in a disposable folder. If blocked, explain the affected dependencies and report scope in plain language. Offer `web/vanilla` for a focused web app if browser standards and Node built-ins fit its brief. For a new product UI with shared forms, data tables, layered views or multiple reusable interactions, offer the Next.js web profile with the shadcn/ui setup when its preflight passes. Explain the affordance and dependency tradeoff. An explicitly approved small `web/vanilla` profile still needs the same visual craft, reusable primitives, and a checked running screen. If the owner explicitly requests a project-only policy proposal, pass each agreed SPDX identifier separately with `--allow-license <id>` and give the approved rationale with `--reason <text>`. Keep the shared defaults and let the owner review the exact policy printed with the roadmap. Never translate a scanner result into permission by yourself.

Write `.rigel/product/roadmap.json` with a supported `profile` and ordered `iterations`. Each item has a stable lowercase `id`, a short user-facing `title`, an observable `outcome`, and `depends_on` containing IDs of earlier items. Deliver usable journeys in small increments. Keep optional scope out of the committed roadmap until it is chosen. Keep opened items' IDs, outcomes and dependencies intact. Record follow-up work as a new item, especially after closing an iteration.

Run `rigel roadmap` and present the ordered outcomes, dependencies, and stack. After explicit approval record the exact shown digest with `rigel roadmap --record <digest>`. Suggest `/rgx-spec` and end this phase.
