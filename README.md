<p align="center">
  <img src="assets/rigel-logo.svg" alt="/rigel" width="640">
</p>

<h1 align="center">rigel</h1>

Rigel guides application changes from a conversation to an approved specification, verified code, and a handoff for manual deployment. You start each phase in your coding agent. A shared Makefile makes the project operable from a terminal or CI.

## Quick start

In a terminal with Git, Python 3.11 or newer, and GNU Make:

```sh
git clone https://github.com/codegress-com/rigel.git "$HOME/rigel"
export PATH="$HOME/rigel/bin:$PATH"
rigel doctor
rigel profiles
```

Copy the skills to the directory your local coding agent uses. Choose one:

- `rigel install-skills "$HOME/.agents/skills"` for an agent that uses the shared skills directory.
- `rigel install-skills "$HOME/.claude/skills"` for an agent that uses that directory.

Open your agent in the parent folder where the new app should be created. Invoke `rgx-new` using the agent's skills picker, `$rgx-new` mention, or `/rgx-new` command, according to its interface. For an existing Git repository, open the repository and invoke `rgx-onboard`.

- [Installation and setup help](docs/install.md)
- [Build your first app from idea to handoff](docs/user-guide.md#build-your-first-app)
- [Adopt an existing app](docs/user-guide.md#adopt-an-existing-app)

## Current scope

Rigel includes guided skills, pinned web, mobile, and desktop generator profiles, and an adoption workflow for existing codebases. Scripts scaffold projects and workflow documents, run Makefile checks, and verify that approvals, plans, reviews, and handoffs refer to the current inputs. The engineering and stack guides cover domain boundaries, UI composition, dependencies, and target-specific verification. Use the user guide for manual phases and the development guide for command and evidence contracts.

- [User guide](docs/user-guide.md)
- [Development guide](docs/development.md)
- [Project workflow specification](.rigel/specs/workflow.md)
- [Issue and contribution guidance](CONTRIBUTING.md)
- [Brand mark](assets/rigel-symbol.png)
- [MIT License](LICENSE)
