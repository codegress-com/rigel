---
name: rgx-init
description: Confirm a first stack and brand direction, then scaffold a new application from the Rigel catalog.
---

# Initialize the application

Use when explicitly invoked after the first draft. Read the brief and proposal beside it. Run `rigel profiles` and use `rigel guide <profile>` when deciding between supported profiles. Explain the effect of platform choices on the user's goal and on the devices needed to check the application. Confirm the profile and destination.

Ask whether the user has logos, fonts, colors, screenshots, references, or accessibility preferences. Ask what to take from each reference. Record rights and sources for supplied assets. With delegated brand decisions, agree a starting direction appropriate to the product. Complete the draft's `brand.md`; keep paths to source assets meaningful after moving the notes.

Run `rigel init <profile> --draft <slug> --parent <parent>` to use the slug as the folder name. If the user named another valid folder, pass it as the destination under the draft parent. The scaffold creates its own Git root and Makefile-first README. Use `make doctor`, then `make install` and `rigel readiness` from the generated app. Report missing tools, scan coverage and policy conflicts before implementation. Explain the affected packages and inventory and agree on a compatible dependency, profile, or explicit project policy decision. If the project owner approves a different project policy, record the rationale, affected inventories and resulting policy in the app development documentation. Preserve the global defaults. Keep application-owned brand files in the normal assets location.

The imported proposal is `initial-scope`. Report the generated paths and suggest `/rgx-ui initial-scope` for visual work or `/rgx-spec initial-scope` for final approval. End this phase.
