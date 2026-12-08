---
name: rgx-plan
description: Translate an approved Rigel specification into a small implementation design and verifiable tasks.
---

# Plan the change

Before any phase action, run `rigel contract 2`. If it fails, stop and ask the user to run setup again from the installation source that supplied these skills. Explain the issue in their language.

Use when explicitly invoked. Start with `rigel context plan <id> --json`. Run `rigel approval <id> --check`, then `rigel prepare plan <id>`. Read the approved spec and visual materials, applicable `AGENTS.md`, `.rigel/engineering.md`, and relevant stack guidance. Inspect only the code touched by the requirements and the boundaries it crosses. When the application has not been scaffolded, scope the plan against the approved roadmap profile and use `rigel guide <profile>`.

In `design.md`, trace one normal path and one material failure through the concrete entry point, owning feature, data boundary and visible result. Use the stack AGENTS map for placement and keep small features compact. Add permission, migration or concurrency details when the change crosses those boundaries. For UI, name the existing atoms, new feature compositions and responsive or platform states that need evidence.

If the context reports `coverage: true`, write `plan-coverage.json` beside the plan as a mapping for every scenario. With `named_tests: true`, use `{"S1":{"tasks":["T1"],"test":{"runner":"node","file":"tests/slots.test.mjs","name":"reserves an available slot"}}}`. Use one exact Node test name, a unittest `Class.test_method`, or a Cargo integration test name. Use task arrays for earlier coverage receipts. In `tasks.md`, start each task list item with a stable ID such as `T1` and link every requirement and scenario to a task and evidence. Order work by prerequisites. Include docs and actual target checks. Call out a consequential trade-off and ask for a decision if needed. Route scope changes to `/rgx-spec`.

Run `rigel checkpoint <id> plan --record` when the plan is complete. Record progress using `rigel progress <id>` during implementation and keep the plan documents stable. Summarize the approach and next manual action `/rgx-implement <id>`. End this phase.

Use the ID and artifact paths returned by the runner. If context is blocked, stop and show its short message and next manual command in the user's language. Resolve the prerequisite before preparing or editing phase artifacts.
