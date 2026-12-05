---
name: rgx-init
description: Confirm a first stack and brand direction, then scaffold a new application from the Rigel catalog.
---

# Initialize the application

Use when explicitly invoked after the first draft. Run `rigel context init [draft-id]` and read the brief and proposal it lists. Run `rigel profiles` and use `rigel guide <profile>` when deciding between supported profiles. Explain the effect of platform choices on the user's goal and on the devices needed to check the application. Confirm the profile and destination.

Ask whether the user has logos, fonts, colors, screenshots, references, or accessibility preferences. Ask what to take from each reference. Record rights and sources for supplied assets. With delegated brand decisions, agree a starting direction appropriate to the product. Complete the draft's `brand.md`; keep paths to source assets meaningful after moving the notes.

Run `rigel init <profile> --draft <slug> --parent <parent>` to use the slug as the folder name. If the user named another valid folder, pass it as the destination under the draft parent. The scaffold creates its own Git root and Makefile-first README. Use `make doctor` and `make install` separately. Wait for the install exit status, then run `rigel readiness` at the app root. Wait for both checks and confirm with `rigel readiness --check`. A started or interrupted command is pending. Link the current reports and explain blocked or missing coverage before implementation. Isolated previews can still be assessed. Explain the affected packages and inventory and agree on a compatible dependency, profile, or explicit project policy decision. If the project owner approves a different project policy, record the rationale, affected inventories and resulting policy in the app development documentation. Preserve the global defaults. Keep application-owned brand files in the normal assets location.

Show the generated path and the next action printed by `rigel init`. For a project-scoped skill layout, include the printed recovery command for a new app-root session. End this phase.
