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

This initial implementation includes skill instructions, stack manifests, project scaffolding, adoption support, a portable Makefile, approval fingerprints, and verification records tied to committed source. Skills guide artifact-based plan, review, and acceptance steps. Those steps depend on the appropriate agent capabilities and user decisions. See the development guide for verification coverage.

- [User guide](docs/user-guide.md)
- [Development guide](docs/development.md)
- [Project workflow specification](.rigel/specs/workflow.md)
- [Issue and contribution guidance](CONTRIBUTING.md)
- [Brand mark](assets/rigel-symbol.png)
- [MIT License](LICENSE)
