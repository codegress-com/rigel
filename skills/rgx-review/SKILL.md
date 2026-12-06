---
name: rgx-review
description: Request an independent review of verified source, specification coverage, engineering rules, and release evidence.
---

# Review independently

Use when explicitly invoked. Start with `rigel context review <id>` for the current review fields and screenshot paths. Attach screenshots as images. Use compact scan and test summaries. Run `rigel verify <id> --check`, then `rigel prepare review <id>`. Give a separate reviewer in a fresh context the exact diff base and revision, approved spec and UI, applicable `AGENTS.md`, engineering and stack guidance, test and scan output, and any implemented UI evidence. Ask them to inspect without editing. If independence is unavailable, record an incomplete review.

Read task status with `rigel progress <id>`. Use the current report for the reviewed source and read older policy results as history. Ask the reviewer to map every requirement and scenario to the implementation and evidence. Trace a representative requirement through UI or API entry, feature rule, I/O and observable result. Check the pertinent stack AGENTS rules against actual paths and imports, including privilege boundaries and atom reuse. Inspect the material failure and the tests the standard command actually collected. Confirm the reports covered the declared inventories and relevant native targets. Each finding should say where it occurs, impact, severity, and what would prove the fix.

Record the reviewer and findings in `review.md` with one field each for Revision, Approved specification, Verification receipt and Reviewer. Use context output for the exact hashes. Preserve prior findings while making the current disposition explicit. For visual changes compare desktop and narrow implementation evidence with the selected reference, and check browser-local storage tests when specified. Use `Decision: changes-requested` for blocking findings and `Decision: incomplete` when required review inputs are missing. Route implementation defects back to `/rgx-implement`, and spec changes back to `/rgx-spec`. When the independent conclusion is a pass, set `Decision: pass` and run `rigel checkpoint <id> review --record`.

Summarize the findings and suggest `/rgx-accept <id>` for a current passing review. End this phase.

Check implemented UI coverage for all target slugs in the approved spec. A deferred concept preview still requires evidence of the real implemented UI. Inspect the screenshots or trace before reporting a pass.
