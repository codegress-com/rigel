---
name: rgx-handoff
description: Package the accepted source revision and build instructions for the team that will operate the application.
---

# Hand off source

Use when explicitly invoked. Start with `rigel context handoff <id>`. Run `rigel checkpoint <id> accept --check` and `rigel prepare handoff <id>`. Assemble a concise handoff around the accepted commit. Give a reproducible installation and build path through Make, artifact locations, tool and OS prerequisites, configuration variable names, data or migration steps, and links to application docs.

Link the accepted behavior, review, verification and target coverage. Include existing limitations and remaining work outside the accepted scope. Confirm that these links refer to the current approved change and revision and that the handoff contains no secrets. Run `rigel checkpoint <id> handoff --record` when complete.

Return the source reference and handoff location. The output is for manual operation by the receiving team. End this phase.
