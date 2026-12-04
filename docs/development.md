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

## Deterministic phase operations

Use the shared Python command as the script layer behind the skills. Its templates live under `templates/`. `rigel prepare <kind> [id]` seeds missing documents and preserves edits. For new apps, `rigel prepare draft <slug> --root <parent>` seeds the brief, specification, and brand notes. `rigel init <profile> <destination> --draft <slug>` imports them within the generated project. Omit `--draft` when scaffolding directly from the CLI.

Use `rigel baseline` to get an onboarding draft fingerprint and `rigel baseline --record <digest>` after the user approves that version. Use `rigel approval <id>` and `rigel approval <id> --record <digest>` for a proposed change. Both record operations reject stale digests.

`rigel checkpoint <id> <stage> --record` records the inputs to a completed `plan`, `review`, `accept`, or `handoff`. `--check` reevaluates those inputs. The plan binds the approved specification to the design and tasks. Review also binds current passing verification and completed verification notes to the review report. Acceptance checks the review and publishes the completed baseline in `.rigel/specs/changes/`. Handoff checks acceptance. An editable note alone is insufficient to pass a checkpoint. Changing a recorded note or required input calls for the affected phase to be checked and recorded again.

Scripts check recorded decisions and artifact integrity. Skills and their reviewers determine whether the specification is adequate, the evidence covers the approved scope, the reviewer was independent, and the user actually approved or accepted the displayed result. Keep records for each decision and return to the manual phase when evidence is unavailable.

The generated Makefile uses `.rigel/tools/project.py`. Scan outputs produced by this runner during `rigel verify` live alongside the change's verification log and are fingerprinted in its JSON record. Standalone scans write under `.rigel/reports/`. Adopted projects with custom Make recipes should document where their evidence is produced and what it covers. Project copies generated before this change may still write scanner outputs to the shared reports directory.

## Extending the catalog

Place each new profile in `stacks/<platform>/<stack>/`. Provide `manifest.json`, `AGENTS.md`, and `guide.md`. Declare command argument arrays, tool prerequisites, and dependency inventory paths in the manifest. Pin the upstream generator and keep adaptation files small. For a replacement, record the expected upstream digest so a source drift stops scaffolding. Describe target-specific setup, architecture boundaries, UI, and what the Make targets can actually verify. Validate manifest changes with `rigel validate-catalog`.

## Maintainer workflow

1. Start from the latest `main` on a `feature/<short-name>` or `fix/<short-name>` branch.
2. Keep commits and pull request titles and descriptions in English.
3. Run `make verify` and record target-specific coverage. Update user documentation when commands, outputs, or behavior change.
4. Open a pull request into `main`. Review the changes, resolve review conversations, and require **verify** to pass before squash-merging.

Repository administrators manage GitHub enforcement for required reviews and CI checks, direct updates, and force pushes to `main`. The user-facing path for feedback and change requests is GitHub Issues.
