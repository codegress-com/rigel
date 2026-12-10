# Build an app with Rigel

[Home](../README.md) · [Install](install.md) · [Troubleshooting](troubleshooting.md)

Build a small reading list you can open in a browser. First you'll add and keep links, then you'll add the ability to mark links as read. You can use the same sequence with an idea of your own.

## Build your first app

Follow the equipment lending desk from installation to handoff in the [English tutorial](tutorial/README.md) or [Czech tutorial](tutorial/cs.md).

## Adopt an existing app

1. Open the existing repository's main folder in your assistant and start `rgx-onboard`.
2. Ask the assistant to show what it observed about the app, how it runs, and which behaviors it could verify. Confirm the baseline and correct assumptions before approving it.
3. Start `rgx-status` to see the next step. Use `rgx-spec` to define a scoped change from that baseline and follow the same build and review cycle.

## Resume work and find outputs

Reopen the same app folder and run `rgx-status`. To return to a particular change, tell the assistant its title or ID. Ask the assistant to open the relevant file if you prefer to read it alongside the chat.

- **Product decisions and roadmap:** `.rigel/brief.md` and `.rigel/product/`
- **Current change and reports:** `.rigel/changes/` and `.rigel/reports/`
- **Accepted behavior and archived work:** `.rigel/specs/` and `.rigel/archive/`
- **App instructions and source:** The app's `README.md`, `Makefile`, and `docs/` alongside its code

[Workflow reference](workflow.md) · [Troubleshooting](troubleshooting.md)
