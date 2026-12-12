[Rigel](../../README.md) · [Reference](reference.md) · [Česky](../cs/cli.md)

# Rigel command-line reference

For day-to-day work, use the [chat skills](reference.md). The commands here are available to those skills and to advanced terminal users. Run `rigel -h`, `rigel --help`, or `rigel COMMAND --help` for the installed version. Brackets mean an optional argument and commas inside braces or a pipe separate choices. `--root` defaults to the current working directory. Approval and record commands require the workflow evidence they describe.

## Install and inspect

### `rigel setup`

Install the npm CLI and skills. Defaults to both hosts under the home directory. Use `--skills-only` to skip installing the CLI, `--skills-root` to choose another base directory, or `--dry-run` to preview changes.

```text
rigel setup [--agent agents|claude|both] [--skills-only] [--skills-root DIRECTORY] [--dry-run]
```

### `rigel install-skills`

Install skills in the specified directory. `--dry-run` previews changes.

```text
rigel install-skills [--dry-run] destination
```

### `rigel contract`

Print the workflow contract or require the specified version.

```text
rigel contract [required]
```

### `rigel doctor`

Check the local tools and configured project runtime.

```text
rigel doctor [--root ROOT]
```

### `rigel profiles`

List available stack profiles.

```text
rigel profiles
```

### `rigel guide`

Print the guide for the selected profile.

```text
rigel guide profile
```

### `rigel validate-catalog`

Validate the stack manifests.

```text
rigel validate-catalog
```

### `rigel status`

Show the project state and next available step.

```text
rigel status [root]
```

### `rigel preview-guide`

Print the local browser preview contract.

```text
rigel preview-guide
```

### `rigel check-docs`

Check the documentation entry points in the repository.

```text
rigel check-docs [root]
```

### `rigel self-check`

Check the runner's declared dependency scope for the chosen category.

```text
rigel self-check {cve,licenses}
```

## Set up or adopt a project

### `rigel init`

Prepare a workspace. The optional profile or draft arguments support the earlier scaffold workflow.

```text
rigel init [--root ROOT] [--parent PARENT] [--draft DRAFT] [profile] [destination]
```

### `rigel onboard`

Prepare Rigel files in an existing project.

```text
rigel onboard [root]
```

### `rigel baseline`

Inspect or record the reviewed onboarding baseline.

```text
rigel baseline [--root ROOT] [--record REVIEWED_DIGEST | --check]
```

### `rigel product`

Open the inputs for a product phase.

```text
rigel product [--root ROOT] {new,brief,ui,roadmap,handoff}
```

### `rigel profile-preflight`

Resolve and check the starter before roadmap approval. A license exception requires a reason.

```text
rigel profile-preflight [--root ROOT] [--allow-license SPDX_ID] [--reason REASON] profile
```

### `rigel roadmap`

Inspect or record the product roadmap.

```text
rigel roadmap [--root ROOT] [--check | --record REVIEWED_DIGEST]
```

### `rigel scaffold`

Create the application for the approved starting iteration.

```text
rigel scaffold [--root ROOT] [id]
```

### `rigel context`

Show the inputs and gates for a phase. Use `--json` for structured output.

```text
rigel context
  [--root ROOT]
  [--json]
  {spec,ui,plan,implement,verify,review,accept,handoff,init,new,brief,roadmap,regression}
  [id]
```

### `rigel decisions`

Read, validate, or update the decision ledger. Use `--set` with the decision fields and repeat `--applies-to` as needed.

```text
rigel decisions
  [--root ROOT]
  [--scope SCOPE]
  [--check | --set DECISION_ID]
  [--category {access,privacy,product}]
  [--status {open,assumed,confirmed,not-applicable}]
  [--statement STATEMENT]
  [--intent INTENT]
  [--access-mode {local-only,restricted,public}]
  [--applies-to APPLIES_TO]
```

## Plan, implement, and verify a change

### `rigel change`

Open a proposed change.

```text
rigel change [--root ROOT] id
```

### `rigel prepare`

Write missing workflow documents from templates.

```text
rigel prepare
  [--root ROOT]
  {draft,brand,onboarding,spec,ui,plan,implement,verify,review,accept,handoff}
  [id]
```

### `rigel checkpoint`

Check or record the inputs and evidence for a stage.

```text
rigel checkpoint [--root ROOT] (--record | --check) [id] {plan,implement,review,accept,handoff}
```

### `rigel approval`

Inspect, check, or record the approved specification inputs. Use `--links` to list references.

```text
rigel approval [--root ROOT] [--links] [--record REVIEWED_DIGEST | --check] [id]
```

### `rigel progress`

Read or update task state in the progress record. States are `pending`, `complete`, and `blocked`.

```text
rigel progress [--root ROOT] [--set TASK STATE] [id]
```

### `rigel visual`

Inspect, render, or record the visual decision and preview evidence.

```text
rigel visual
  [--root ROOT]
  [--kind {first,scoped}]
  [--playwright PLAYWRIGHT] id
  {pending,none,deferred,selected,render,links,quality,command}
  [value]
```

### `rigel storage-check`

Run the browser-local persistence check with the supplied adapter.

```text
rigel storage-check [--root ROOT] [--playwright PLAYWRIGHT] id url adapter
```

### `rigel source-recovery`

Inspect the recovery context for the supplied source paths.

```text
rigel source-recovery [--root ROOT] paths [paths ...]
```

### `rigel readiness`

Scan configured dependency inventories against project policy. With `--check`, check existing scan results for freshness.

```text
rigel readiness [--root ROOT] [--check]
```

### `rigel verify`

Run verification or check its existing receipt with `--check`.

```text
rigel verify [--root ROOT] [--check] [id]
```

### `rigel scenario-run`

Run a scenario and record it against the current verification receipt. Put the executable and its arguments last after `--command`.

```text
rigel scenario-run [--root ROOT] [--command ...] scope scenario
```

### `rigel present-acceptance`

Show the acceptance package for the reviewed change.

```text
rigel present-acceptance [--root ROOT] [id]
```

### `rigel archive`

Close an accepted iteration and record the specified documentation. Repeat `--doc` for additional files.

```text
rigel archive [--root ROOT] [--doc DOC] [id]
```

### `rigel regression`

Inspect, run, or record regression for the current product revision.

```text
rigel regression [--root ROOT] [--check | --record]
```

### `rigel product-handoff`

Inspect or record final product handoff.

```text
rigel product-handoff [--root ROOT] [--check | --record REVIEWED_DIGEST]
```

## Make targets

In a generated project, run `make help`, `make doctor`, `make install`, `make run` (also `make dev` and `make start`), `make build`, `make lint`, `make test`, `make docs`, `make cve` (also `make check-cve`), `make licenses` (also `make check-licenses`), or `make verify`. Expo adds `make build-android` and `make build-ios`. Next.js adds `make ui-init`. For an adopted project, check its existing Makefile and recorded verification coverage.

In the Rigel source checkout, the same core targets apply to Rigel itself. Use `make run ARGS='profiles'` or `make dev ARGS='profiles'` to call the source CLI, and `npm run test:package` to test npm packaging.
