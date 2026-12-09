---
name: rgx-archive
description: Close an accepted roadmap iteration and retain its documentation and revision evidence.
---

# Close the iteration

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. Identify the accepted active iteration from `rigel status` or the explicit ID. Check `rigel checkpoint <id> accept --check`. Name the relevant committed application documentation under `docs/`. Application docs belong in the normal project tree and should have been updated during implementation. If they need a change, return to implementation and reverify the revised source before acceptance.

Run `rigel archive <id> --doc docs/<file>`, repeating `--doc` for further affected documents. The runner stamps the accepted revision and documents and binds the retained log, scanner reports, test evidence, review, applicable UI proof and baseline. Keep the referenced files available for final regression and handoff. Run `rigel status`. Suggest `/rgx-spec` for the next prepared iteration, or `/rgx-regression` when the roadmap is complete. End this phase.
