---
name: rgx-onboard
description: Adopt an existing codebase of any stack, document observed behavior, and ask the user to approve its baseline.
---

# Adopt a repository

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. Confirm the application root, then inspect applicable `AGENTS.md`, manifests and lockfiles, build and CI configuration, routes or entry points, representative tests, and product documentation. Start read-only. Distinguish observed behavior, documented claims, and unverified assumptions. Ask the user about ambiguities that would change the baseline.

Run `rigel onboard <root>` if the project has no Rigel state. Resume existing onboarding from its artifacts and use `rigel prepare onboarding` at the root if a template is missing. Complete `.rigel/onboarding.md` and `.rigel/onboarding-baseline.md`. Link behavior to evidence. Keep existing operating instructions and Make targets. If the root lacked `AGENTS.md`, tailor its generated guidance to the actual conventions and commands. Use the reference Makefile to fill gaps in the root Makefile without replacing existing recipes. Inspect untrusted project commands before executing them.

Record actual ecosystem and target coverage. For an unsupported stack, document the verified commands and inventories and map them to the shared Make targets. A missing test or scanner stays a gap. Keep source refactors and architecture migrations for later proposals.

Run `rigel baseline`, present the baseline and uncertainties, then use `rigel baseline --record <digest>` only after explicit approval of that version. Report its path and recommend `/rgx-spec` once the baseline is accepted. End this phase.
