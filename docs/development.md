# Development

Run `make doctor`, `make install`, and `make verify` from the repository root. The command runner uses the Python standard library. Run `make run ARGS=profiles` to invoke a CLI action through Make. Set `PYTHON` to a supported interpreter if your default Python is too old.

## Project Makefile contract

- `make doctor` locates prerequisites for the selected project.
- `make install` installs dependencies. Generator profiles can create a first lockfile and subsequently use frozen installation.
- `make run`, `make dev`, and `make start` start the project's development process.
- `make build`, `make lint`, `make test`, and `make docs` run the configured checks.
- `make cve` and `make licenses` scan the configured inventories and write JSON evidence under `.rigel/reports/`.
- `make verify` combines the required checks.

The project controls its commands, inventories, and SPDX allowlist in `.rigel/project.json`. Check the Makefile and configured commands before running them in a repository you did not author. Missing coverage remains an incomplete check. Native dependency inventories and operating system prerequisites are part of target-specific verification.

A new scaffold needs application-specific tests when the first change is implemented. Expo's export validates the JavaScript bundle. Native Android and iOS targets have separate Make targets and prerequisites. Tauri requires a native toolchain and scans both of its configured lockfiles.

The initial CI runs Rigel's own contract and workflow tests. Generated project CI can call the same Makefile targets on its supported runners.

## Engineering standards

The [engineering policy](../policies/engineering.md) defines domain-driven boundaries, proportionate layering, and Atomic Design. New and adopted projects receive a copy in `.rigel/engineering.md`. Plan, implementation, and review skills use it to check the work. The Next.js profile provides `make ui-init` for the pinned shadcn/ui setup.

## Verification evidence

Run `rigel verify <change-id>` from the application's Git root to run `make verify` and record its actual result. The application files and the Makefile configuration must match the committed revision. Local specifications, change records, and generated reports can be edited independently. The approved specification fingerprint includes the referenced visuals stored with the change.

The result and captured output live in `.rigel/reports/<change-id>/verification.json` and `.rigel/reports/<change-id>/verify.log`. Project documents should link to the evidence from the run used for review. Review, acceptance, and handoff use `rigel verify <change-id> --check` to validate the commit, approval fingerprint, and log. Failed or interrupted runs leave no reusable passing record. The result covers the actual project Makefile checks. Independent review, target coverage, and user acceptance have their own evidence.
