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

Use `rigel baseline` to get an onboarding draft fingerprint and `rigel baseline --record <digest>` after the user approves that version. Use `rigel approval <id>` and `rigel approval <id> --record <digest>` for a proposed change. The first approval command persists the exact presented digest. The record command requires a matching presentation, complete scope, and any required visual decision. Both record operations reject stale digests.

`rigel checkpoint <id> <stage> --record` records the inputs to a completed `plan`, `review`, `accept`, or `handoff`. `--check` reevaluates those inputs. The plan binds the approved specification to the design and stable task IDs. Track completion separately using `rigel progress <id> --set T1 complete`, `blocked`, or `pending`; read it with `rigel progress <id>` or the project status. Review also binds current passing verification and completed verification notes to the review report. Acceptance checks the review and publishes the completed baseline in `.rigel/specs/changes/`. Handoff checks acceptance. An editable note alone is insufficient to pass a checkpoint. Changing a recorded note or required input calls for the affected phase to be checked and recorded again.

Scripts check recorded decisions and artifact integrity. Skills and their reviewers determine whether the specification is adequate, the evidence covers the approved scope, the reviewer was independent, and the user actually approved or accepted the displayed result. Keep records for each decision and return to the manual phase when evidence is unavailable.

The generated Makefile uses `.rigel/tools/project.py`. Scan outputs produced by this runner during `rigel verify` live alongside the change's verification log and are fingerprinted in its JSON record. Standalone scans write under `.rigel/reports/`. Run `rigel readiness` after the initial install to execute both scans and write a separate result under `.rigel/reports/readiness/`. Status distinguishes current results from a changed dependency inventory or policy. Reports cover the configured lockfiles, including transitive and optional records where present. An inventory-wide finding can apply only to development tooling or a different platform. Establish that scope before making a policy decision. Each rerun preserves the previous result, logs and available scan reports under `history/` with the policy and lockfiles recorded for that run. Adopted projects with custom Make recipes should document where their evidence is produced and what it covers. Project copies generated before this change may still write scanner outputs to the shared reports directory.

## Extending the catalog

Place each new profile in `stacks/<platform>/<stack>/`. Provide `manifest.json`, `AGENTS.md`, and `guide.md`. Declare command argument arrays, tool prerequisites, and dependency inventory paths in the manifest. Pin the upstream generator and keep adaptation files small. For a replacement, record the expected upstream digest so a source drift stops scaffolding. Describe target-specific setup, architecture boundaries, UI, and what the Make targets can actually verify. Validate manifest changes with `rigel validate-catalog`. Use `scripts/probe-profile.sh <platform/stack> <new-app-directory>` to scaffold, install and check a profile on a supported host. It keeps the generated app and scan evidence for inspection. Run it independently for each profile and repeat native runtime checks on their target platforms.

## Maintainer workflow

1. Start from the latest `main` on a `feature/<short-name>` or `fix/<short-name>` branch.
2. Keep commits and pull request titles and descriptions in English.
3. Run `make verify` and record target-specific coverage. Update user documentation when commands, outputs, or behavior change.
4. Open a pull request into `main`. Review the changes, resolve review conversations, and require **verify** to pass before squash-merging.

Repository administrators manage GitHub enforcement for required reviews and CI checks, direct updates, and force pushes to `main`. The user-facing path for feedback and change requests is GitHub Issues.

## Visual preview contract

Install the optional browser toolkit outside the app. Open a terminal with Node.js and npm available, then run:

```sh
npm install --prefix "$HOME/.local/share/rigel-preview" --no-audit --no-fund playwright@1.58.2
"$HOME/.local/share/rigel-preview/node_modules/.bin/playwright" install chromium
```

Create `ui/preview-plan.json` within the change. It lists an `options` array of three distinct HTML paths for a first design or redesign, or one for scoped work, and the path to their common `stylesheet`. Paths are relative to `ui/`. Each page should load its own local assets and use common controls and stable test attributes. Add three to five distinct HTTPS `references` with `url`, `observed` (which rendered screen, viewport and pattern you inspected), `adopt`, and `avoid` strings.

Give the plan a shared `baseline` array of assertions about initial content, record counts and essential controls, and a shared `journey` array that changes state and ends in an assertion about the outcome. Include the relevant validation or failure state in that sequence. Each step has an `action` and CSS `selector`. Actions are `click`, `fill` (string `value`), `select` (option `value`), `text` (expected substring `value`), `count` (numeric `value`), `visible`, or `hidden`. A successful journey checks actual task state, such as a removed result after marking it read in an unread view.

Run `rigel visual <id> render --playwright "$HOME/.local/share/rigel-preview/node_modules/playwright"`. The runner uses a local static server, blocks external browser requests, checks baseline and journey actions on each viewport, captures initial and outcome states at 1440×1000 and 390×844, and records input and screenshot hashes. Use `rigel visual <id> links` for opening the verified previews. In `ui.md` record independent visual review and portable relative links. A preview change invalidates its render receipt and its spec approval. If opening an HTML file directly would hide features that need HTTP, use an agent-served local HTTP URL alongside the file path.

## Browser storage evidence

For a spec with the line `Persistence: browser-local`, place `storage-evidence.json` in the change's `implemented-ui/`. Use the keys `reopen`, `malformed`, and `overlapping_write`. Each object has a `command` string invoking the actual app test, a relative `artifact` path to its log or trace under `implemented-ui/`, and `passed: true` only if the corresponding test passed. Review checks that the claimed behavior matches the actual test and evidence. See [browser-local persistence](../policies/engineering.md#browser-local-persistence).

To exercise the Chromium regression test when running the repository checks, set `RIGEL_TEST_PLAYWRIGHT` to the installed Playwright module directory:

```sh
RIGEL_TEST_PLAYWRIGHT="$HOME/.local/share/rigel-preview/node_modules/playwright" make verify
```
