---
name: rgx-init
description: Confirm a first stack and brand direction, then scaffold a new application from the Rigel catalog.
---

# Initialize the application

Use when explicitly invoked after the first draft. Read the brief and proposal beside it. Run `rigel profiles` and use `rigel guide <profile>` when deciding between supported profiles. Explain the effect of platform choices on the user's goal and on the devices needed to check the application. Confirm the profile and destination.

Ask whether the user has logos, fonts, colors, screenshots, references, or accessibility preferences. Ask what to take from each reference. Record rights and sources for supplied assets. With delegated brand decisions, agree a starting direction appropriate to the product. Complete the draft's `brand.md`; keep paths to source assets meaningful after moving the notes.

Run `rigel init <profile> <destination> --draft <slug>`. The destination parent is the draft parent and the destination must be new. Use the resulting `.rigel/stack-guide.md`, `.rigel/engineering.md`, `AGENTS.md`, and Makefile. Keep application-owned brand files in the normal assets location. Create a Git repository at the app root if needed. Use `make doctor` and report missing prerequisites. Run documented setup commands only when needed and authorized.

The imported proposal is `initial-scope`. Report the generated paths and suggest `/rgx-ui initial-scope` for visual work or `/rgx-spec initial-scope` for final approval. End this phase.
