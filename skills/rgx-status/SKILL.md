---
name: rgx-status
description: Inspect draft or project state and explain the next available manual Rigel phase.
---

# Check progress

Use when explicitly invoked. Run `rigel status <root>` with the application root or draft parent. When several changes exist, use the ID named by the user or ask which one they want to inspect if that affects the next action.

Use the machine output for current checkpoint state. Read the relevant draft or change notes to decide whether human input, implementation, review, or evidence is still needed. For a preapproval draft, suggest `/rgx-init`, `/rgx-ui`, or `/rgx-spec` according to actual stage. For a verified revision, respect pending findings, target checks, user decisions, and the stamp status. A file's presence alone cannot satisfy a checkpoint.

Report the last completed step, the immediate blocker if there is one, and one next manual command. End this phase without changing project state.
