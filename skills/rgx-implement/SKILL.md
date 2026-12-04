---
name: rgx-implement
description: Build the approved change in task order and prepare its source revision for verification.
---

# Implement the change

Use when explicitly invoked. Run `rigel checkpoint <id> plan --check` and `rigel prepare implement <id>`. Read the accepted proposal, plan, applicable `AGENTS.md`, engineering policy, and relevant stack guide. Inspect Git state and protect the user's existing changes.

Follow task order. Keep business decisions out of rendering and tools, validate access and data at the owning boundary, and keep app-specific compositions above shared UI atoms. Implement failure behavior and migrations within the accepted scope. Run focused Make targets as appropriate. For a dependency change, review the lockfile diff and run `make cve` and `make licenses` before treating the dependency as settled.

Update affected app docs in the regular project tree. Record each stable task ID using `rigel progress <id> --set T1 complete` or `blocked` and use `implementation.md` for implementation notes and local results. For browser-local persistence, run the storage recovery and overlap tests in the engineering policy and capture evidence for review. Keep `design.md` and `tasks.md` stable while executing; a material design change goes back to planning, and a behavior change goes back to specification approval. Bring only intended application files into a local Git revision before verification, including the first time. If the environment blocks Git writes, give the app root and exact staging and commit commands for the intended paths.

Report completed work and any remaining blockers. When ready, suggest `/rgx-verify <id>`. End this phase.
