---
name: rgx-ui
description: Render and compare UI directions for a draft specification before final approval.
---

# Select a user interface direction

Use when explicitly invoked for visual scope. Read the change and relevant brand notes, project UI conventions, engineering policy, and stack guide. Pick the most consequential journey and define shared sample data, screen content, viewport, and interaction states. Use synthetic data for previews.

- For the first visual direction or a substantial redesign, render three genuinely different options. Keep brand and task fixed while varying information hierarchy, navigation, or layout.
- For a scoped visual change, show one preview with the existing system. Include the relevant loading, empty, error, disabled, or compact state when it affects the outcome.

Prefer a clickable flow when interaction affects the choice. Use previews on the intended platform when practical and state the limitations of substitutes. On compatible React surfaces, take shadcn/ui primitives as shared atoms. On native surfaces, use accessible platform primitives. Apply semantic tokens, clear hierarchy, appropriate density, contrast, keyboard or touch behavior, and visible focus.

Run `rigel prepare ui <id>`. Put preview evidence in the change's `ui/` and link it from `ui.md`. Ask the user to choose or adjust an option. If visuals cannot be shown, record the reason and ask whether to defer or approve from a concrete description. Record the decision, then suggest `/rgx-spec <id>` to approve the selected version. End this phase.
