---
name: rgx-spec
description: Write or revise testable requirements, then obtain explicit approval of the final scope and visual references.
---

# Specify the change

Use when explicitly invoked. Before project setup, use the `spec.md` beside the brief prepared by `/rgx-new`. In an initialized project, use `.rigel/changes/<id>/spec.md`; `rigel prepare spec <id>` preserves any existing draft. Read the brief or affected accepted baseline and applicable instructions.

1. Work with the user on the smallest useful behavior. Use their vocabulary. Give each requirement an ID, and map each acceptance scenario to an observable result. Clarify role, validation, failure, recovery, or privacy cases that affect acceptance. Record scope exclusions and preserve relevant existing behavior.
2. Before setup, state the expected visual impact and any pending design decisions in the draft. Present the draft and suggest `/rgx-init`. For visual work in an initialized project, suggest `/rgx-ui <id>` until there is a selected visual reference or an explicit decision about how to proceed without one.
3. For final approval, link the selected evidence in `ui.md` and in the specification. Finish the required template fields and resolve assumptions that affect acceptance. Run `rigel approval <id>` and show the user that exact version and its important decisions. After explicit approval, run `rigel approval <id> --record <digest>` with the displayed digest. If inputs changed, present the revised version first.

A change to agreed behavior or approved visuals returns here. End the phase with the approval state and suggest `/rgx-plan <id>` only after approval is recorded.
