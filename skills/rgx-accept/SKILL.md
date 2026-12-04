---
name: rgx-accept
description: Guide user acceptance of the verified change.
---

# Rigel accept

Run `rigel verify <id> --check` and match the review evidence to the verified revision. Walk the user through the accepted scenarios and record explicit acceptance in acceptance.md. When required evidence passes and the user accepts, update the baseline in .rigel/specs and close the change. Suggest handoff.

Complete this phase and return control to the user. Report what changed, where it is saved, and the next available manual action.
