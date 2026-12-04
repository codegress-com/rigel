---
name: rgx-onboard
description: Adopt an existing repository into the Rigel workflow.
---

# Rigel onboard

Inspect the repository, regular project documentation, tests, build files, and applicable AGENTS.md instructions. Describe observed behavior and link it to evidence. Identify unverified assumptions. Run `rigel onboard <path>` only after confirming the intended root. Populate .rigel/onboarding.md with findings and prepare the baseline specification. Record it in .rigel/specs after explicit approval. Preserve existing project files and AGENTS.md. Reconcile existing Make targets with the recorded contract. Record verification coverage gaps before suggesting the change skill.

Use the engineering standards as a guide to describe the existing architecture and identify improvement opportunities without rewriting project organization during adoption.

Complete this phase and return control to the user. Report what changed, where it is saved, and the next available manual action.
