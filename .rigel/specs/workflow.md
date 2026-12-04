# Rigel workflow

A user starts phases explicitly in an existing coding agent. The same project state supports different hosts. A new application starts with a short conversation adapted to the user's experience. Its first scope is drafted before initialization. Adoption inspects an existing repository, preserves its operating instructions, records coverage gaps, and publishes observed behavior after explicit user approval.

A change proposes concrete requirements and acceptance scenarios, with visual states where applicable. A first design or redesign uses three comparable rendered options under one brand. Final approval covers the exact specification and selected visual inputs. An implementation plan maps all requirements to tasks and evidence.

The shared script layer prepares draft and change documents, imports new-project drafts, copies stack and engineering guidance, and checks that phase records still match their inputs. Users and independent reviewers make the judgments recorded by the workflow. Project code, user docs, the Makefile, and agent operating instructions live in the regular project tree. Proposals, accepted behavior, agent notes, and evidence live under `.rigel/`.

## Verification and acceptance

The application Makefile exposes doctor, installation, run, build, lint, test, documentation, vulnerability, and license actions. Verification executes the Makefile and records the result against a committed application revision, the approved specification fingerprint, and digests of the log and scan artifacts produced by the project runner. Rerunning verification, revising approved inputs, changing the source, or changing the output invalidates the dependent records. Project workflow notes and local reports can be updated without changing the application revision.

Independent review assesses specification coverage, correctness, maintainability, application rules, and the adequacy of the evidence. User acceptance requires a current passing review and publishes enduring behavior with links to superseded requirements. The final handoff packages the accepted source revision and build instructions for manual operation.
