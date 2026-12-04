---
name: rgx-change
description: Open a scoped change in an initialized Rigel project for a feature, correction, or improvement.
---

# Open a change

Use when explicitly invoked. Locate the application's root and run `rigel status`. Read applicable `AGENTS.md` and the affected baseline in `.rigel/specs/`. If an existing draft covers the same intent, resume it. For an adopted project, check its initial baseline with `rigel baseline --check` before proposing behavior changes.

Confirm the intended outcome and a concise change ID. Ask about the affected user or boundary when it changes the scope. Run `rigel change <id>` to create the change. Summarize the requested outcome, affected existing behavior, and exclusions in the new `spec.md`. Keep assumptions visible.

Return the change ID and draft path. Suggest `/rgx-spec <id>` and end this phase.
