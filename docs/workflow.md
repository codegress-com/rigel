# Workflow reference

[Home](../README.md) · [First app](user-guide.md#build-your-first-app) · [Troubleshooting](troubleshooting.md)

## 1. Prepare the project

Run `/rgx-init` in the app folder and `/rgx-new` to record the first brief. Use `/rgx-brief` to describe the key journeys, then `/rgx-ui` to choose a shared visual direction when the app has an interface. Use `/rgx-roadmap` to approve the stack, ordered outcomes and dependencies. Before approval, the assistant checks a real starter inventory in a disposable folder. If the proposed starter is blocked, review the affected packages. For a small web app, the dependency-free web profile is an option when it fits the scope. After installation, check the actual application inventory again.

## 2. Deliver each iteration

Run `/rgx-spec` to resume the active iteration or open the first ready item in roadmap order. If several are active, select one by title. Its scope comes from the roadmap item, product brief, shared UI and accepted behavior. Access and privacy choices stay open until the user confirms them. A later change can be added to the roadmap through a new approval.

```mermaid
flowchart TD
  START["/rgx-spec · Select and specify the iteration"] --> VISUAL{"Does the change affect the interface?"}
  VISUAL -->|Yes| UI["/rgx-ui · Review the concrete interaction"]
  UI --> APPROVE["/rgx-spec · Approve the exact scope"]
  VISUAL -->|No| APPROVE
  APPROVE --> PLAN["/rgx-plan"]
  PLAN --> BUILD["/rgx-implement"]
  BUILD --> VERIFY["/rgx-verify"]
  VERIFY --> REVIEW["/rgx-review"]
  VERIFY -->|Fix implementation| BUILD
  REVIEW -->|Fix implementation| BUILD
  REVIEW --> ACCEPT["/rgx-accept"]
  ACCEPT --> ARCHIVE["/rgx-archive · Retain evidence and update docs"]
  ARCHIVE -->|More planned work| START
  ARCHIVE -->|Roadmap complete| FINAL["/rgx-regression → /rgx-handoff"]
```

The first implementation scaffolds the app in place. Each implementation ends with a committed revision. Each approved requirement has an observable scenario, each scenario is assigned to a specific test and planned tasks, and Rigel records the test framework’s passing result for each scenario on the implementation revision. Independent review checks the assertions and the code before you are asked to accept the result. Return to the spec after a material scope change. The runner records which evidence belongs to the accepted revision. Review of a visual change requires evidence of the implemented app on its agreed targets, even when the preview was deferred.

## 3. Verify and hand off the whole application

Run `/rgx-regression` after the agreed iterations are archived. Keep their original reports and review evidence available. A missing or changed artifact stops final handoff. Rigel requires fresh executable results for the archived scenarios that still describe the product. It also checks the key end-to-end paths across the current product. When a later iteration intentionally replaces an archived behavior, agree on the replacement during that iteration’s specification. Failures can become corrective roadmap items. Use `/rgx-handoff` to present the current revision, results and limits for explicit product acceptance. The receiving team gets source and operating instructions.

For adopted projects, confirm the observed baseline during `/rgx-onboard` before opening a change. Existing in-flight iterations can resume with their original evidence format.

## Where Rigel keeps your work

- **Product decisions** — `.rigel/brief.md` and `.rigel/product/` contain the briefs, shared visual direction, roadmap and final handoff.
- **Open work and accepted behavior** — `.rigel/changes/<id>/` contains the specification, plan and review. Published specifications are under `.rigel/specs/`. Closure records are under `.rigel/archive/`.
- **Verification output** — Find the change logs under `.rigel/reports/<id>/` and final regression output under `.rigel/reports/_product/`. Share local reports separately when reviewers use another checkout.
- **Application documentation** — Use the app's `README.md`, `Makefile` and `docs/`. Rigel places app code and user documentation in the ordinary project tree.

[Technical workflow specification](../.rigel/specs/workflow.md) · [Runner and evidence reference](development.md)
