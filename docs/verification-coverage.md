# What Rigel verifies

Run `make verify` for direct diagnostics. Use `/rgx-verify` to capture a revision-bound result and run the named scenarios from the plan.

## Read the result

- **Build and lint.** `syntax-only` means the listed file was parsed by Node. `command` means the configured command ran and returned its recorded exit code. Check that command's output before drawing conclusions about which analyses or files it covered.
- **Documentation.** `entry-points-only` checks that the README, development guide and operations guide exist and contain text. Review their setup steps and accuracy separately.
- **Unreported.** Projects with older launchers or custom Makefiles may lack a target receipt. Keep that limitation visible at review and handoff. New generated Makefiles require receipts for build, lint and docs. To use a custom Makefile with an existing project's declared target evidence, call the corresponding `.rigel/tools/project.py` targets or explicitly document the reduced coverage in project configuration.
- **Tests and dependencies.** Executable scenario results, framework test collection, CVE inventories and license inventories have separate evidence.

## Protect data changes

New scopes record `Data impact: none`, `Data impact: write` or `Data impact: update`. An update changes an existing record. For writes, include separate scenarios for invalid input and a failing write. For updates, also include a stale edit. In each scenario describe what should happen to the stored record and what the user sees.

Map each applicable risk to an approved scenario and each risk scenario to a distinct named test:

```text
- R1 Update a task without losing saved changes.
- S1 [R1] Invalid input leaves the original record unchanged.
- S2 [R1] A rejected persistence operation leaves the original record unchanged.
- S3 [R1] A stale edit receives an explicit conflict and preserves the latest record.
- Risk invalid-input S1
- Risk failed-write S2
- Risk stale-update S3
```

At review, trace each requirement to committed entry and rule files, the write boundary when applicable, and its named test results. Explain what passed and what remains limited. The structured trace checks completeness and file references. The independent reviewer still evaluates the behavior and test assertions.

## Test a journey that crosses iterations

In the detailed brief, set `Cross-iteration regression: required` when a core user journey joins several iterations. Before regression, commit the named test and create `.rigel/product/regression-plan.json`:

```json
{
  "create-and-find-task": {
    "outcome": "A task in a new project can be found after reopening the application.",
    "test": {
      "runner": "node",
      "file": "tests/journeys.mjs",
      "name": "a new project task can be reopened"
    }
  }
}
```

Run `rigel regression`, then run each printed scenario. For this journey, use `rigel scenario-run _product journey/create-and-find-task`. Record the result with `rigel regression --record` before handoff. A change to the plan or the revision requires fresh regression evidence.

## Verify the runtime before setup

A stack manifest can declare a Node.js requirement. Rigel checks it before running the generator, including in `rigel profile-preflight`, and copies it into the generated `.rigel/project.json`. An existing project can declare a stricter requirement when a feature introduces a new built-in dependency.

For example, an application that uses SQLite through the Node.js standard library can use this configuration:

```json
{
  "requirements": ["node"],
  "node_runtime": {
    "minimum_version": "22.13.0",
    "builtins": ["node:sqlite"]
  }
}
```

Inside a configured project, `rigel doctor` verifies the version and attempts to load each declared built-in. Projects with the current generated task runner get the same check in `make doctor`. If it fails, activate a compatible Node.js on PATH and check again. Run `rigel doctor` from the project directory if its generated Make runner predates runtime probes.
