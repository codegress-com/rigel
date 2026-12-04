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

Expo's standard build covers the JavaScript export. Its Android and iOS targets have separate Make targets and prerequisites. Tauri needs a native toolchain and scans the configured JavaScript and Cargo inventories. See the [stack guides](../README.md#pick-a-starting-stack) when deciding which hosts and tests are needed.

## Verification evidence

Run `rigel verify <id>` at the app's Git root after approval and commit. It executes `make verify` against the current revision and writes `verification.json` and `verify.log` under `.rigel/reports/<id>/`. The record ties the exit code, log, and available scan artifacts to the source commit and approved specification, including referenced visual inputs. A rerun archives the previous report and available artifacts under that change's `history/`.

Use `rigel verify <id> --check` to check the stored record against the current inputs. A changed source revision, stale approval, or changed evidence needs a fresh result. Use the independent review and acceptance records for the scenario, device, and target coverage required by the spec.

Standalone Make scans write to `.rigel/reports/` with the generated runner. `rigel readiness` runs both scans after installation and writes a separate result under `.rigel/reports/readiness/`. Older project runners and adopted Make recipes can write to a different location. Record the actual inventory and report paths. Findings can include transitive or optional packages for another platform.

## Deterministic phase operations

The skills use the runner to create and check records. People approve the scope and accepted behavior. Independent reviewers assess the source and evidence.

| Operation | Runner interface |
| --- | --- |
| Seed a draft or phase document | `rigel prepare <kind> [id]` keeps existing edits. For new apps use `rigel prepare draft <slug> --root <parent>`. |
| Scaffold or import a draft | `rigel init <profile> <destination> --draft <slug>` imports from the destination parent. Use `--parent <parent>` with `--draft` to default the folder to the slug. Omit `--draft` to scaffold directly. |
| Present and record an adopted baseline | `rigel baseline`, then `rigel baseline --record <digest>` after explicit user approval of that version. |
| Present and record a change specification | `rigel approval <id>`, then `rigel approval <id> --record <digest>` after explicit approval. The recorded digest must match the presented and current inputs. |
| Record or recheck a completed phase | `rigel checkpoint <id> <stage> --record` or `--check`. Stages are `plan`, `review`, `accept`, and `handoff`. |
| Track task progress | `rigel progress <id>` or `rigel progress <id> --set T1 complete`. Supported states are `pending`, `blocked`, and `complete`. |

A plan checkpoint ties the design and stable task IDs to the approved scope. Review depends on current passing verification and completed verification notes. Acceptance depends on a passing review and publishes the change's baseline under `.rigel/specs/changes/`. Handoff depends on acceptance. Use `rigel status` for the next applicable step after an input changes.

## Visual preview contract

[Install Playwright and Chromium](install.md#set-up-the-preview-toolkit) before rendering. Add `ui/preview-plan.json` under the change directory.

- **`options` and `stylesheet`** hold paths relative to `ui/`. Use three distinct HTML pages for a first design or redesign and one for scoped work. Share tokens, controls, sample data, and stable test attributes.
- **`references`** contains three to five distinct HTTPS references. Each records `url`, `observed` (screen, viewport, and pattern), `adopt`, and `avoid`.
- **`baseline` and `journey`** use a common set of assertions and actions across every option. Each step has `action` and a CSS `selector`. Supported actions are `click`, `fill` (string `value`), `select` (option `value`), `text` (expected substring `value`), `count` (numeric `value`), `visible`, and `hidden`. End the journey by asserting the task outcome. Include the relevant validation or failure state.

```sh
change_id=initial-scope
preview_kit="$HOME/.local/share/rigel-preview"
rigel visual "$change_id" render \
  --playwright "$preview_kit/node_modules/playwright"
rigel visual "$change_id" links
```

Set `change_id` to the change you want to render. The runner serves files locally, blocks external browser requests, and captures initial and outcome states at 1440×1000 and 390×844. It records input and screenshot hashes. Record independent visual review and relative preview links in `ui.md`. A changed preview needs a fresh receipt and a new approval. For interactions that need HTTP, use an agent-served local URL to open the preview.

## Browser storage evidence

For specs with `Persistence: browser-local`, place `storage-evidence.json` under the change's `implemented-ui/`. Use the keys `reopen`, `malformed`, and `overlapping_write`. Each object has the executed test `command`, the relative `artifact` path to the log or trace under `implemented-ui/`, and `passed` set to the observed result. The reviewer checks that those artifacts support the claims. [Browser-local persistence policy](../policies/engineering.md#browser-local-persistence).

## Extend the catalog

Place `manifest.json`, `AGENTS.md`, and `guide.md` in `stacks/<platform>/<stack>/`. Declare command argument arrays, prerequisites, and dependency inventory paths. Pin the upstream generator. Keep adaptations small and record the expected upstream digest when replacing a generated file. Document setup, architecture boundaries, and which targets can be verified.

Validate with `rigel validate-catalog` and run `scripts/probe-profile.sh <platform/stack> <new-app-directory>` on a supported host. The probe preserves the generated app and scan evidence. Exercise native runtime behavior on the intended platforms. The [engineering policy](../policies/engineering.md) is copied to each app's `.rigel/engineering.md` and guides planning, implementation, and review.

## Maintainer workflow

1. Start a topic branch from the latest `main`. Write commits, PRs, and docs in English.
2. Run `make verify`, record target-specific coverage, and update the docs when commands, outputs, or behavior change.
3. Open a pull request into `main`. Resolve review feedback and require the **verify** check to pass before squash-merging.

Repository administrators manage protections for reviews, CI, and direct updates to `main`. Users request changes through [GitHub Issues](../CONTRIBUTING.md).
