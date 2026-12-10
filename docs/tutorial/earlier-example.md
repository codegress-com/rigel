[Rigel](../../README.md) · [Česky](earlier-example-cs.md)

# Build an equipment lending desk

Follow one app from the first conversation to handoff. In the example, volunteers request equipment, the coordinator corrects bookings, and the lending desk issues stock and records partial returns. You'll build it in three rounds. Each round gives you something you can try before the next one starts.

**Where to start:** [Install and open the project](#1-install-and-open-the-project) · [Describe the work](#2-describe-the-work) · [Choose design and scope](#3-choose-design-and-scope) · [Build and accept](#4-build-and-accept) · [Test and hand off](#5-test-and-hand-off) · [Recover and improve](#6-recover-and-improve)

The opening quote and results come from the Výdejna pilot. Later chat messages are prompts you can reuse. The pilot used synthetic data on one computer and simulated the approvals of the project owner. The screenshots show the running app with Czech labels.

## 1. Install and open the project

Open Terminal on macOS or Linux. On Windows, use an Ubuntu terminal in [WSL](https://learn.microsoft.com/en-us/windows/wsl/install) for this walkthrough. Install [Node.js 22](https://nodejs.org/en/download), [Python 3.11 or newer](https://www.python.org/downloads/), Git and Make in that environment. If you already have Node.js 22, check that it is at least 22.13 for the pilot's built-in SQLite support. Start a local session in Codex or Claude Code.

**In the terminal**, run the installer and check that it matches these instructions.

```sh
npx --yes @codegress/rigel@latest setup
rigel contract 2
```

Expect `Rigel workflow contract: 2`. If the installer works but the next line says the command is missing, open a fresh terminal. [Install without npm or set up the browser preview toolkit](../install.md#install-without-npm). Use the [preview toolkit steps](../install.md#set-up-the-preview-toolkit) before working on the browser interface.

Create an empty folder called `equipment-desk` and open **that folder** in the assistant. Reopen the assistant after installing the skills. In this book, names such as `rgx-init` refer to skills you start in the chat. Pick `rgx-init` from the menu, type `$rgx-init` in Codex, or `/rgx-init` in Claude Code. Repeat that convention for the other skills.

Start `rgx-init`. The terminal command `rigel status` in the folder should now print `Next: /rgx-new`. The status skill is the chat equivalent.

## 2. Describe the work

Start `rgx-new` and give the idea one sentence. In the pilot the opening request was, in translation:

> At our community lending desk I want to quickly see what's available for the next event, what's already promised and what hasn't been returned.

Wait for the assistant to ask about the operator and the work. Then start `rgx-brief`. Use examples and decide the parts someone could otherwise interpret in two ways:

> On Monday I reserve two of our three folding tables. Another event overlaps and asks for two more. Show how the desk warns me and lets me reduce the quantity without losing the dates I already entered.

> The return day itself is outside the reservation window. But a unit already issued and overdue still takes up stock until it's returned. We need to record partial returns. Start with one local coordinator and fictional records.

Check `.rigel/brief.md` for the problem and `.rigel/product/detail.md` for the concrete rules. If the assistant proposes accounts, emails or a public service, ask which agreed journey needs them. Keep decisions about who can see data and where it lives explicit.

## 3. Choose design and scope

Start `rgx-ui` for the overall direction. Show the assistant what the coordinator is trying to do, including on a phone.

> I want availability and dates next to the stock item. On a narrow screen, show the next action without making me scroll sideways. Show the same booking and the same shortage in any options you compare.

Ask what each design makes easier. Choose based on whether you can find the shortage and recover from it. Start `rgx-roadmap` and confirm these outcomes, in order:

1. **Reserve.** Check stock and save a booking without overbooking.
2. **Amend.** Change or cancel the booking and make its stock available again.
3. **Dispatch.** Issue equipment, return it in parts and see what is still overdue.

The pilot used the simple web profile `web/vanilla`. Review the assistant's proposed stack and prerequisites during the roadmap. Compare the three outcomes to `.rigel/product/roadmap.json`. Approve when the order and dependencies match how you want to test the app.

## 4. Build and accept

### Reserve stock

1. **`rgx-spec`.** Start without an ID to pick the first ready item. Ask for examples of a valid request, an invalid date, and an overlapping request beyond stock. Agree on what an attempted save may change.
2. **`rgx-ui`, then `rgx-spec`.** Review the actual form and shortage state for this iteration. Approve the specification again once the design and behavior agree.
3. **`rgx-plan`, then `rgx-implement`.** Check that the plan links each agreed example to a test. Start implementation when the plan covers the scope. It creates the initial app.
4. **`rgx-verify`, then `rgx-review`.** Ask which checks ran on which source revision. An independent reviewer should examine the requirements, tests, code, and visual evidence. Ask the assistant to name any skipped or missing check. After a fix, go back through verification and review.
5. **`rgx-accept`, then `rgx-archive`.** Run `make run` in the project folder and open the address printed in the terminal. Try the steps below. Accept the result when they work and archive this round to keep the decisions and evidence together. Stop the app with **Ctrl+C** when you finish.

**Try it yourself.** Reserve two of three tables, ask for two more over the same dates, then lower the second request to one and save. Reload. The rejected attempt should leave no booking behind, and the corrected booking should persist.

![The live reservation form explains that the request exceeds available stock](images/depot-capacity.webp)

The pilot's reservation spec recorded `S2` for invalid dates and excessive overlapping demand. `S3` covered a failed audit write: the failed operation must leave stock untouched. The first is a case you can try in the app; the second needs a test. Ask the assistant to show the passing test and explain its assertion.

### Amend, then issue and return

Run `rgx-spec` after each archive. If more than one change is active, give the desired title or ID. Repeat the same cycle from specification to archive.

- **Amend.** Open one booking in two tabs. Save a change in the first tab. In the second, try to save a different change. Expect to see that the older copy conflicts, with the text you typed still available. Cancel an open booking and check that its capacity returns.
- **Dispatch.** Issue two reserved tables. Return one, reopen the booking, then return the other. Check the outstanding quantity at each step. Try returning more than was issued. The app should explain the problem and leave the count as it was.

![The live mobile view shows the result after returning equipment](images/depot-return.webp)

## 5. Test and hand off

Run `rgx-regression` once the three rounds are archived. Ask it to follow one booking from reservation through amendment, issue, partial return and closure. Compare the final results with the earlier acceptance cases. The pilot reran 13 archived scenarios and exercised that full journey in desktop and narrow Chromium. This is the coverage of the example, so ask your assistant to show the actual record for your own app.

Run `rgx-handoff`, open the running app, and review the exact version, commands, test coverage and limits before confirming. Share the source revision, app `README.md` and operating instructions, plus the handoff recorded in `.rigel/product/handoff.md`. The example finished as a local, single-operator app with synthetic records. Someone taking it into real use still needs to address the environment, data, and access decisions.

## 6. Recover and improve

- **Unsure where you left off?** Open the same project folder and run `rgx-status`. Ask for the next command and the file or decision blocking it.
- **Changing an approved behavior?** Tell the assistant what changed and return to `rgx-spec`. For example, “Make the checkout day count against stock. Show which earlier dates, tests and screens change.”
- **Want better interface feedback?** Explain the task and the obstacle. “When I correct the quantity, the old error remains and I cannot tell whether the new value is valid” gives the assistant a state to reproduce.
- **The agent says everything passed?** Ask for the exact revision and coverage of tests, dependency vulnerabilities and licenses. Check whether a tool was unavailable or a check only validated syntax. Keep those gaps visible in acceptance and handoff.
- **Need to find an output?** Open `.rigel/changes/<id>/` for the active specification, plan and review, `.rigel/reports/` for evidence, and `.rigel/specs/` for accepted behavior. Open the app's own `docs/` for instructions on using or operating it.

[See excerpts from the actual pilot outputs](pilot-outputs.md)

[Installation reference](../install.md) · [Troubleshooting](../troubleshooting.md) · [Workflow reference](../workflow.md)
