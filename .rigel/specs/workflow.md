# Rigel workflow

A user explicitly starts phases in their coding agent. A new workspace starts with initialization and a short conversation adapted to the user's experience. A detailed product brief and shared visual direction inform an ordered roadmap of usable increments. The first implementation scaffolds the selected stack in the same folder. Adoption preserves the existing repository's operating instructions, records coverage gaps, and publishes observed behavior after explicit user approval.

The specification phase resumes active work or opens the first ready roadmap item. It records observable requirements, relevant failures and the visual impact. A project design or major redesign uses three comparable rendered options. Approval binds the exact specification and visual references. The implementation plan maps requirements to stable tasks and evidence.

## Verification and delivery

The application Makefile exposes doctor, installation, run, build, lint, test, documentation, vulnerability and license actions. Verification executes the Makefile and binds its results, scan artifacts and test inventory to the committed revision and approved inputs. Plan and implementation checkpoints block later phases when their inputs change.

Independent review assesses specification coverage, correctness, maintainability, application rules and evidence. User acceptance requires a current passing review and publishes enduring behavior. Archive closes the accepted iteration against its revision and committed application documentation. Future revisions leave earlier acceptance records available.

Final regression runs against the current application after every agreed roadmap item has been archived. Final handoff requires current regression evidence and explicit acceptance of the presented revision. It packages the source reference and operating instructions for manual operation. Application code and documentation live in the regular project tree; AI workflow notes, approvals, specifications and local reports live under `.rigel/`.
