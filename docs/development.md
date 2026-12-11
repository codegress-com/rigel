# Development

[Home](../README.md) · [Workflow reference](workflow.md) · [Troubleshooting](troubleshooting.md)

## Work on the Rigel runner

Run these commands from the Rigel repository root.

```sh
make doctor
make install
make verify
make run ARGS=profiles
```

The runner uses the Python standard library. Pass `PYTHON=/absolute/path/to/python` to Make if needed. To include the Chromium preview regression in local verification, [install the preview toolkit](install.md#set-up-the-preview-toolkit) and run the browser regression with the command below.

```sh
RIGEL_TEST_PLAYWRIGHT="$HOME/.local/share/rigel-preview/node_modules/playwright" make verify
```

Rigel's CI verifies the runner and its workflow contracts, including the Chromium regression. App verification uses the app's own Makefile and configured targets.

## Project Makefile contract

| Target | What it covers in a generated app |
| --- | --- |
| `make doctor`, `make install` | Check required tools and install dependencies. The first install can create lockfiles. Subsequent installs use frozen resolution where the profile supports it. |
| `make run`, `make dev`, `make start` | Start the configured development process. |
| `make build`, `make lint`, `make test`, `make docs` | Run the configured application checks. Add behavior tests as part of the first implementation. |
| `make cve`, `make licenses` | Run the configured dependency checks and write JSON reports. |
| `make verify` | Run the required Make targets together. Inspect the log to see how far a failed run got. |

The default generated Makefile delegates to `.rigel/tools/project.py`. The running commands, dependency inventories, and SPDX allowlist live in `.rigel/project.json`. Inspect the Make recipes and configured commands before running them in an unfamiliar repository. In an adopted project, map the existing commands to the contract and document coverage gaps.

Expo's standard build covers the JavaScript export. Its Android and iOS targets have separate Make targets and prerequisites. Tauri needs a native toolchain and scans the configured JavaScript and Cargo inventories. See the [stack guides](en/reference.md#starting-stacks) when deciding which hosts and tests are needed.

## Verification evidence

Run `rigel verify <id>` at the app's Git root after approval and commit. It executes `make verify` against the current revision and writes `verification.json` and `verify.log` under `.rigel/reports/<id>/`. The record ties the exit code, log, and required scan and test artifacts to the source commit and approved specification, including referenced visual inputs. A rerun archives the previous report and available artifacts under that change's `history/`.

Use `rigel verify <id> --check` to check the stored record against the current inputs. A changed source revision, stale approval, or changed evidence needs a fresh result. Use the independent review and acceptance records for the scenario, device, and target coverage required by the spec.

Standalone Make scans write to `.rigel/reports/` with the generated runner. `rigel readiness` runs both scans after installation and writes a separate result under `.rigel/reports/readiness/`. Use `rigel readiness --check` to confirm that the result still matches package files and the policy. Adopted projects can adapt their proof to the evidence contract below. Findings can include transitive or optional packages for another platform.

### Evidence from a custom Makefile

During verification and readiness, Rigel provides an absolute `RIGEL_SCAN_REPORT_DIR`. Make recipes can use native tools and normalize their evidence into that directory. Each `cve.json` and `licenses.json` must describe every configured lockfile and its packages. Use an OSV-compatible `results` array with each entry containing `source.path` and `packages`. Each package record includes `package.name` and `package.version`. Include vulnerability IDs under `vulnerabilities` and license identifiers and violations under `licenses` and `license_violations`. Keep the tool's failure status. Missing and incomplete evidence keep verification open.

For a project intentionally without third-party dependencies, set `lockfiles` to an empty list and `dependency_free` to a concrete rationale in committed project configuration. A missing expected lockfile or an unsupported dependency setup still needs coverage.

For Node's built-in runner the generated Makefile collects the files that actually ran. For another runner, write `tests.json` with a `files` array of project-relative collected paths. Rigel discovers JavaScript and TypeScript test files and accepts additional `test_patterns` for adopted stacks. Use `test_exclusions` to record a reason for each intentional omission. Projects created with older runners can wire the [Node reporter](../scripts/test-reporter.mjs) into their Make recipe for verification or emit the same evidence from their own test command.

## Deterministic phase operations

The skills use the runner to create and check records. People approve the scope and accepted behavior. Independent reviewers assess the source and evidence.

| Operation | Runner interface |
| --- | --- |
| Prepare a new app workspace | `rigel init --root <folder>`, then `rigel product new` and `rigel product brief`. |
| Check the starter | `rigel profile-preflight <profile>` resolves and checks a disposable starter inventory. Repeat `--allow-license <SPDX-ID>` with `--reason <text>` for an explicitly reviewed project-only proposal. |
| Present and approve the roadmap | `rigel product roadmap`, `rigel roadmap`, then `rigel roadmap --record <digest>`. |
| Select or start an iteration | `rigel context spec [id]`; subsequent context commands resolve the active iteration if the ID is omitted. |
| Scaffold the app in place | `rigel scaffold [id]` in the first approved and planned iteration. |
| Seed a phase document | `rigel prepare <kind> [id]` keeps existing edits. |
| Present and record an adopted baseline | `rigel baseline`, then `rigel baseline --record <digest>` after explicit user approval. |
| Approve the exact scope | `rigel approval <id> --links`, then `rigel approval <id> --record <digest>` after explicit approval. |
| Record or recheck a completed phase | `rigel checkpoint <id> <stage> --record` or `--check`. Roadmap projects use `plan`, `implement`, `review`, and `accept`. Earlier projects also use the change-level `handoff` checkpoint. |
| Track task progress | `rigel progress <id>` or `rigel progress <id> --set T1 complete`. |
| Archive an accepted iteration | `rigel archive [id] --doc docs/<file>`. Supply each affected committed documentation path. |
| Check and hand off the whole app | `rigel regression`, `rigel regression --record` after recording the product scenario results, `rigel product handoff`, `rigel product-handoff`, then `rigel product-handoff --record <digest>` after explicit final acceptance. |

Review depends on current passing verification and completed verification notes. Present the passing review with `rigel present-acceptance <id>`. For visual changes under the design quality contract, the presentation lists implemented evidence by target. Recording acceptance requires the user’s explicit visual decision and a note on the evidence they reviewed. Acceptance binds that decision to the reviewed revision and publishes the change's baseline under `.rigel/specs/changes/`. Archiving keeps that accepted revision visible across later commits. The final regression binds the current application revision to the approved roadmap and all archived iterations.

The starter preflight retains the lockfiles and checks their digests before scaffolding. Roadmap approval binds the starter inventory and proposed policy. The generated Makefile installs from the checked lockfiles and `rigel readiness` checks the resulting project. Keep blocked inventories visible and review any policy exception with the owner.

Use `.rigel/product/decisions.json` for shared choices and `decisions.json` beside a spec for iteration-specific choices. Each entry under `decisions` has an `id`, a `category` of `access`, `privacy` or `product`, a `status` of `open`, `assumed`, `confirmed` or `not-applicable`, and a `statement`. An optional `applies_to` list names the relevant iteration IDs. Approval requires confirmation or a recorded inapplicability for access and privacy choices. Approval fingerprints include the applicable entries.

For visual changes list device or viewport slugs on a `UI targets: desktop, narrow` line in the spec. Record a relative PNG or Playwright trace path per target in `implemented-ui/coverage.json`. Review checks that each target has distinct evidence and binds those files to the revision. Reopen the shared design from an active iteration with `rigel context ui project-direction`.

Archiving records digests of the original review, verification log, scanner reports and recorded tests and UI artifacts. Final regression and handoff check those files even when their commits are historical. Store a copy of local evidence if the project will be handed off from another checkout.

Earlier parent drafts can still be imported with `rigel init <profile> <destination> --draft <slug>`. Use `--parent <parent>` with `--draft` to default the folder to the slug. Existing applications without a roadmap continue to use accepted change-level handoffs.

## Visual preview contract

Run `rigel prepare ui <id>` for the starter manifest, or `rigel preview-guide` for the contract and media-tool setup. Preview alternatives use the same content and controls and include individually captured benchmarks. The browser checks visible fixtures, a change to the primary task record and distinct rendered layouts. The receipt binds sources and captures at 1440×1000 and 390×844.

Run `rigel visual <id> render`, then `rigel visual <id> links`. If Chromium cannot launch in the coding host, `rigel visual <id> command` prints a terminal command using the same evidence contract. A changed preview needs a fresh receipt and approval.

## Browser storage evidence

For specs with `Persistence: browser-local`, build and serve the committed revision locally. Run:

```sh
rigel storage-check initial-scope http://localhost:3000 tests/browser-storage.cjs
```

The committed CommonJS adapter exposes asynchronous `ready(page)`, `seed(page, scenario)`, `submit(page, action)`, `read(page)`, `holdWrites(first, second)`, `settle(first, second)` and `rejectWrites(page)` functions. Its `expected` map defines observable state for `reopen`, `malformed`, `impossible_date` and `overlapping_write`. `seed` supplies clean, malformed JSON and mixed valid and impossible-date data. `read` reads the displayed product state. The `first` and `second` actions update different records through UI controls. The `rejected` action attempts a distinct write that would change the observed state if it succeeded. `holdWrites` returns asynchronous `waitForBoth` and `release` methods so both writes demonstrably compete before proceeding. The adapter also supplies the application's visible `errorSelector`. Review the adapter and explain platform limits, including browsers without the chosen synchronization primitive.

Rigel reopens a real Chromium profile, runs the checks, and records the browser log and its hash with the current source revision and approved spec. Review checks that the adapter and observed outputs cover all scenarios. [Browser-local persistence policy](../policies/engineering.md#browser-local-persistence).

## Extend the catalog

Place `manifest.json`, `AGENTS.md`, and `guide.md` in `stacks/<platform>/<stack>/`. Declare command argument arrays, prerequisites, and dependency inventory paths. List optional `rule_files` under the profile’s `rules/` directory, and link to them from its `AGENTS.md`. Rigel copies the listed files to the app’s `.rigel/stack-rules/` during setup. Pin the upstream generator. Keep adaptations small and record the expected upstream digest when replacing a generated file. Document setup, architecture boundaries, and which targets can be verified.

Validate with `rigel validate-catalog` and run `scripts/probe-profile.sh <platform/stack> <new-app-directory>` on a supported host. The probe preserves the generated app and scan evidence. Exercise native runtime behavior on the intended platforms. The [engineering policy](../policies/engineering.md) is copied to each app's `.rigel/engineering.md` and guides planning, implementation, and review.

## Maintainer workflow

1. Start a topic branch from the latest `main`. Write commits, PRs, and docs in English.
2. Run `make verify`, record target-specific coverage, and update the docs when commands, outputs, or behavior change.
3. Open a pull request into `main`. Resolve review feedback and require the **verify** check to pass before squash-merging.

Repository administrators manage protections for reviews, CI, and direct updates to `main`. Users request changes through [GitHub Issues](../CONTRIBUTING.md).

## Publish to npm

This process publishes `@codegress/rigel` to the public npm registry. The GitHub repository is private. Only files included in the npm archive are distributed.

### First release

1. Sign in with an npm account that can publish under `@codegress` and has two-factor authentication enabled. Run `npm login --registry https://registry.npmjs.org/` from the workstation.
2. Check out the exact version on `main`. Run the repository checks and `npm pack --dry-run --ignore-scripts`. Review the archive contents before the first publication.
3. Publish the initial version with `npm publish --access public --ignore-scripts`. This creates the package settings where you can configure a trusted publisher.
4. In the npm package settings under **Trusted publishing**, add GitHub Actions. Use organization `codegress-com`, repository `rigel`, and workflow filename `publish-npm.yml`. Leave the environment field empty and allow direct publishing with `npm publish`.

### Later releases

Bump the version in the repository through a PR. Merge to `main`, then open **Actions → Publish npm package → Run workflow** and select `main`. With **publish** unchecked the workflow only runs verification and previews the publication. Check **publish** to publish the version after those checks pass. The workflow authenticates with npm through GitHub OIDC. Provenance attestations require a public source repository.

[Trusted publishing on npm](https://docs.npmjs.com/trusted-publishers/)

## Workflow evidence for new changes

`rigel context <phase> [id] --json` returns the resolved ID, phase status, workspace paths, coverage flag and next action when available. A blocked request exits nonzero and includes the reason. The slash commands remain the manual entry points.

Write `- R1 Observable requirement` and `- S1 [R1] Scenario with an observable result` in the specification. Map each scenario to tasks and an exact test in `plan-coverage.json`:

```json
{"S1":{"tasks":["T1"],"test":{"runner":"node","file":"tests/slots.test.mjs","name":"reserves an available slot"}}}
```

The test must be committed with the application source. Use `node` with a top-level test name, `unittest` with `Class.test_method`, or `cargo` with an integration test in `tests/<target>.rs` and the exact Rust test name. Other stacks can use a black-box harness in one of these frameworks. After Make verification, run `rigel scenario-run <id> S1`. Rigel checks the framework result for that specific test and binds it to the verification receipt. Review still checks that the assertion exercises the approved behavior. Older coverage records use task arrays and retain their original `--command` interface.

Final regression identifies cases by change and scenario, for example `rigel scenario-run _product reserve/S1`. If a roadmap iteration intentionally replaces an archived behavior, identify the prior case with `- Supersedes <iteration>/S1` in the presented specification.

The independent reviewer records the session, receipt, scenario digests, observations and findings in `review-result.json`. For visual work specify `UI states: initial, confirmation, error, outcome` with the applicable intermediate states. Capture intermediate states with `{"action":"capture","selector":"dialog","value":"confirmation"}` in the preview journey. A stable record containing an accessible live status can declare its container with `primary.record`. The review's `visual` map records every approved target and state, the selected preview image or explicit deferral, the implemented image or trace, an observation and a match decision. The hashes verify the reviewed artifacts and revision. Approval and reviewer identities come from the participants.

## Discovery decisions and runner compatibility

Run `rigel decisions --check` at the end of each discovery phase. Record the user's original words with `--intent` and the decision or remaining question with `--statement`. For example:

```sh
rigel decisions --set access-audience --category access --status confirmed   --access-mode restricted --statement "Only association members can use the app."   --intent "Jen členové spolku."
```

A restricted audience opens a separate `access-method` decision. Record how access is enforced in that entry when the user confirms it. Use scope only once an iteration exists. `rigel context <phase> --json` returns the workspace files or a blocker with a stable code, a short message and the next manual action. Czech briefs receive Czech blocker messages.

Skills call `rigel contract 2` before their first phase action. Reinstall the runner and skills from the same package or source checkout if the contract check fails. For a small web app, `web/vanilla` is a dependency-free starter with a loopback-only server. Next.js also uses loopback for generated `make run` commands. Give applications a separately verified access configuration before operating them on a network.

## Visual quality gate

Before rendering a new visual scope, write `design-direction.md` with the task and layout, components and states, responsive behavior, and brand and tokens. Use familiar layouts, semantic color, aligned spacing and clear action hierarchy. Review actual screenshots separately from functional checks. Preview fidelity only establishes that construction followed the reference.

In `preview-design-review.json`, record `receipt` (current rendered preview digest), `reviewer` (matching `ui.md`), `session` (independent review reference), and `options` (option filenames mapped to scorecards). Run `rigel visual <id> quality` before presenting options. The selected option is checked again on selection and specification approval. A changed render invalidates the scorecard.

Each scorecard contains `scores` and `findings`. The score keys are `hierarchy`, `layout`, `typography`, `components`, `interaction`, and `responsive`. Each score has a 1–5 `score`, an `observation`, and an `evidence` array of rendered file paths relative to `ui/` for the preview. Include the desktop and narrow evidence across the scorecard. Findings contain `id` (for example `DQ-1`), `priority` (`P0`–`P3`), `evidence`, `summary`, `status` (`open` or `resolved`), and `resolution`. Explain why any remaining P3 is immaterial.

For implementation, put the scorecard in `review-result.json` as `visual_quality` using the captured implementation files from the `visual` comparison, relative to `implemented-ui/`. The runner requires every rating to reach 4.5/5, a mean of at least 4.7/5, and resolution of every P0–P2 finding. Numeric ratings support independent judgment. They do not measure aesthetics or make a failed layout acceptable.

## Verification coverage

See [What Rigel verifies](verification-coverage.md) for target coverage, evidence for data changes, and executable journeys that span iterations.


## Maintain product documentation

Start with the reader's goal. Use the tutorial for a guided first result, how-to guides for tasks, reference for facts people look up, and explanation for concepts and trade-offs. Keep a direct route from the repository README to each language.

Use matching filenames in `docs/en/` and `docs/cs/`, with a direct language link on each page. Update both pages in the same pull request when behavior changes. Verify command examples against the checkout, identify the terminal or assistant where each command runs, and state what the reader should see. Use relative links for repository pages and descriptive alt text for screenshots. Keep transcripts and detailed examples linked from the relevant page.

See [Diátaxis](https://diataxis.fr/), [GitHub Docs writing practices](https://docs.github.com/en/contributing/writing-for-github-docs/best-practices-for-github-docs), and [GitHub Markdown syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax).
