<p align="center">
  <img src="assets/rigel-logo.svg" alt="/rigel" width="640">
</p>

<h1 align="center">rigel</h1>

Rigel guides application changes from a conversation to an approved specification, verified code, and a handoff for manual deployment. You start each phase in your coding agent. A shared Makefile makes the project operable from a terminal or CI.

## Quick start

Requirements: Python 3.11 or newer, Git, and GNU Make. Stack profiles require additional tools such as Node.js, pnpm, OSV-Scanner, and native build tools.

```sh
make doctor
make verify
./bin/rigel profiles
./bin/rigel install-skills /path/to/your/agent/skills
```

Add the repository's `bin/` directory to the PATH used by your agent. Invoke the `rgx-new` skill for a new application or `rgx-onboard` for an existing repository, using your agent's skill invocation syntax.

You can also scaffold directly:

```sh
./bin/rigel init web/nextjs ../example-app
cd ../example-app
make install
make run
```

## Current scope

Rigel includes guided skills, pinned web, mobile, and desktop generator profiles, and an adoption workflow for existing codebases. Scripts scaffold projects and workflow documents, run Makefile checks, and verify that approvals, plans, reviews, and handoffs refer to the current inputs. The engineering and stack guides cover domain boundaries, UI composition, dependencies, and target-specific verification. Use the user guide for manual phases and the development guide for command and evidence contracts.

- [User guide](docs/user-guide.md)
- [Development guide](docs/development.md)
- [Project workflow specification](.rigel/specs/workflow.md)
- [Issue and contribution guidance](CONTRIBUTING.md)
- [Brand mark](assets/rigel-symbol.png)
- [MIT License](LICENSE)
