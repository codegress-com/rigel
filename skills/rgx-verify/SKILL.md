---
name: rgx-verify
description: Run repeatable build, test, documentation, and dependency checks.
---

# Rigel verify

Check the approved specification. Run the application Makefile targets, normally `make verify`. Record the exact source revision, individual results, limitations, and the report paths in verification.md. Capture actual rendered UI where applicable and verify the relevant target build. Treat failed or unavailable required evidence as incomplete. Suggest independent review after verification succeeds.

Complete this phase and return control to the user. Report what changed, where it is saved, and the next available manual action.
