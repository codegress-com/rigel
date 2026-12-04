---
name: rgx-spec
description: Write or revise testable requirements, then obtain explicit approval of the final scope and visual references.
---

# Specify the change

Use when explicitly invoked. Before project setup, use the `spec.md` beside the brief prepared by `/rgx-new`. In an initialized project, use `.rigel/changes/<id>/spec.md`; `rigel prepare spec <id>` preserves any existing draft. Read the brief or affected accepted baseline and applicable instructions.

1. Work with the user on the smallest useful behavior. Use their vocabulary. Give each requirement an ID, and map each acceptance scenario to an observable result. Clarify role, validation, failure, recovery, or privacy cases that affect acceptance. Record scope exclusions and preserve relevant existing behavior.
2. Before setup, record `Visual impact: required` or `Visual impact: none` and any pending design decisions in the draft. Present it for feedback and suggest `/rgx-init`. End the draft phase here. Keep that visual-impact line current for an initialized project. Run `rigel visual <id> none` only when there is no visual impact and explain why in the spec. For visual work, route to `/rgx-ui <id>` until the user selects a verified option or explicitly defers. For requirements that store user data in the browser, include the line `Persistence: browser-local` and specify reopen, malformed data recovery, and overlapping writes.
3. For final approval, link the selected evidence in `ui.md` and in the specification. Finish the required template fields and resolve assumptions that affect acceptance. Run `rigel approval <id>` before asking for approval. It saves the presented digest to `presented.sha256`. Show the exact version, links, and important decisions. After explicit approval, pass that saved digest to `rigel approval <id> --record <digest>`. On resuming the conversation use the presented digest, even if current files now differ. If inputs changed, present the revised version first.

A change to agreed behavior or approved visuals returns here. End the phase with the approval state and suggest `/rgx-plan <id>` only after approval is recorded.
