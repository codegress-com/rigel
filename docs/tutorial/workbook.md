[Rigel](../../README.md) · [Česky](workbook-cs.md) · [Quick guide](README.md) · [Original conversation](chat-log.md) · [Terminal evidence](terminal-evidence.md) · [Outputs](live-outputs.md) · [Two-iteration rehearsal room pilot](rehearsal/en.md)

# Rigel in practice – a repair desk from first message to handoff

In this exercise I played a repair workshop volunteer who wanted to replace paper slips. I started with one sentence. I decided what to record and who could see the records only when the assistant asked. Follow one full iteration, **Intake and completion of a repair**, from receiving a coffee machine to recovering from a failed save and handing over the app.

The examples translate the Czech run. The links go to the corresponding turns in the original conversation, including failed attempts. The original build and handoff are for revision `31ec86b`. [The later design rework](visual-rework.md) is a separate revision of the same app with its own evidence.

## Contents

- **Getting started** · [1. Installation](#1-install-and-open-an-empty-folder) · [2. Initial and detailed brief](#2-write-the-initial-and-detailed-brief) · [3. Screen design](#3-try-the-screen-design) · [4. Roadmap](#4-approve-the-order-of-work)
- **One iteration** · [5. Specification](#5-approve-the-specification) · [6. Plan](#6-turn-the-specification-into-a-plan) · [7. Implementation](#7-build-and-open-the-app) · [8. Real tasks and failure states](#8-exercise-real-tasks-and-failure-states) · [9. Verification and review](#9-verify-a-revision-and-review-it) · [10. Accept and archive](#10-accept-and-archive-the-iteration)
- **Handoff** · [11. Regression](#11-repeat-the-checks-at-product-level) · [12. Handoff](#12-hand-over-a-specific-revision) · [Prompts to reuse](#prompts-to-reuse)

## 1. Install and open an empty folder

1. Set up a local terminal using the [installation guide](../install.md). This web walkthrough uses Node.js 22, Python 3.11 or later, Git, and Make. On Windows use the same WSL environment for the assistant and the app. The guide covers installation without npm as well.
2. **In the terminal**, run `npx --yes @codegress/rigel@latest setup` followed by `rigel contract 2`. Look for confirmation that the workflow contract is version 2. The recorded pilot used the current runner from local source, as shown in the first two turns.
3. Create an empty project folder and open a local assistant session in that folder. **In chat**, enter `$rgx-init` in Codex or invoke the equivalent skill in Claude Code. Commands starting with `$rgx-` are chat messages in this book. Shell commands in code blocks go in Terminal.

The very first attempt failed. The assistant found an older Rigel without the `contract` command. I put the current runner on the path visible to the assistant and retried in the same folder. It initialized the workspace and suggested `$rgx-new`. If you see the same error after a successful install, ask which executable the assistant found and show the actual error from its terminal. [Actual initialization and recovery](chat-log.md#1)

## 2. Write the initial and detailed brief

I sent `$rgx-new` with “We record incoming items on paper at our repair workshop. I need to see what people brought in and whether it is ready for collection.” The assistant asked which details to record and offered examples. I chose a name or nickname, item description, and status. Contact details could be left empty. Price and deadline could wait. That became the initial `.rigel/brief.md`. [First question and answer](chat-log.md#3)

With `$rgx-brief`, the assistant asked who could see customer information. I said the workshop would use one computer, with no accounts or outside access. `.rigel/product/detail.md` captured the users, their tasks, product boundaries, and expected outcome. A separate decision record captured local access. An answer like “staff need to see it from home” would have opened design questions about accounts, permissions, and shared storage. [Access decision](chat-log.md#5) · [Saved brief](live-outputs.md)

![The first question about what the workshop records](images/live-chat.webp)

**Your check.** Read the summary, including things you put off. Ask the assistant to describe a task that someone can do from beginning to end in the first version. Use invented details in screenshots and tests.

## 3. Try the screen design

In `$rgx-ui` I said the workshop needs to scan the list and each item's status at a glance and has no brand of its own. Rigel prepared a direction, three layouts, and a verification plan. The first render stopped because the reference PNGs were missing. I supplied four captures of existing interfaces and ran the printed preview command in the normal terminal. The assistant's environment could not open a local web port. [Design request](chat-log.md#7) · [Reference captures](chat-log.md#8)

| What the assistant produced | What I observed | What I did next |
| --- | --- | --- |
| First rendering plan | It returned `Unexpected text: [data-item=first]`. | I pasted the command error. |
| Revised selector | It matched three rows and needed one stable record. | I explained that only the first item should change. |
| Click in the preview | **Done** changed nothing and no confirmation appeared. | I tried the same action directly in the preview. |
| Three captured variants | The runner printed `Verified captures` and `Visual receipt`. The third layout was easier to scan. | I kept selection open and had the task checked independently. |
| Fixes after that check | Search still did not filter the collection, the emulated phone used a 980 px viewport, and later the test again matched three rows. | I explicitly deferred the concept. I did not approve any variant. |

The preview receipt supports the assertions the render actually tested. An independent pass through the task still found repeated completion, unresponsive searches and missing contact information. Before choosing a layout, put the same task through each alternative. For the repair desk, change one status, try a search with no match, and open the result at real phone dimensions. [Preview corrections](chat-log.md#9) · [Explicit deferral](chat-log.md#16)

![Third working concept from the pilot, left unapproved](images/live-concept.webp)

## 4. Approve the order of work

With `$rgx-roadmap` I asked for one coherent task: take in an item, find it, and mark it complete. The assistant suggested one iteration, `core-repair-flow`, using the `web/vanilla` profile. The profile uses HTML, CSS and JavaScript for the interface and Node.js for the local server. Rigel checked the profile before asking me to agree. `.rigel/product/roadmap.json` recorded the ID, title, outcome, and lack of an earlier dependency. [Proposed roadmap](chat-log.md#17) · [Approval](chat-log.md#18) · [Saved roadmap](live-outputs.md)

When you have several iterations, ask what someone will be able to try after each. Accounts, multi-device collaboration and exports would each change the scope here. A later iteration should give a person a usable result they can demonstrate. If you lose track of the next action, use `$rgx-status`. Use the returned iteration ID when working across several open changes.

## 5. Approve the specification

In `$rgx-spec`, the assistant asked if the list should still be there after closing and reopening the app. I said it should. I also said an empty form should fail clearly and one search result should leave other repairs untouched. The assistant added failed writes and overlapping tabs to the scenarios. I then had to make a visual decision for this specific iteration. In `$rgx-ui core-repair-flow` I deferred the concept again and listed the states I wanted to see in the actual app. [Storage question](chat-log.md#19) · [Iteration preview decision](chat-log.md#21)

When I returned to `$rgx-spec`, Rigel presented the revised scope and its fingerprint. I approved the version beginning `cfee518`. If the content changes, ask the assistant to show the revised text and its new fingerprint. This spec ended with six requirements, R1–R6, and eight scenarios, S1–S8. [Presentation and approval](chat-log.md#22) · [Actual specification](live-outputs.md)

| Scenario | What I do | What I expect |
| --- | --- | --- |
| S1 Intake | Enter Petr Malý and a coffee machine, then close and reopen. | One record with the status **Received**. |
| S2 Empty form | Select **Save item** with both required fields blank. | No new record, a message at each missing field, and focus on the first. |
| S3 Search | Type “kávovar”, then an unmatched value. | One matching record, then zero records with an explanation. |
| S4 Complete an item | Complete a coffee machine while a sewing machine is in the list. | Only the coffee machine changes to **Done** and the app announces the status. |
| S5 Local persistence | Close and reopen the same browser profile. | The items and statuses remain visible in that profile. |
| S6 Corrupt data | Ask the assistant to create an invalid test record. | The app refuses it and preserves the existing bytes. |
| S7 Failed write | Ask the assistant to force a write error in the browser. | The draft remains and there is no half-written record. |
| S8 Overlapping tabs | Change a status in one of two open tabs. | An older view cannot overwrite the newer status. |

## 6. Turn the specification into a plan

I invoked `$rgx-plan core-repair-flow` and asked how we would know the app did what we had agreed. The assistant wrote the design plan and tasks T1–T6. The tasks covered scaffolding, storage, the form and collection, narrow layout and accessibility, tests, and preparation for independent review. Each task had a proposed check. For example, T3 pointed at rejecting a blank form, filtering to one repair, and updating only the selected entry. [Plan in chat](chat-log.md#24) · [Recorded tasks](live-outputs.md)

If your plan says only “add a form” and “add tests”, ask what the person should see, what data to start with, and what must remain unchanged. After a scope change, ask the assistant to reconcile the plan with the newly approved specification. [Workflow gates](../workflow.md)

## 7. Build and open the app

The first `$rgx-implement core-repair-flow` stopped when the assistant's environment blocked Git and several file writes. In the regular terminal I ran these commands from the app folder, then reopened the assistant there with the approved plan still on disk.

```sh
rigel scaffold core-repair-flow
make doctor
make install
rigel readiness
```

The second attempt reported seven passing tests. When I used `make run`, the page loaded without styling and **Add item** did nothing. The browser reported HTTP 404 for `storage.js` and `styles.css`. The assistant registered both files with the local server and added checks for those routes. The app worked after a restart. [Interrupted attempt](chat-log.md#25) · [Resuming work](chat-log.md#27) · [Normal startup failure](chat-log.md#28)

![First running version with missing styles and a non-working add action](images/live-broken-start.webp)

**How to report a failure.** Include the command, URL, exact click or input, observed result and any console message. When a low-level test passes, also run the app from its normal entry point. After a fix, repeat the same steps in the same order.

## 8. Exercise real tasks and failure states

After fixing startup, I tried normal intake and completion first, then individual failures. Ask the assistant to run destructive fixtures such as corrupted storage against a separate test profile using invented records. Look for an explanation on screen and check what was preserved.

| What happened in the pilot | Requested fix or test | Turn |
| --- | --- | --- |
| Completing with Enter dropped focus, the document claimed to be in English, and an impossible date was accepted. | Verify language, move focus to the completed record, and reject the invalid date without overwriting storage. | [29](chat-log.md#29) |
| The storage command received `browser-local` where it needed a test adapter path. | Build `tests/browser-storage.cjs` and use the app's real state in the expectations. | [30–31](chat-log.md#30) |
| A prior search hid the record just created. Error selectors found several alerts instead of the form message. | Show the new record after saving, and assert the correct message and retained values after failure. | [32–34](chat-log.md#32) |
| An outdated tab could remain out of sync. A pending write picked up input typed after clicking save. | Refresh other tabs without clobbering drafts and capture the submitted values at click time. | [35–36](chat-log.md#35) |
| A second form stayed disabled. A failed completion hid the whole collection, even after retry. | Restore controls after success or failure, separate temporary errors from malformed storage, and test successful retry. | [37–38](chat-log.md#37) |
| The concurrency adapter waited for the form to close while the test held the lock. | Release the lock after clicking, then wait for the outcome. | [39](chat-log.md#39) |

`rigel storage-check core-repair-flow http://127.0.0.1:4197 tests/browser-storage.cjs` exercised five browser cases. Use the actual address of your app. The pilot covered reopening, malformed JSON, an impossible date, concurrent writes, and rejected writes. Consecutive saves and recovery from a failed completion also ran separately in the normal browser. [Verification records and limits](live-outputs.md)

## 9. Verify a revision and review it

I saved one local source revision, `31ec86b`, ran the checks and invoked `$rgx-verify core-repair-flow`. `make verify` ran 12 tests. All five storage cases and eight named scenarios passed. `verification.md` states the actual coverage. Build and lint checked syntax and the docs target checked that required entry files were populated. We exercised Chromium at desktop and phone widths and inspected the accessibility tree for the status announcement. [Verification in chat](chat-log.md#40) · [Saved results](live-outputs.md)

![Completed record and its real status confirmation in the original trial](images/live-confirmation.webp)

In `$rgx-review core-repair-flow` I supplied two independent reviews. The code review repeated the two-tab workflow, consecutive writes and recovery after a failed write. The initial reviewer rated the interface as passing. The project owner later rejected the appearance. Reviewer judgment and the owner's explicit visual decision need separate records. [Visual follow-up](visual-rework.md)

The chat initially also said the review checkpoint had been recorded. The actual command exited with code 2 because it could not read the `Revision` field. I asked the assistant to keep the review findings, fix the record, and verify both `--record` and `--check`. The two commands then returned code 0. [Initial claim](chat-log.md#41) · [Corrected review](chat-log.md#43)

## 10. Accept and archive the iteration

With `$rgx-accept core-repair-flow` I first asked to see the revision and the cases to try. In a separate message I confirmed I had added two records, found and completed Petr's repair, recovered it after reopening, and saved my preserved draft after a write error. I accepted the specific source revision and specification. Rigel recorded `acceptance.md` and `baseline.md` and checked the result. In this original run I did not record a standalone visual decision. [Presentation](chat-log.md#44) · [Acceptance](chat-log.md#45)

I ran `$rgx-archive core-repair-flow` next. The iteration was marked **archived** at `31ec86b`, with `docs/operations.md` attached to the archive. The top-level `README.md` was part of the accepted source. The tool accepted attachments under `docs/`. Put instructions you want archived in that folder. [Archive step](chat-log.md#46) · [Archive output](live-outputs.md)

## 11. Repeat the checks at product level

I used `$rgx-regression` after archiving. The tool reran the project checks and S1–S8 at product level. This time the scenario outputs were under `.rigel/product/scenario-results/` and the notes in `.rigel/product/regression.md`. `rigel regression --record` and `rigel regression --check` confirmed the current result. For several iterations, also exercise a task that crosses a boundary. If you add an export later, try exporting an item created before that feature was added. [Actual regression](chat-log.md#47) · [Results](live-outputs.md)

## 12. Hand over a specific revision

1. Invoke `$rgx-handoff` and ask for the version, how to start it, and the known limits. The assistant presented `31ec86b`, the default local address `http://127.0.0.1:3000`, and the handoff fingerprint. [Handoff presentation](chat-log.md#48)
2. Locate the startup instructions and `docs/operations.md`. The guide uses `make doctor`, `make install`, and `make run`. The repair data belongs to one browser profile. Clearing site data removes those records. This version has no app backup, accounts, sync or remote access.
3. Confirm the displayed fingerprint and source revision when you know what you are receiving. In the trial, `rigel product-handoff --check` and `rigel status` confirmed **Product accepted and handed off**. The preserved handoff is in `.rigel/product/handoff.md`. [Explicit confirmation](chat-log.md#49) · [Final output](live-outputs.md#final-status--konečný-stav)

![The handoff confirmation and actual assistant reply captured from the conversation](images/live-handoff.webp)

## Prompts to reuse

- “I'm in the same project folder. Use `$rgx-status` to check the next step. This is the exact error I received.”
- “For each important requirement, tell me where to click and what should change. Include the most likely error and what should stay unchanged.”
- “After adding an item I can't see it because the previous search is still active. Reproduce the sequence before changing the implementation.”
- “On a phone I can't connect the status to its item at a glance. Show me the corrected list on a narrow screen, with a pending repair and a completed one.”
- “Which exact revision am I accepting? I tried these actions and saw these results. Show me the startup guide and the limits that the next person needs to know.”
