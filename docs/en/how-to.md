[Rigel](../../README.md) · [Documentation](README.md) · [Česky](../cs/how-to.md)

# Work on a Rigel project

## Adopt an existing application

Open its repository in the assistant and start `rgx-onboard`. Ask the assistant to show how the app runs, what it observed, and what it could verify. Correct the baseline before approving it, then use `rgx-status` and `rgx-spec` for the first scoped change.

## Resume work

Reopen the same project folder and start `rgx-status`. If you want a specific change, name it by title or ID. Ask the assistant to open its specification, current plan or verification output. [Find saved files](reference.md).

## Resolve a blocked phase

Read the first blocking message and use the next step in `rgx-status`. When verification or review identifies a defect, return to implementation and verify the corrected revision. When the approved scope needs to change, return to the specification. For installation, dependency or browser issues, see [detailed troubleshooting](../troubleshooting.md).
