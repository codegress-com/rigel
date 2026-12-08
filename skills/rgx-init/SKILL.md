---
name: rgx-init
description: Prepare a Rigel workspace in an empty app folder.
---

# Prepare the workspace

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. Use the user's open folder or the folder they explicitly named. Ask for the location only when it is unclear. Run `rigel init --root <folder>`. This creates local workflow files and a blank brief. The first approved iteration will scaffold application code.

When Rigel returns existing state, use `rigel status` and give its next action. For existing application code suggest `/rgx-onboard`. A pre-existing parent draft created by an earlier release can be completed using `rigel context init <draft-id>` and the documented legacy draft import. Never replace existing state.

Point out the workspace and suggest `/rgx-new`. End this phase.
