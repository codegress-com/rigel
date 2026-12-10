[Rigel](../../README.md) · [Česky](cs.md) · [English conversation](chat-log-en.md) · [Original Czech exchange](chat-log.md)

# From paper slips to a repair desk

[Read the detailed walkthrough with the actual decisions, failures, and output for every phase](workbook.md)

Follow a live Rigel session in a new project folder. I played the person who runs the repair desk. I started with one sentence and answered the assistant's questions as they came up. The dialogue below translates the Czech session. You can compare it with the original transcript and use either language for your own project.

**In this tutorial**

[1. Install and start the assistant](#1-install-and-start-the-assistant) · [2. Tell Rigel about the work](#2-tell-rigel-about-the-work) · [3. Test the design before approving it](#3-test-the-design-before-approving-it) · [4. Set one useful outcome and its exceptions](#4-set-one-useful-outcome-and-its-exceptions) · [5. Turn the approved specification into work](#5-turn-the-approved-specification-into-work) · [6. Open the running app and test the normal entry point](#6-open-the-running-app-and-test-the-normal-entry-point) · [7. Check what each passing result means](#7-check-what-each-passing-result-means) · [8. Verify one exact version](#8-verify-one-exact-version) · [9. Ask for an independent review](#9-ask-for-an-independent-review) · [10. Accept the iteration and archive it](#10-accept-the-iteration-and-archive-it) · [11. Repeat the checks on the whole application](#11-repeat-the-checks-on-the-whole-application) · [12. Accept a specific revision and its instructions](#12-accept-a-specific-revision-and-its-instructions)

## 1. Install and start the assistant

Use a local session in Codex or Claude Code. Open Terminal on macOS or Linux. On Windows, run the full workflow inside WSL. For the browser app, install Node.js 22, Python 3.11 or newer, Git, and Make in the same environment as the assistant. The [installation reference](../install.md) gives the steps for npm, installation without npm, and the browser preview toolkit.

In the terminal, the typical setup and check are:

```sh
npx --yes @codegress/rigel@latest setup
rigel contract 2
```

Expect `Rigel workflow contract: 2`. Open a new local session in an empty app folder. Invoke skills in the chat using the picker, `$rgx-init` in Codex, or `/rgx-init` in Claude Code.

**What happened in the run:** I started with `$rgx-init`. The assistant reported that the installed command didn't know `contract` and stopped. The local shell was finding an older runner. Once I made the current runner available to the assistant and asked it to retry, it initialized the folder and suggested `$rgx-new`. Check the command in the assistant's own terminal if it succeeds in your terminal but fails in chat.

## 2. Tell Rigel about the work

> **Me:** We record incoming items on paper at our repair workshop. I need to see what people brought in and whether it is ready for collection.
>
> **Assistant:** What details do you want to record when you take in an item?
>
> **Me:** A name or nickname, a description of the item, and its status are enough. Contact details are optional. I don't need a price or deadline yet.

I started `$rgx-brief` when Rigel suggested it. The next question was who would be allowed to use the app and see customer details. I said it was for workshop staff on one computer, with no outside access and no accounts in the first version.

![Screenshot reproduced from the original exchange about intake fields](images/live-chat.webp)

Rigel saved the initial brief, wrote the detailed product brief and recorded the local-only access decision. Check that the summary reflects your answers, especially details you explicitly excluded. A real name or phone number can be sensitive. Use invented values while developing and testing.

[See the actual brief and decision excerpts](live-outputs.md)

## 3. Test the design before approving it

I asked Rigel for a design without supplying a brand and said the workshop should see each item's status at a glance. The initial render stopped because it needed real screenshots of comparison interfaces. I supplied four genuine benchmarks and ran the command the assistant printed in my own terminal when its environment could not open a local port.

My first retry exposed a broken browser assertion. The second showed a selector that matched all three sample items. The third showed that selecting **Hotovo** (Done) did nothing. I sent the actual terminal output back and explained the action I wanted to test. After the fixes the renderer produced `Verified captures` and a visual receipt.

The independent reviewer found other gaps: the completion action was still visible after use, search and filtering were inactive, one option hid contact fields and a real mobile browser treated the layout as 980px wide. I asked for fixes and kept the proposed option open. A passing render shows that the renderer could execute its recorded checks. A person still needs to try the workflow and compare it with the agreed brief.

The last attempt to render the revised concept still failed. I explicitly deferred selection and asked Rigel to evaluate the actual application independently before acceptance.

![Working screenshot from an unapproved comparison draft for the repair desk](images/live-concept.webp)


## 4. Set one useful outcome and its exceptions

I used `$rgx-roadmap` to ask for a single complete task: take an item in, find it and mark it done. Rigel suggested the simple web profile (`web/vanilla`) and one round, **Přijetí a dokončení opravy**. It checked the starter before asking for approval. I accepted the roadmap and started `$rgx-spec`.

> **Assistant:** Should incoming items stay saved after you close and reopen the app?
>
> **Me:** Yes, the list has to stay. Keep it on this computer, without accounts or outside access. I want to try an empty form and find one item without affecting the others.

The specification also included storage failure and stale edits. It turned the brief into testable cases, for example: submit an empty form and check that no repair record appears, or search for “kávovar” and check that exactly one matching item remains. For this iteration I explicitly confirmed that design review would use the running app.

## 5. Turn the approved specification into work

Rigel presented a new specification digest after the visual decision, so I explicitly approved the version that was on screen. **Specification approval** lets Rigel plan the work. **Acceptance** comes after trying the app and reviewing the evidence.

I started `$rgx-plan`. The plan separates the local web scaffold, persistence, intake and search, narrow layout, tests and documentation. Ask which task and test go with a requirement you care about. Here, empty-form validation, a failed write and a conflicting update each have their own planned case. That gives you a place to look if a generic “tests passed” summary leaves something unclear.

The first `$rgx-implement` attempt was interrupted. The assistant's environment could not initialize Git, and it subsequently rejected several file edits. In the regular terminal I ran the same scaffold and preflight steps, then reopened the assistant at the project folder with the same approved specification and plan.

~~~sh
rigel scaffold core-repair-flow
make doctor
make install
rigel readiness
~~~

If you have to restart a session, reopen the same project folder and check `rgx-status`. Keep the approved specification and plan in place so the new session can continue from them.

## 6. Open the running app and test the normal entry point

The second `$rgx-implement` pass reported seven passing tests. I opened the app with `make run`, as a workshop operator would. The page looked unstyled and **Přidat věc** (Add item) did nothing. The browser could load the page and its main script, but two files returned HTTP 404.

![First live app with missing styles and a non-working Add item action](images/live-broken-start.webp)

> The server is running in my normal terminal, but the page has no styles and Add item doesn't respond. The browser shows 404 for storage.js and styles.css even though the automated tests passed. Please fix startup through make run and add a test that would catch this.

The assistant registered both files with the server and added an automated check of the registered assets. After restarting the server I could add a repair, filter to one result, complete only that repair and recover it after closing and reopening the browser. At 390 px the list fit without horizontal scrolling.

I also tried the completion button with **Enter** and found that keyboard focus fell back to the page. A stored sample with an impossible 31 February date appeared without a warning. The page identified its language as English even though the interface is Czech. Those became three specific requests for the next implementation pass.

## 7. Check what each passing result means

Rigel's browser storage command takes a committed scenario adapter. An early reply gave `browser-local` where the file path should go. Once the assistant prepared `tests/browser-storage.cjs`, I could exercise reopening, malformed data, an impossible date, concurrent writes, and a forced write error. Several retries corrected the adapter's own expectations. For example, it initially treated the appearance of an error message as a change to the stored data.

The browser checks eventually passed all five storage cases. I then repeated intake twice on the same page. This still failed: after saving the first repair, the form stayed disabled when I opened it again. The independent reviewer also found that a failed status write left the list hidden even after a successful retry. The tests had to cover a second operation and recovery as well as a first success.

For your own app, ask three separate questions: Did a test exercise the actual screen or just a code function? Did an error preserve the previous data? Can I recover and perform the next action without restarting?

## 8. Verify one exact version

I saved the application in the local revision `31ec86b`. On that version the runner recorded 12 tests in `make verify`, all five real browser storage checks, and passing results for S1–S8. I invoked `$rgx-verify core-repair-flow` and asked Rigel to put the results and limits into `verification.md`. A tool receipt refers to that exact source version. Any subsequent change needs fresh checks.

![Desktop browser with the completed repair and its visible confirmation](images/live-confirmation.webp)

![The narrow view after reload with the completed repair still saved](images/live-reopened.webp)

The automatic build and lint checks covered syntax on their stated files. The documentation check established that the expected entry points contained text. Desktop and narrow browser scenarios were exercised in Chromium. The status was verified in its accessibility tree. Spoken output was outside this check. Ask what each result covers before taking “passed” to mean the entire application was exercised.

## 9. Ask for an independent review

With `$rgx-review core-repair-flow`, I supplied two independent reviews of the same revision. The code reviewer repeated the two-tab workflow, two consecutive saves, and a successful retry after a failed write. The visual reviewer inspected the 12 screenshots of the wide and narrow layouts. No blocking finding remained open.

The first chat reply said Rigel had recorded the review. The command itself returned exit code 2 and rejected the record. I sent the actual error. The assistant fixed the output format and linked requirements to their source files. Both `rigel checkpoint core-repair-flow review --record` and `rigel checkpoint core-repair-flow review --check` then returned exit code 0. If the chat and the command disagree, ask the assistant to rerun the command and show the result.

[Verification and independent review records](live-outputs.md)

## 10. Accept the iteration and archive it

With `$rgx-accept core-repair-flow`, I first asked for the exact revision and a list of checks. In a separate message I accepted that revision and explained what I had tried in the running app. I added two repairs, found Petr and marked him complete, found the same record after reopening, and saved my preserved draft after a forced write error. Rigel wrote `acceptance.md` and confirmed the current acceptance with its check command.

I then ran `$rgx-archive core-repair-flow`. Rigel closed the iteration at that revision and attached `docs/operations.md`. The top-level `README.md` stayed with the source. The archive accepts attachments under `docs/`. Put startup and data handling instructions there for your own app.

## 11. Repeat the checks on the whole application

I ran `$rgx-regression` after archiving. Rigel ran the project checks and all eight archived scenarios, S1–S8, again on the same revision. It suggested `$rgx-handoff` after recording and checking the regression outcome. This project had one iteration. If yours has several, also try a task that relies on work from more than one iteration. For example, look up a record created before the latest change.

## 12. Accept a specific revision and its instructions

`$rgx-handoff` presented the revision, startup instructions and a handoff fingerprint. I confirmed the displayed revision and fingerprint in a separate message. Rigel recorded the handoff and confirmed it with the check command and project status.

![Final confirmation and Rigel's reply, captured from the conversation transcript](images/live-handoff.webp)

The operating guide starts with `make doctor`, `make install` and `make run`. The default address is `http://127.0.0.1:3000` on the same computer. I used local port 4197 during the trial. The handoff explains where the records live. They belong to the current browser profile, with no backup in the app. Clearing the site's data removes the records. Agree on any such limit with the person who will use your app before confirming the handoff.

[Actual regression and handoff records](live-outputs.md) · [Full Czech conversation](chat-log.md) · [Abridged English translation](chat-log-en.md)

[Earlier worked example: the equipment lending desk](earlier-example.md)
