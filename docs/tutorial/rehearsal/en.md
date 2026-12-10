[Rigel](../../../README.md) · [Česky](README.md) · [Earlier example](../workbook.md) · [Original dialogue](dialog.md) · [Evidence](evidence.md)

# From a phone call to a ready rehearsal room

In this extended example I played a staff member at a cultural center. We have two rehearsal rooms and groups that call to book them. We need to prevent double bookings and know what to prepare before a rehearsal. The names and dates are fictional. The software and screenshots came from an actual local run of Rigel. Each chapter points to the numbered Czech conversation turns it describes.

**In this chapter** · [Blank folder and brief](#1-start-in-an-empty-folder) · [First design proposals](#4-let-the-preview-expose-problems-before-implementation) · [Running app](#8-open-the-first-generated-app-in-a-browser) · [Tests and rework](#10-check-what-each-test-actually-exercises) · [Preparing the rehearsal](#12-continue-with-the-same-booking) · [Result at both widths](#17-inspect-the-result-after-addressing-review) · [Final regression](#18-repeat-the-journey-across-both-iterations) · [Source handoff](#19-accept-the-source-and-run-instructions)

## 1. Start in an empty folder

I used Rigel source revision `33c4e5e`, which includes separate visual acceptance of the implemented app. Following the [installation guide](../../install.md), I put the local source runner on the path, installed its skills into the trial folder, and checked `rigel contract 2` before opening chat. The terminal provided Node.js 22, Python 3.15 and pnpm 10. The exercise used Rigel's actual skills in the local Codex CLI.

In chat I invoked `$rgx-init`. Rigel initialized its workflow records under `.rigel`. Technology choice and app source were still ahead. I sent `$rgx-new` after the assistant confirmed the initialization. [Recorded initialization](dialog.md#1)

## 2. Establish who does the work

> We arrange rehearsals in two rooms by phone and on a paper calendar at our cultural center. Sometimes we promise the same room to two groups and then we cannot tell what to prepare before a rehearsal.

Rigel first asked who would use the app. It suggested letting staff manage bookings and letting group leads view their own bookings. I clarified that the front desk would still take calls and groups need no access. For the trial, only center staff use the app locally, with no accounts or public access. The front desk needs a wide view, and the technician needs a narrow layout to check preparation quickly. Those were the device targets for the exercise. [Question about access](dialog.md#2) · [User response](dialog.md#3)

**What to take away.** You can explain the work without naming a stack. When the assistant suggests a role that your actual workflow does not need, clarify who does the work and who should have access.

## 3. Describe what the technician actually needs to do

In `$rgx-brief`, Rigel asked what preparation meant. I described an actual job. A choir arrives at six. The technician needs 18 chairs, a stand and two microphones in the large room. Each item must have a clear completion state, and the front desk needs to see whether the room is ready overall. A note about using the side entrance belongs to that booking.

Rigel recorded the journey from the phone call and conflict check through preparation. It identified separate tasks for the front desk and technician and the rule that bookings for the same room cannot overlap. Group access, accounts and external calendar integration were outside the agreed scope. It explicitly listed a misleading ready state with unfinished items as a product risk. [Question and scenario](dialog.md#4) · [Saved detailed brief](evidence.md)

Before completing the detailed brief, I also ran `rigel context implement --json` outside the chat. The command exited with code 2 and returned `/rgx-brief` as the next action. That was a check of the runner's actual phase guard. [Skipped-step test](evidence.md)

## 4. Let the preview expose problems before implementation

In `$rgx-ui`, I asked for reception and technician layouts for an ordinary rehearsal day, with no supplied brand assets. Rigel produced three variants. The first verification attempt stopped because the references lacked saved captures. The assistant then went back and took the missing reference screenshots. [Actual design request](dialog.md#6)

I opened the first generated option A directly in Chromium before a fix. Its desktop screen placed the day schedule beside the preparation detail for one booking. On a phone the two panels stayed side by side. With mobile emulation set to 390 px, the document became 598 px wide. The screenshots also show repeated room labels and left-hand accent bars distracting from the records. I kept this version as evidence for the design correction.

![First generated Rigel concept at desktop width, before revisions](images/concept-first-desktop.webp)

[First mobile concept showing the overflow](images/concept-first-mobile.webp)

The runner also rejected the preview plan's intermediate state labels and caught actual mobile overflow. Once Rigel adjusted the layout, the render returned a visual receipt. That showed the assertions currently in the plan passed. An independent check of the first source found other problems. **New booking** did not open a form, **Technician preparation** did not switch views, and the task checkboxes lacked accessible names. The first rendering plan did not exercise those paths. [Runner and browser output](evidence.md)

I also checked where the visual judgment came from. The assistant recorded 5/5 on every dimension for all three options. The recorded actions contain no separate opinion supporting those ratings. Once the file structure matched the expected format, `rigel visual project-direction quality` returned a pass. The HTML for all three options still contained the same inactive controls. The actual independent review of the initial screens came to a different conclusion. I declined to select an option and asked for fixes in the booking and preparation journeys. [Options offered](dialog.md#6) · [User feedback](dialog.md#7) · [Both checks in the evidence](evidence.md)

In the next pass, each option opened the form, switched to the technician, accepted completed tasks and showed the status on returning to reception. The document stayed within the requested 320 and 390 px widths. In one intermediate version the app inserted the conflict message behind the dialog overlay, where a person could not read it. Its three checkboxes also lacked names in the accessibility tree. When you retest a correction, check that the resulting message is readable at the point of action. [Retest in Chromium](evidence.md)

[Revised technician layout on the phone](images/concept-revised-technician.webp) · [The open form that obscured the error in this revision](images/concept-revised-occluded-error.webp)

Rigel claimed the revised screen had passed independent visual review without blocking findings. A separate reviewer reproduced the problem against the preview receipt beginning `b0fd88`. On the coordinates of the conflict notice, the browser identified a foreground form field. Escape left the dialog open, and after closing it focus stayed on its hidden close button. The reviewer withheld approval. [Second Rigel reply](dialog.md#7) · [Criteria and evidence](evidence.md)

I explicitly deferred selecting a concept so I could judge the running product. I described a quiet day overview with detail alongside it on desktop and a dedicated preparation view on the phone. For visual acceptance I asked to see the conflict inside the open form, named tasks, consistent status across the two views, and no left-hand colored bars on records. [User decision](dialog.md#8)

## 5. Split the work and check the actual stack result

In `$rgx-roadmap`, I described two usable outcomes. First, the front desk must record bookings and reject overlapping times in the same room. Then the technician needs to finish the preparation on the same booking. Before handoff I want to try both steps on one record. Rigel created two dependent iterations, `receive-reservation` and `prepare-reservation`. [Two-stage request](dialog.md#9)

Rigel first recommended `web/nextjs` and described its preflight as successful in a progress message. The saved `result.json` showed `passed: false`. The vulnerability check exited with code 0. The license check exited with code 2 and blocked the profile. For example, the inventory flagged `LGPL-3.0-or-later` in some sharp binaries and `MPL-2.0` in some other packages under the configured policy. The assistant then recognized the blocker and checked the dependency-free `web/vanilla` starter, which passed. The interface in this trial uses web standards without shadcn/ui. [Actual preflight results](evidence.md)

**Your check.** Ask what passed overall and what each individual check found. A dependency decision can change the UI library available to the assistant. Check that the new proposal still includes the intended task and device targets. This roadmap kept both iterations and both screen sizes.

## 6. First iteration – decide what counts as an overlap

I invoked `$rgx-spec` without an ID. Rigel selected the first ready iteration, `receive-reservation`. It asked about a boundary with real consequences. If one rehearsal ends at 18:00 and the next begins at 18:00, can both use the same room? I said yes. Even a minute of actual overlap in the same room is invalid, and a booking at the same time in another room is allowed. [Question about adjacent times](dialog.md#11) · [Answer and proposed specification](dialog.md#12)

The specification gives concrete pairs. Against an existing 18:00–20:00 booking in the large room, 17:00–19:00 in the same room conflicts. 16:00–18:00 is allowed. 18:00–20:00 in the small room is also allowed. A failed booking must leave the draft in the form. Preparation belongs to the second iteration. The first specification covers local browser data, safe handling of corrupt records, and how to observe a failed write.

The runner initially rejected the verbose format used to map data risks to scenario IDs. The assistant corrected the lines. It then needed a visual decision for this iteration. The assistant copied the project deferral forward before asking for separate confirmation. I explicitly confirmed the deferral for this iteration in the specification approval message. [Command evidence](evidence.md) · [Approval of the exact version](dialog.md#13)

## 7. Ask about a case an ordinary demo would miss

In `$rgx-plan`, I asked what would happen if two open tabs tried to book the same room and time together. Rigel chose IndexedDB for the local data. The plan uses one transaction for the conflict check and the write. Even if both tabs initially showed a free slot, the second submission is supposed to recheck the newly saved data. That is a different test from clicking twice in one tab. [Question and plan](dialog.md#14)

Rigel wrote `design.md`, `tasks.md` and a traceability map in `plan-coverage.json`. The plan checkpoint passed and the runner selected implementation as the next step. The tasks cover opening the form, validation, adjacent times, separate rooms, reopening, and data read or write errors. The day view and form must remain usable on desktop and narrow screens. [Saved implementation tasks](evidence.md)

## 8. Open the first generated app in a browser

I invoked `$rgx-implement receive-reservation` and asked for the first approved iteration with a few fictional bookings. Rigel created the app, its Makefile and a local server. The scaffold, doctor, install and readiness steps passed with the default license rules. I opened the first running version through the normal `make run` command on trial port 4271. These captures are from the code Rigel generated before the next feedback message. [Implementation request](dialog.md#15) · [Scaffold and readiness](evidence.md)

![First running desktop schedule for Zkušebny with three example bookings](images/app-first-desktop.webp)

[First running phone layout](images/app-first-mobile.webp) · [Actual inline conflict in the first phone form](images/app-first-mobile-collision.webp)

At each width I opened **Nová rezervace** (“New booking”), entered “Zkouška Křižovatka” and tried the large room from 17:00 to 19:00. The app refused the overlap. This time the error appeared inside the dialog, the entered name remained, and the number of records did not change. Changing the time to 16:00–18:00 saved the booking. An 18:00–19:00 booking in the other room was accepted and both new records survived reload. At 1440, 390 and 320 px the browser showed no overflow or page errors. Two simultaneous attempts at the same available slot produced one saved record and one refusal.

| Problem found | How I saw it | What I asked Rigel to fix |
| --- | --- | --- |
| The conflict omits the conflicting booking. | The form said the room was occupied but did not name **Sbor Harmonie**. | Identify the clashing booking and preserve the original draft while I correct it. |
| Malformed data appears as a normal booking. | A separate test profile displayed a fictional non-existent room at 25:00. | Exclude it and show a useful warning. |
| The day defaults to yesterday after midnight. | At simulated 00:15 in Prague, the new form was prefilled with the previous date. | Use the local working date for the schedule and form. |

[Independent browser record](evidence.md) · [Feedback for the implementation](dialog.md#16)

I also followed the first assistant reply literally. Changing the room for a 19:00–20:30 booking still caused a conflict. The seeded Kapela Sever booking already occupied the small room at that time. The app correctly kept the three original records. An example known to work in the other room was 18:00–19:00.

Rigel tried the default port 3000 and found it busy, then opened the live app on port 3001. The first storage check failed for a different reason. The adapter expected one record and the app had seeded three example bookings. After adjusting test data setup it reported five passes. The same adapter supplied empty functions for holding writes. Its green result did not establish a forced overlap, so I ran the real two-tab browser check independently. [Startup, test and instruction replay](evidence.md)

## 9. Fix the observed problem before formal verification

After the first correction, the running app named **Sbor Harmonie** in the conflict, excluded the malformed record from the booking list, and prefilled the correct local date in the Prague after-midnight test. At all three widths I repeated the rejected overlap, adjacent booking, and free slot in the other room. I also recorded the separate two-tab check. [Browser retest](evidence.md)

In a further pass I entered a booking for tomorrow. The app said **Reservation saved**, but it remained on today's schedule and offered no way to change the day. Also, the initial test named “opens a reservation form” could pass against a helper implemented in the test file. A successful `make verify` did not show that a person could find tomorrow's new reservation.

The current implementation checkpoint failed its own recheck. Rigel tied it to one Git revision and then committed the checkpoint itself, which created a different revision. Finish the source revision before recording the checkpoint. The record should refer back to that existing state. [Tomorrow booking and stale checkpoint evidence](evidence.md) · [Second corrective request](dialog.md#17)

The next correction added **Zobrazit den** (“Show day”). Saving a rehearsal for tomorrow switched the schedule to tomorrow. I returned to today and later found the same booking by picking tomorrow again. The form, reopening, malformed record and failed write checks got named tests in Chromium. The revised storage adapter acquired a real write lock for its concurrency probe. After the last source commit I reran the formal storage check so its receipt used the current revision. All five cases passed. [Current browser and storage evidence](evidence.md)

![Generated desktop schedule after the date control was added](images/app-booking-desktop.webp)

[Named conflict inside the phone form](images/app-booking-mobile-error.webp) · [Tomorrow's reservation reopened on a phone-width viewport](images/app-booking-mobile-tomorrow.webp)

## 10. Check what each test actually exercises

Before invoking `$rgx-verify receive-reservation`, I ran verification at revision `eaaa284` in the normal terminal with the browser tests enabled. The named scenarios S1–S7 and storage checks passed. Check what each result covers. For example, the named overlap test still used an in-memory helper, while the separate live test opened two tabs and checked the final saved state. Rigel also reported that the configured build and lint targets checked syntax and that the docs target checked entry files. [Verification output and scenario list](evidence.md)

### Independent review found a collision in the saved schedule

For review we returned to tomorrow's booking. In one clean browser profile, we saved the large room for 18:00–20:00 tomorrow. After moving the browser clock to the next day and reloading, the app inserted a demo Sbor Harmonie rehearsal for exactly the same room and times. The automatic daily seed bypassed the conflict protection used by the normal form. [Before midnight and after reload](evidence.md)

The eight ordinary visual states showed a readable interface. An additional test with an unbroken 92-character group name expanded the document to 1052 px on both 390 and 320 px viewports. Submitting a blank name showed an overall error but did not connect it to the relevant field. The code review also found that an impossible-date row vanished without a warning because the valid-date filter excluded the row before validation. The independent reviewers withheld acceptance. [Independent findings](evidence.md)

In `$rgx-review` I supplied the two independent reports. The assistant recorded `changes-requested`. The `review --check` command exited with code 2. Because the Markdown fields wrapped the revision values in backticks, `rigel status` did not recognize the rejection as current and suggested recording a pass. The assistant followed the actual findings and returned me to `$rgx-implement`. A formatting error in the review record is a reason to repair the record, not to change the decision. [Review record and status output](evidence.md) · [Feedback to Rigel](dialog.md#19)

Rigel changed demo seeding to run only on the first initialization, moved malformed-record checking ahead of the selected-day filter, and associated errors with the individual fields. In my retest the day rollover left exactly one actual booking. Invalid records stayed off the schedule and a warning appeared. After submitting a blank name, the field had its own message and focus. A 104-character unbroken name fit at 320, 390 and 1440 px. The dialog close button measured 44 × 44 px. [Request for rework](dialog.md#20) · [Retest evidence](evidence.md)

**When the default port is busy.** In this trial another local process already used port 3000. I chose an available port with `PORT=4271 make run` and opened the address the terminal printed. Keep that address for the duration of a test. Browsers keep separate local data on different ports.


### Repeat the edge case where it actually failed

The app already checked dates and times as text. Review inserted malformed data with a one-item array in place of text, such as `["15:30"]`. The original format check let it through, but the app failed to compare the value when sorting the schedule. After Rigel's fix at `8bab8ee`, an independent Chromium test added both array-valued times and an array-valued date. The app excluded both malformed records, kept the three legitimate bookings visible, counted two invalid records in the warning, and loaded without a page error. [Corrective request](dialog.md#21)

Visual review exposed a related blind spot. The long name now fit in the schedule. In a conflict, the same value appeared in a different component, inside the dialog's error message. The dialog scrolled horizontally at 320 and 390 px. To repeat the case, I saved a booking with a long unbroken name, then used a short name to attempt another booking in the same room at an overlapping time. This exercises the error state in the open form itself. [Dialog rework request](dialog.md#22) · [Error state measurements](evidence.md)


Rigel fixed the line wrapping and added the long conflict to the app's Chromium tests. In our replay the dialogs measured 352 px in the 390 px viewport and 282 px in the 320 px viewport. The full message fit the assigned area. The independent visual review of the same revision, `03860be`, averaged 4.70 out of 5. The reviewer still found a small internal shift around the native time fields at 320 px using the iPhone 13 profile. The error text and actions remained usable. [Measurements after the fix](evidence.md#long-conflict-name-after-the-fix--dlouhý-název-v-dialogu-po-opravě)

### An intermittent failure can come from the test

Rigel had reported a green storage check on checkout `03860be`. On the next run the check expected a booking named “First tab”, but “Second tab” had won the race. Only one booking was in storage, which is the intended product behavior. I sent the test back for rework, asking for evidence that both requests were actually queued and only one could save. A fixed delay or a name chosen from click order does not establish that. [Recorded failing run](evidence.md#storage-overlap-flake--nestabilní-test-souběhu) · [Corrective request](dialog.md#23)


At revision `c533469`, the test held an open write and waited for each tab to request its own write. After releasing it the test observed one visible rejection and one saved booking when both tabs reloaded. The formal command passed three times in a row, the independent replay passed another three times, and the complete 17-test suite passed. The adapter by itself would miss two tabs each showing a different valid-looking record. A separate instrumented replay recorded two real requests and the same single booking after both reloaded. [Actual rework](dialog.md#23) · [Independent replay and limits](evidence.md#independent-booking-delta--nezávislá-kontrola-oprav)

Rigel also reduced the minimum width of the time inputs. The final visual review measured a 282 px dialog with 282 px of content at 320 × 568 using the iPhone 13 profile. Before the fix its content extended to 299 px. The page stayed at 320 px. The four required states passed on desktop and narrow targets. The independent score was 4.72 out of 5. The native time input still used AM/PM in this emulator. [Verification for the exact revision](dialog.md#24)

![Booking saved in the verified desktop revision for the first iteration](images/booking-verified-desktop.webp)

[Conflict message on the verified phone layout](images/booking-verified-mobile.webp) · [Phone schedule after saving](images/booking-verified-mobile-outcome.webp)


### Check that the independent decision was actually recorded

The assistant said it had recorded the checkpoint. In the actual terminal, `review --record` exited with code 2. Fields such as `Revision` wrapped the identifier in backticks, and some of the structured record did not match the runner's required format. I intervened as the test observer. I normalized the fields and filled the expected structure directly from the independent reports, scenario receipts and screenshots. The reviewers' decisions and scores and the app source stayed the same. A fresh `--record` and `--check` then passed. [Assistant reply](dialog.md#25) · [Rejected and successful commands](evidence.md#review-format-repair--oprava-formátu-review)


## 11. Accept the behavior and appearance

When I invoked `$rgx-accept receive-reservation`, I held my decision. Rigel first presented the exact revision `c533469`, live form and error captures at both widths, and steps to replay the booking. It separately asked whether I accepted the behavior and whether I accepted the appearance. That distinction remains useful after a successful review. A person can agree that the overlap rule works and still reject how the warning appears on their phone. [Presented evidence and two acceptance questions](dialog.md#26)


Playing the center worker, I explicitly accepted both outcomes for the same commit in the next message. Rigel wrote `acceptance.md` and published the accepted behavior to the local `.rigel/specs/changes/` directory. The checkpoint passed. The separate `$rgx-archive receive-reservation` command retained the source revision, screenshots, tests and receipts together with the app's normal `docs/development.md` and `docs/operations.md`. [Explicit acceptance](dialog.md#27) · [Separate archive command](dialog.md#28)

## 12. Continue with the same booking

After archiving I sent `$rgx-spec` without an identifier. Rigel chose `prepare-reservation` from the ready roadmap items. It depends on the completed booking iteration. This phase prepares an already saved rehearsal. The overlap rules for the two rooms remain part of the baseline the next change has to pass. [Prompt without an ID](dialog.md#29)


Rigel first asked how the preparation tasks should be created: by hand, from a preset, or from reusable templates. I chose hand-written tasks. For one rehearsal the desk worker enters “18 chairs”, “Stand” and “2 microphones” plus a short side-door note. An empty checklist must never show **Ready**. Rigel then asked who could change the tasks. The technician can mark or undo completion; the desk worker edits task names and the note. Undoing a mark takes the rehearsal out of **Ready**. Both work views remain local and require no account. [First question](dialog.md#29) · [Follow-up question](dialog.md#30) · [Completion and undo decision](dialog.md#31)

Before approving the second specification I probed the runner for implementation, project regression and handoff. All three checks exited with code 2. Implementation directed me to planning, project regression to the pending specification, and handoff to regression. [Out-of-order checks](evidence.md#second-iteration-phase-order--pořadí-druhé-iterace)


The draft treated two different cases alike. An empty checklist is valid; adding an item made only of spaces is an error. Reversing a checkmark in one tab also did not exercise the interaction between two work views. I asked what would happen if the receptionist left an older editor open, the technician changed a checkmark, and the receptionist then saved a note. Rigel added two direct scenarios. S10 refuses the blank task name. S11 preserves the technician's latest change when the receptionist saves the note. [Feedback and result](dialog.md#32)

I invoked `$rgx-ui prepare-reservation` and explicitly deferred another mockup. The interface should carry the accepted style forward, open preparation from the booking itself, and let the technician reach the checklist quickly. Rigel recorded `deferred`. Back in the spec, I asked it to put `Persistence: browser-local` on its own line so the runner would require the corresponding evidence. It also checked the machine-readable entries for invalid input, a failed write and a stale update. Rigel presented the exact fingerprint beginning `80a39991`. [Deferred preview](dialog.md#33) · [Presented scope and version](dialog.md#34)


## 13. Plan the checks before the interface exists

Rigel recorded the approval only after I explicitly confirmed the fingerprint. In the separate `$rgx-plan prepare-reservation` phase, it planned to update the existing record in one transaction. Saving from the desk editor should read the latest checked states and merge them with the updated text and note. The concurrency test should open two real views of the same booking. The plan assigned a named test to each of eleven scenarios and called for testing the original booking flow against the accepted baseline. [Approval record](dialog.md#35) · [Plan and outputs](dialog.md#36)


## 14. Move from the schedule to preparation for one booking

The first running version of the second iteration put preparation directly on the saved booking card. I first tried to save Zkouška Křižovatka in the large room from 17:00 to 19:00. The app still refused the overlap with Sbor Harmonie and kept the form open. I changed the time to 16:00–18:00 and added the three agreed tasks to the new booking. At phone width I opened the same booking, switched to **Technický pohled** (“Technician view”), read the side-door note, and checked tasks one at a time. Once all three were checked, **Připraveno** (“Ready”) appeared on the phone and on the desktop schedule after reload. Undoing one task and reloading left two out of three completed. [Actual implementation request](dialog.md#37) · [First cross-width replay](evidence.md#first-booking-to-preparation-pass--první-průchod-od-rezervace-k-přípravě)

![First generated desktop preparation editor open above the schedule](images/preparation-draft-desktop.webp)

[First phone checklist after all three tasks were checked](images/preparation-draft-mobile.webp)

A different order of actions exposed a draft loss. I typed the same note **before** adding a task. Clicking **Přidat úkol** (“Add task”) cleared the unsaved note. I also entered plain text containing angle brackets in a task and note. The browser interpreted some of that text as page formatting instead of displaying it literally. Both issues appeared at 1440, 390 and 320 px. Safe handling of user text and preservation of unfinished work need to be fixed before acceptance. [Replay at three widths](evidence.md#draft-text-and-rendering--rozpracované-hodnoty-a-zobrazení-textu)


For the third case I deliberately refused a local storage write in the test profile. The technician saw a “Could not save the change” message, but the task still appeared checked. After reload it was unchecked again. The message and the checkbox should agree before reload. I returned the iteration to implementation with the three concrete observations and asked that the latest task state be read within the same transaction that saves the receptionist's edits. [Failed write in the browser](evidence.md#failed-preparation-write--odmítnutý-zápis-přípravy) · [Corrective request](dialog.md#38)


The first implementation reply called the iteration complete. `make verify` passed and the two new browser tests ran, but their names did not match any of the eleven scenarios bound in the plan. There was also no adapter for the preparation writes. The original adapter checked booking storage and did not establish task or note persistence. I added the actual planned test names and preparation storage evidence to the corrective work. [Implementation reply](dialog.md#37) · [Plan-to-test inspection](evidence.md#draft-text-and-rendering--rozpracované-hodnoty-a-zobrazení-textu)


### Repeat the behavior you did not ask to change

At the corrective revision `d7774c9`, a refused write no longer left a task checked. The renderer used text nodes and read the draft from the editor when changing the task list. In the next replay the technician's saved note disappeared entirely. I opened the same checklist in two tabs, checked **Stand** in the first and **Chairs** in the second. After both tabs reloaded only Chairs remained checked. Pressing Space also saved the checkbox change, but focus left the checkbox when the editor refreshed. [First repair](dialog.md#38) · [Replay of the side effects](evidence.md#regressions-after-the-first-repair--regrese-po-první-opravě)

I asked for a readable note with no editor, a write that applies one task change to the current record instead of replacing its checklist, and visible focus **after** saving. A test that only checks for the absence of an editor would miss a vanished note. A test that presses Space and checks only the resulting tick would miss lost focus. [Named tests](dialog.md#39) · [Follow-up repair request](dialog.md#40)


At revision `8dfe4ae` the note returned. After both tabs reopened, **Stand** and **Chairs** were both still checked and both views showed **Ready**. The named checks added readable note content, concurrent task changes, and focus retention after saving with Tab reaching the next task. Separate replays also confirmed that angle brackets appeared literally in the text and that a rejected write rolled back the visible checkbox. [Follow-up repair](dialog.md#40) · [Draft, note and two-tab retests](evidence.md#fixed-draft-and-literal-text--opravený-draft-a-doslovný-text)

The formal storage check needed actual preparation actions. As the observer I wrote a test adapter for an existing booking. It verifies reopening after closing Chromium, malformed tasks, an impossible calendar day, two queued edits of different tasks, and a refused write. It reads the actual checked items and note in both tabs. Both checklists must be open before the real write lock is held, so the two writes can queue. All five cases passed in a separate run of the browser storage harness. This adapter is test scaffolding supplied by the observer; the app behavior was generated by Rigel. [Actual adapter output](evidence.md#independent-preparation-storage--nezávislá-kontrola-úložiště-přípravy)

A familiar layout issue appeared in a different component. At 320 px an unbroken 100-character note expanded the dialog content from 282 to 866 px. Also, adding a new item silently removed an existing row if its text was temporarily blank during editing. These cases are a reason to repeat ordinary actions in a different order before accepting the result. [Measurements of both edge cases](evidence.md#long-note-and-editable-draft--dlouhá-poznámka-a-rozepsaná-úprava) · [Final corrective request](dialog.md#41)


In the next revision the blank draft row stayed visible and saving it produced an error. Rigel incorporated the storage test fixture and removed the hardcoded personal Playwright path. The green long-note test again fell short of the observed behavior. It checked the value in the desk editor and the outside width of the dialog. The live technician view still showed 850 px of note content in 250 px of available width. Committing the implementation checkpoint itself also changed the revision after recording it. The runner refused to continue until the checkpoint was current. [Reply after rework](dialog.md#41) · [Rejected checkpoint](evidence.md#second-stale-implementation-checkpoint--zastaralý-checkpoint-druhého-kola) · [Precise corrective request](dialog.md#42)


## 15. Verify the change a person can actually see

After the technician-note fix, the note measured 250 px and the dialog 282 px. Neither had additional horizontal content. Adding a task no longer deleted a blank draft row, and saving let the user correct it. The implementation record became stale again when the assistant committed it after recording it. As the observer I ran a fresh `--record` followed immediately by `--check` on the same revision without another commit. [Measurements after the fix](dialog.md#42) · [Direct checkpoint repair](evidence.md#operator-checkpoint-repair--oprava-checkpointu-pozorovatelem)

Formal `rigel verify` then found a failed keyboard test. It could measure the old checkbox before the write finished and the replacement appeared. A screen reader also announced **Remove Stand** for both the remove button and the editable field. The next correction waits for the replacement checkbox after saving, checks its actual focus, and presses Tab to reach the next task. The edit field and remove button have distinct names. The old failed run had left a browser and the verification lock active. I stopped only the processes belonging to that isolated run, the runner released the lock, and verification could start again on the corrected source. [Failed formal check](evidence.md#keyboard-verification-failure--neúspěch-klávesové-zkoušky) · [Corrective run](dialog.md#43)


Running all tests from both iterations exposed a different problem. An earlier browser test expected a single dialog on the page. After preparation added a second one, the test stopped because its selector was ambiguous. That older test also left a browser open on failure, so it held up the report. The fix was to target the booking dialog specifically and close Chromium on failure while preserving the original named reservation scenarios. [Actual browser error](evidence.md#inherited-dialog-selector--zděděný-výběr-dialogu) · [Corrective request](dialog.md#44)


At revision `c9cde8f`, the combined suite of 32 tests passed. Rigel ran each named preparation case S1–S11 separately. All five browser storage cases passed again, including overlapping task writes and a refused write. In the independent replay the desktop and narrow views used the same saved booking ID. Checking all three tasks showed **Ready** at the desk. After undoing one check, two out of three tasks stayed complete after reload. The runner reports build and lint as syntax checks and the docs target as an entry-point presence check. [Corrected inherited tests](dialog.md#44) · [Actual verification outputs](evidence.md#preparation-verification--ověření-přípravy)

![Actual desktop schedule after completing preparation for Zkouška Křižovatka](images/app-pre-review-desktop.webp)

![Actual technician checklist at phone width, with three completed tasks and the preparation note](images/app-pre-review-mobile.webp)

[Desktop with the preparation editor open](images/app-pre-review-desktop-editor.webp) · [Validation at 320 px](images/app-pre-review-mobile-validation.webp)


## 16. Independent review exercised different paths

When verification reported all 32 tests and S1–S11 passing, two separate reviewers returned revision `c9cde8f` for rework. They checked both source and the running app. Pressing Enter in the partially filled task form closed the editor, reported success and lost the new task. After the app refused a whitespace-only task, clicking **Save** still closed the dialog with a success message. When the technician checked the final task, both the already open receptionist schedule and the detail for the same rehearsal stayed stale. [Verification record](dialog.md#45) · [Independent findings](evidence.md#independent-preparation-review--nezávislé-review-přípravy)

Visual review also refused a write, then successfully retried the same action. The task was checked and **Ready** appeared while the old error remained on screen. Both empty views gave general instructions and omitted an explicit indication that no tasks existed. The review averaged 4.53 out of 5, below the required threshold. We recorded the actual `changes-requested` decision. The corrective request also called for preserving an unfinished note while the other tab updates the visible status. [Returned revision](dialog.md#46) · [Rework request](dialog.md#47)


During rework the assistant attempted a test on the occupied default port 3000. I interrupted it and resumed from the pending changes, explicitly selecting the pilot at port 4271. Results from the interrupted run do not count as application evidence. [Interrupted run](evidence.md#interrupted-default-port-check--přerušená-zkouška-výchozího-portu) · [Resuming at the pilot address](dialog.md#48)


After the interrupted turn two required generated files were still present as uncommitted changes. The next checkpoint passed only while the assistant temporarily stashed them. I included both already generated files in the same trial source without rewriting the app, then checked the complete revision. A fresh browser demonstrated one more issue in the combined app. **Add** left the task text in the field and the next **Save** included it a second time. The stored checklist showed two copies of **Stand**. The correction clears the field after a successful add and preserves the user's unfinished text when the other tab posts an update. [Combined revision](evidence.md#complete-preparation-revision--úplná-zdrojová-revize-přípravy) · [Second rework after review](dialog.md#49)

For the next replay I opened both views in the same browser profile before making the change. The technician checked **Stand**. Both schedules and both open details changed to **Ready** without reload. The receptionist's pending note and new task stayed in the editor. Undoing the check updated both views again. A successful retry after a refused write cleared the earlier alert. The replay uses the actual controls for each observation. [Corrected scenario run](evidence.md#preparation-verification--ověření-přípravy)


The independent browser completed this path. In the combined verification two new tests still measured the app before the write finished. They checked the dialog immediately after clicking, while it could still be open. As the observer I changed those two tests to wait for the real close and left the app code as generated. I then repeated formal verification, including the complete path. [Timing failure](evidence.md#asynchronous-test-failure--selhání-načasování-testu)


## 17. Inspect the result after addressing review

I brought revision `fe273bf` and refreshed screenshots back to the independent reviewers. They checked both already open tabs, empty copy in both roles, the readable note, Enter and whitespace, keyboard focus, and retry after a refused write. Visual review scored **4.82 out of 5**, with no remaining blocking findings. A remote update can still move focus away from the receptionist’s note while preserving its text. The focus ring around the note also sits close to the next label. The review retained both small findings. [Independent follow-up](evidence.md#completed-independent-preparation-review--dokončené-nezávislé-review-přípravy)

The assistant meanwhile repeated the general verification without browser mode enabled. Make recorded 12 passes and 22 skips, overwriting the earlier browser report. I reran the runner against the same source with Chromium enabled, the installed Playwright module, and the verified local address. I also prepared the exact machine-readable review fields from the two independent decisions and current artifact hashes. [Run without browser mode](dialog.md#50) · [Skipped tests](evidence.md#verification-with-browser-tests-disabled--ověření-s-přeskočeným-prohlížečem) · [Current complete result](evidence.md#preparation-verification--ověření-přípravy)

![Current desktop schedule after completing the same booking at phone width](images/app-final-desktop.webp)

![Current phone checklist with three completed tasks and the saved note](images/app-final-mobile.webp)

[Desktop preparation editor](images/app-final-desktop-editor.webp) · [Validation at 320 px](images/app-final-mobile-validation.webp)


This time the current review record and its recheck passed. In `$rgx-accept`, Rigel again presented the exact revision and asked separately about behavior and appearance. In the next message I played the center worker and accepted both for `fe273bf`, which matched the current screenshots. The runner preserved both decisions and the separate acceptance check passed. [Recorded review](dialog.md#51) · [Real screens presented](dialog.md#52) · [Simulated user acceptance](dialog.md#53)


In `$rgx-archive prepare-reservation` the two approvals were retained with their revision, checks and documentation for the next operator. Project status then showed both iterations archived and offered overall regression. [Second iteration archive](dialog.md#54)

## 18. Repeat the journey across both iterations

Before handoff I invoked `$rgx-regression` separately. The complete path starts with an overlapping slot being refused in one room. It then saves the corrected time, adds preparation to the same booking, and checks all tasks from the narrow technician view. Undoing one task is checked again after reopening. Alongside that combined path, the cases retained from each iteration are replayed.

In the detailed brief Rigel described the required cross-iteration regression in a sentence that continued after `Cross-iteration regression: required`. The runner recognizes that marker as a complete line. The control run before adding the plan exited with code 0 and listed all 18 per-iteration cases without requiring a combined journey. [Marker check output](evidence.md#regression-journey-marker--značka-průřezové-regrese) I had the journey named explicitly in the machine-readable plan and linked to an executable browser test so it would be required. [Manual regression command](dialog.md#55)


The new test’s first runs counted checkboxes before the role changed or reloaded before the undo write completed. The revised test waits for the real technician view and the status after the write. The app then passed all 35 tests with zero skips. All **19 named scenarios** bind to the same regression receipt. Eighteen came from the two archived iterations and the nineteenth is `journey/booking-to-preparation`. A separate replay also verifies the booking and preparation path against the same saved ID. [Named regression plan and outputs](evidence.md#executed-product-regression--skutečná-regrese-produktu)


## 19. Accept the source and run instructions

`$rgx-handoff` presented source revision `3a0376d`, the exact regression receipt, and the startup instructions. This revision added the final regression test. The app files stayed the same as the accepted second iteration. Playing the center worker, I approved the exact presented revision in a separate message. The handoff check and project status then both confirmed `Product accepted and handed off.` [Presentation](dialog.md#56) · [Final trial approval](dialog.md#57) · [Actual status check](evidence.md#final-handoff-check--kontrola-předání)

From the local source folder, follow the startup steps in the handoff record. These are the terminal commands used in this trial.

```sh
make doctor
make install
PORT=4271 make run
```

Open `http://127.0.0.1:4271`. Try the receptionist and technician views in two tabs in the same browser profile. I emulated the phone width in Chromium. For a new rehearsal, use a fresh profile or a separate trial port so you can begin with sample data and still keep your previous run. [Actual handoff document](evidence.md#rigelproducthandoffmd)

## What to try in your own project

- Start from a work situation and who handles it. Add details about permissions, technology and appearance when they influence the next decision.
- When you see a problem, give the shortest real replay. “I type a note, add a row, and my note disappears. The note should still be there.” Repeat the same actions after the fix.
- Vary the order from the demo. Try Enter in a partially completed field, retry after a refusal, refresh the screen and open the same item in two tabs. Each action exposed a different issue in this trial.
- When you accept the work, ask for the current source revision, the running result and the limits of the checks. That connects what you just saw to the version the next person will receive.
