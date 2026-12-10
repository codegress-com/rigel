[Rigel](../../README.md) · [Česky](cs.md) · [English conversation](chat-log-en.md) · [Original Czech exchange](chat-log.md)

# From paper slips to a repair desk

Follow a live Rigel session in a new project folder. I played the person who runs the repair desk. I started with one sentence and answered the assistant's questions as they came up. The dialogue below translates the Czech session. You can compare it with the original transcript and use either language for your own project.

**In this tutorial**

[1. Install and start the assistant](#1-install-and-start-the-assistant) · [2. Tell Rigel about the work](#2-tell-rigel-about-the-work) · [3. Test the design before approving it](#3-test-the-design-before-approving-it) · [4. Set one useful outcome and its exceptions](#4-set-one-useful-outcome-and-its-exceptions) · [5. Turn the approved specification into work](#5-turn-the-approved-specification-into-work) · [6. Open the running app and test the normal entry point](#6-open-the-running-app-and-test-the-normal-entry-point)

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

The live pilot is still in implementation and verification. The recorded exchange currently ends before acceptance or handoff.

[Earlier worked example: the equipment lending desk](earlier-example.md)
