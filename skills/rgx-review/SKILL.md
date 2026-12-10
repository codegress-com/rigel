---
name: rgx-review
description: Request an independent review of verified source, specification coverage, engineering rules, and release evidence.
---

# Review independently

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. Start with `rigel context review <id> --json` for the current review fields and screenshot paths. Attach screenshots as images. Use compact scan and test summaries. Run `rigel verify <id> --check`, then `rigel prepare review <id>`. Give a separate reviewer in a fresh context the exact diff base and revision, approved spec and UI, applicable `AGENTS.md`, engineering and stack guidance, test and scan output, and any implemented UI evidence. Ask them to inspect without editing. If independence is unavailable, record an incomplete review.

Read task status with `rigel progress <id>`. Use the current report for the reviewed source and read older policy results as history. Ask the reviewer to map every requirement and scenario to the implementation and evidence. Trace a representative requirement through UI or API entry, feature rule, I/O and observable result. Check the pertinent stack AGENTS rules against actual paths and imports, including privilege boundaries and atom reuse. Inspect the material failure and the tests the standard command actually collected. Confirm the reports covered the declared inventories and relevant native targets. Each finding should say where it occurs, impact, severity, and what would prove the fix.

Record the reviewer and findings in `review.md` with one field each for Revision, Approved specification, Verification receipt and Reviewer. Use context output for the exact hashes. Preserve prior findings while making the current disposition explicit. For visual changes compare desktop and narrow implementation evidence with the selected reference, and check browser-local storage tests when specified. Use `Decision: changes-requested` for blocking findings and `Decision: incomplete` when required review inputs are missing. Route implementation defects back to `/rgx-implement`, and spec changes back to `/rgx-spec`. For changes with `coverage: true`, also save the independent outcome in `review-result.json`. Use the schema in the runner workflow evidence reference. Include the separate reviewer session reference, the current verification receipt, each scenario result file's SHA-256, concrete observations and all current findings. Read the assertion and log behind each scenario result to confirm that the command actually tests it. A missing reviewer, unsupported claim or unresolved blocking finding leaves review open. When the independent conclusion is a pass, set `Decision: pass` and run `rigel checkpoint <id> review --record`.

Summarize the findings and suggest `/rgx-accept <id>` for a current passing review. End this phase.

Check implemented UI coverage for all target slugs in the approved spec. A deferred concept preview still requires evidence of the real implemented UI. Compare shown screenshots or traces with the approved option on every target, including confirmation, error and final states when specified. For named-test changes with visual impact add a `visual` object to `review-result.json`. Key it by target, then state from `UI states` (default: initial and outcome). Each entry has `reference` (selected screenshot path relative to `ui/`, or null for a deferred preview), `implemented` (relative to `implemented-ui/`), `observation` and `matches` (boolean). Report any mismatch as blocking. For a scope with `design-quality-v1`, the independent reviewer also writes the implementation `visual_quality` scorecard from the current screenshots. Judge focal hierarchy, visual density, type, coherent primitives, action priority and narrow behavior on the implemented UI itself. Anchor the visual verdict in concrete screenshot locations. Treat template-looking hierarchy, inefficient whitespace around the core task, uncontrolled full-width stacking or tiny actions on narrow screens, and inconsistent alignment as rework when they diminish the product experience. A technically correct match can still have a P0–P2 visual finding. Rerender and reinspect after material fixes.

Use the ID and artifact paths returned by the runner. If context is blocked, stop and show its short message and next manual command in the user's language. Resolve the prerequisite before preparing or editing phase artifacts.

For a coverage-enabled change, the structured review has this shape. Use real receipt and scenario digests and evidence-based observations.

```json
{
  "reviewer": "Same reviewer as in review.md",
  "review_session": "Separate review session or review artifact reference",
  "verification_receipt": "<current Make receipt SHA-256>",
  "scenarios": {"S1": "<scenario-results/S1.json SHA-256>"},
  "checks": {
    "implementation": "What was traced through the actual implementation.",
    "engineering_rules": "Which applicable AGENTS.md and stack rules were checked.",
    "dependencies": "Which CVE and license evidence was inspected."
  },
  "findings": [{"summary": "Finding, location and impact", "blocking": false}]
}
```

For named-test specs with a Data impact field add `requirement_trace` to `review-result.json`. Key it by every requirement ID and record `entry`, `rule` and `write` as committed project-relative source files, `scenarios` as the sorted IDs covering that requirement, and `observation` as the actual trace through the rule, write and named test assertions. Use null for `write` when the requirement has no write boundary. A requirement covered by a data-risk scenario needs a write file.
