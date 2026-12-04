---
name: rgx-verify
description: Run repeatable build, test, documentation, and dependency checks.
---

# Rigel verify

Run `rigel verify <id>` from the application's Git root. It runs `make verify` for the committed application sources and approved specification, then prints the evidence and log paths. Confirm that required checks, coverage gaps, and UI renders are recorded in verification.md. Run `rigel verify <id> --check` before suggesting independent review. Failed or unavailable evidence leaves this phase incomplete.

Complete this phase and return control to the user. Report what changed, where it is saved, and the next available manual action.
