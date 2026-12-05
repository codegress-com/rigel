---
name: rgx-plan
description: Translate an approved Rigel specification into a small implementation design and verifiable tasks.
---

# Plan the change

Use when explicitly invoked. Start with `rigel context plan <id>`. Run `rigel approval <id> --check`, then `rigel prepare plan <id>`. Read the approved spec and visual materials, applicable `AGENTS.md`, `.rigel/engineering.md`, and relevant stack guidance. Inspect only the code touched by the requirements and the boundaries it crosses.

Describe the affected modules and ownership, implementation choices, permissions or data flows, compatibility and migration concerns, and verification prerequisites in `design.md`. Keep lightweight features compact. For complex business behavior, locate invariants and adapters explicitly. For visual work, map layouts and states to existing components and identify the few new primitives or compositions needed.

In `tasks.md`, start each task list item with a stable ID such as `T1` and link every requirement and scenario to a task and evidence. Order work by prerequisites. Include docs and actual target checks. Call out a consequential trade-off and ask for a decision if needed. Route scope changes to `/rgx-spec`.

Run `rigel checkpoint <id> plan --record` when the plan is complete. Record progress using `rigel progress <id>` during implementation and keep the plan documents stable. Summarize the approach and next manual action `/rgx-implement <id>`. End this phase.
