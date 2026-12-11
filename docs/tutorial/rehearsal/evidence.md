# Evidence · Výstupy z běhu

[Česky](README.md) · [English](en.md) · [Recorded conversation](dialog.md)

[Setup / Inicializace](#setup--inicializace-nástrojů) · [Booking checks / Rezervace](#booking-review-rechecks--opakované-zkoušky-před-převzetím-rezervací) · [Preparation checks / Příprava](#preparation-verification--ověření-přípravy) · [Regression / Regrese](#executed-product-regression--skutečná-regrese-produktu) · [Handoff / Předání](#final-handoff-check--kontrola-předání)

These records are selected from the actual run. Local paths are abbreviated.

Výřezy jsou ze skutečného běhu. Místní cesty jsou zkrácené.

## Setup · Inicializace nástrojů

``````text
Rigel workflow contract: 2
[rigel-source]/bin/rigel
33c4e5e8c80e8e0aa128aa92c6836d5e1ac40864
v22.23.4
Python 3.15.2
10.34.9
GNU Make 3.81
``````

## Early implementation rejected · Odmítnutý pokus přeskočit zadání

``````text
Project: [pilot]/app
Next: /rgx-brief
{"phase": "implement", "status": "blocked", "code": "detail", "reason": "Finish /rgx-brief first. Complete the required fields in detail.md.", "next": "/rgx-brief", "message": "Nejprve dopl\u0148te podrobn\u00e9 zad\u00e1n\u00ed a vizu\u00e1ln\u00ed po\u017eadavky.", "id": null, "files": [], "coverage": false, "named_tests": false, "context": []}
early implement exit: 2
``````

## Early roadmap rejected · Odmítnutý pokus přeskočit návrh

``````text
{"phase": "roadmap", "status": "blocked", "code": "direction", "reason": "Finish /rgx-ui first. Complete the required fields in spec.md.", "next": "/rgx-ui", "message": "Nejprve vyberte nebo v\u00fdslovn\u011b odlo\u017ete vizu\u00e1ln\u00ed n\u00e1vrh.", "id": null, "files": [], "coverage": false, "named_tests": false, "context": []}
early roadmap exit: 2
``````

## First render attempts · První pokusy o vykreslení

``````text
Visual decision: pending
Rigel: Reference 1 requires url, observed, adopt, avoid, capture.
Exit code: 2

Rigel: Capture steps require unique UI state slugs.
Exit code: 2

Broken mobile preview option-a.html: horizontal overflow
Rigel: Preview rendering failed. See the browser output and rerun after fixing it.
Exit code: 2

Verified captures: [pilot]/app/.rigel/product/direction/ui/rendered
Visual receipt: 8925628cdaf048000ffc2b781b6ac330766bcc448ade21f330d9483aaae0b64f
Exit code: 0
``````

## First draft browser probe · První zkouška návrhu v prohlížeči

``````text
Requested viewport = 390 CSS px
Measured document = 598 CSS px
Visible rehearsal records = 3
Visible reservation forms after clicking New booking = 0
``````

## Visual scorecard check · Ověření záznamu vizuálního hodnocení

``````text
option-a.html content comparison exit: 0
option-b.html content comparison exit: 0
option-c.html content comparison exit: 0
Rigel: Missing regular workflow document: preview-design-review.json
Exit code: 2
Rigel: Record the independent design reviewer, current preview receipt and selected option scorecard.
Exit code: 2
Rigel: Record the independent design reviewer, current preview receipt and selected option scorecard.
Exit code: 2
Visual quality pass: option-a.html, option-b.html, option-c.html
Exit code: 0
``````

## Independent preview review · Nezávislé review prvního náhledu

``````text
Independent initial preview review by rehearsal_preview_review.
Source reviewed: proof/first-concepts/source/option-a.html through option-c.html.
Screenshots: proof/first-concepts/desktop.png and mobile.png.
Disposition: blocked.
Hierarchy 3, layout 2, typography 3, components 2, interaction 1, responsive 1.
- Chromium at requested 390px measured document widths 598, 478, 653px for A, B and C respectively.
- Technician preparation did not switch the active view and New booking opened no form in all three options.
- All three exposed three unnamed checkboxes. Mobile checking failed in A and C; B could reach Ready despite overflow.
- Desktop A gives the day a usable hierarchy, though repeated room/time text and decorative left rails impede scanning.
- 14 May 2026 fell on Thursday, but the fixture displays Tuesday.
- In the next render exercise the actual booking conflict, first task and completed preparation, including 320 and 390px.
``````

## Revised preview probe · Zkouška první opravy návrhu

``````text
{"option":"a","width":1440,"notes":["Conflict Tento termín je ve Velkém sále obsazený sborem Harmonie."],"failures":["conflict message obscured by overlay or outside viewport","checklist control lacks a name","checklist control lacks a name","checklist control lacks a name"]}
{"option":"a","width":390,"notes":["Conflict Tento termín je ve Velkém sále obsazený sborem Harmonie."],"failures":["conflict message obscured by overlay or outside viewport","checklist control lacks a name","checklist control lacks a name","checklist control lacks a name"]}
{"option":"a","width":320,"notes":["Conflict Tento termín je ve Velkém sále obsazený sborem Harmonie."],"failures":["conflict message obscured by overlay or outside viewport","checklist control lacks a name","checklist control lacks a name","checklist control lacks a name"]}
{"option":"b","width":1440,"notes":["Conflict Tento termín je ve Velkém sále obsazený sborem Harmonie."],"failures":["conflict message obscured by overlay or outside viewport","checklist control lacks a name","checklist control lacks a name","checklist control lacks a name"]}
{"option":"b","width":390,"notes":["Conflict Tento termín je ve Velkém sále obsazený sborem Harmonie."],"failures":["conflict message obscured by overlay or outside viewport","checklist control lacks a name","checklist control lacks a name","checklist control lacks a name"]}
{"option":"b","width":320,"notes":["Conflict Tento termín je ve Velkém sále obsazený sborem Harmonie."],"failures":["conflict message obscured by overlay or outside viewport","checklist control lacks a name","checklist control lacks a name","checklist control lacks a name"]}
{"option":"c","width":1440,"notes":["Conflict Tento termín je ve Velkém sále obsazený sborem Harmonie."],"failures":["conflict message obscured by overlay or outside viewport","checklist control lacks a name","checklist control lacks a name","checklist control lacks a name"]}
{"option":"c","width":390,"notes":["Conflict Tento termín je ve Velkém sále obsazený sborem Harmonie."],"failures":["conflict message obscured by overlay or outside viewport","checklist control lacks a name","checklist control lacks a name","checklist control lacks a name"]}
{"option":"c","width":320,"notes":["Conflict Tento termín je ve Velkém sále obsazený sborem Harmonie."],"failures":["conflict message obscured by overlay or outside viewport","checklist control lacks a name","checklist control lacks a name","checklist control lacks a name"]}
``````

## Independent revised preview review · Nezávislé review druhého náhledu

``````text
Independent revised preview review by rehearsal_revised_preview_review.
Reviewed exact receipt b0fd88e85b3a8479e58768f7a3da7d4844ca12ec486e64e008407d4fdc2b2b16.
Disposition: blocked.
Candidate A scores: hierarchy 4, layout 4, typography 3.5, components 3.5, interaction 2, responsive 4.
- option-1-mobile-occupied-room.png shows the form and overlay; the reported conflict is outside the modal and cannot be read.
- option-1-mobile-technician-view.png fits on the mobile viewport with the tasks visible, but New booking remains a high-priority action within the technician view.
- The checklist inputs still have only adjacent text with no associated accessible name. The fixture labels 14 May 2026 as Tuesday, though it was a Thursday.
``````

## Starter preflight · Ověření startovacího profilu

``````text
profile = web/nextjs
passed = False
checks = {"cve": 0, "licenses": 2}
command exit = 1
  Apache-2.0 AND LGPL-3.0-or-later: 3 package(s), including @img/sharp-win32-arm64@0.35.6, @img/sharp-win32-ia32@0.35.6, @img/sharp-win32-x64@0.35.6
  Apache-2.0 AND LGPL-3.0-or-later AND MIT: 1 package(s), including @img/sharp-wasm32@0.35.6
  BlueOak-1.0.0: 3 package(s), including @isaacs/nonrecursive-glob-match@1.1.0, graceful-fs@4.2.12, minimatch@11.0.12
  CC-BY-4.0: 1 package(s), including caniuse-lite@1.0.30001832
  CC0-1.0: 1 package(s), including language-subtag-registry@0.3.23
  LGPL-3.0-or-later: 10 package(s), including @img/sharp-libvips-darwin-arm64@1.3.5, @img/sharp-libvips-darwin-x64@1.3.5, @img/sharp-libvips-linux-arm64@1.3.5
  MPL-2.0: 13 package(s), including axe-core@4.14.1, lightningcss-android-arm64@1.32.0, lightningcss-darwin-arm64@1.32.0
Blocked by licenses. See .rigel/reports/readiness/.
Starter preflight for web/nextjs: Blocked by licenses. See .rigel/reports/readiness/.
``````

## First specification checks · První kontroly specifikace

``````text
{"decisions": []}
Rigel: Map each data risk to an approved scenario, for example '- Risk failed-write S2'.
Exit code: 2

{"decisions": []}
Rigel: A visual decision is pending. Run /rgx-ui before final approval.
Exit code: 2

8c625ed98a4150e5d132bef2167ba1855e1f7d37afac3820577d97a29eecde67
Specification: [pilot]/app/.rigel/changes/receive-reservation/spec.md
Exit code: 0
``````

## Real scaffold and local readiness · Založení aplikace a kontrola připravenosti

``````text
Scaffolded web/vanilla in [pilot]/app
ready: git
ready: make
ready: Node.js 22.23.4 with node:test
v22.23.4
No third-party dependencies declared: Browser standards and Node.js built-ins only.
No third-party dependencies declared: Browser standards and Node.js built-ins only.
No third-party dependencies declared: Browser standards and Node.js built-ins only.
No third-party dependencies declared: Browser standards and Node.js built-ins only.
Passed for the configured inventories and policy.
Dependency readiness evidence: .rigel/reports/readiness
Exit code: 0
``````

## First startup and storage adapter · První spuštění a adaptér úložiště

``````text
node:events:497
      throw er; // Unhandled 'error' event
      ^

Error: listen EADDRINUSE: address already in use 127.0.0.1:3000
    at Server.setupListenHandle [as _listen2] (node:net:1941:16)
    at listenInCluster (node:net:1998:12)
    at node:net:2207:7
    at process.processTicksAndRejections (node:internal/process/task_queues:89:21)
Emitted 'error' event on Server instance at:
    at emitErrorNT (node:net:1977:8)
    at process.processTicksAndRejections (node:internal/process/task_queues:89:21) {
  code: 'EADDRINUSE',
  errno: -48,
  syscall: 'listen',
  address: '127.0.0.1',
  port: 3000
}

Node.js v22.23.4
make: *** [run] Error 1
Exit code: 2

Storage output: [pilot]/app/.rigel/changes/receive-reservation/implemented-ui/storage.log
Exit code: 1
``````

## Storage fixture mismatch · Nesoulad dat v testu úložiště

``````text
reopen
+ actual - expected

  [
+   'Dětský sbor',
    'První karta',
+   'Sbor Harmonie',
+   'Kapela Sever'
  ]
``````

## First generated browser output · První běžící výstup

``````text
{"caseName":"visual and booking path","target":"desktop","width":1440,"documentWidth":1440,"initialCount":3,"conflictCount":3,"conflict":"Tento sál je v uvedený čas obsazený. Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":false,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"mobile","width":390,"documentWidth":390,"initialCount":3,"conflictCount":3,"conflict":"Tento sál je v uvedený čas obsazený. Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":false,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"narrow","width":320,"documentWidth":320,"initialCount":3,"conflictCount":3,"conflict":"Tento sál je v uvedený čas obsazený. Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":false,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"two tabs one slot","states":[{"formError":0,"status":"Rezervace byla uložena."},{"formError":1,"status":""}],"committed":1}
{"caseName":"malformed fixture","invalidEntryVisible":1,"status":""}
{"caseName":"local calendar date at 00:15 CET","expected":"2026-12-11","actual":"2026-12-10"}
``````

## Stale implementation checkpoint · Zastaralý kontrolní bod implementace

``````text
3fc7109
Current implementation checkpoint exit: 2
Storage evidence revision: a8fdc2ce5268cc11c19a8beb8583b6eaae9eea45
``````

## Replaying the suggested instructions · Opakování doporučeného postupu

``````text
Velký sál 19:00-20:30: Tento sál je v uvedený čas obsazený. Vyberte jiný čas nebo druhý sál.
Malý sál 19:00-20:30: Tento sál je v uvedený čas obsazený. Vyberte jiný čas nebo druhý sál.
Rows after both attempts: 3
``````

## Tomorrow booking retest · Zkouška rezervace na další den

``````text
Confirmation: Rezervace byla uložena.
Date heading: čtvrtek 10. 12. 2026
Saved reservation shown: 0
Date controls outside the booking form: 0
``````

## First implementation correction retest · Opakovaná zkouška první opravy

``````text
{"caseName":"visual and booking path","target":"desktop","width":1440,"documentWidth":1440,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"mobile","width":390,"documentWidth":390,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"narrow","width":320,"documentWidth":320,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"two tabs one slot","states":[{"formError":1,"status":""},{"formError":0,"status":"Rezervace byla uložena."}],"committed":1}
{"caseName":"malformed fixture","invalidEntryVisible":0,"status":""}
{"caseName":"local calendar date at 00:15 CET","expected":"2026-12-11","actual":"2026-12-11"}
``````

## Checkpoint recheck and older storage evidence · Opakovaná kontrola a starší doklad uložení

``````text
e9ce6a1
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
Current implementation checkpoint exit: 0
Storage evidence revision: 94beea7356e5ca0f534cbcf125e35721cf50ce73
``````

## Corrected booking flow · Opravený průchod rezervací

``````text
{"caseName":"visual and booking path","target":"desktop","width":1440,"documentWidth":1440,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"mobile","width":390,"documentWidth":390,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"narrow","width":320,"documentWidth":320,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"two tabs one slot","states":[{"formError":0,"status":"Rezervace byla uložena."},{"formError":1,"status":""}],"committed":1}
{"caseName":"malformed fixture","invalidEntryVisible":0,"status":"1 neplatný záznam byl skryt z přehledu."}
{"caseName":"book and reopen a future day","dayBefore":"2026-12-10","dayAfter":"2026-12-11","switchedOnSave":true,"reopened":true}
{"caseName":"local calendar date at 00:15 CET","expected":"2026-12-11","actual":"2026-12-11"}
``````

## Storage recheck at application source · Kontrola úložiště na aktuální revizi

``````text
eaaa284
Storage output: [pilot]/app/.rigel/changes/receive-reservation/implemented-ui/storage.log
PASS reopen
PASS malformed
PASS impossible_date
PASS overlapping_write
PASS write_error
Current storage check exit: 0
``````

## First iteration verification · Ověření prvního kola

``````text
eaaa284
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
No third-party dependencies declared: Browser standards and Node.js built-ins only.
No third-party dependencies declared: Browser standards and Node.js built-ins only.
Collected test files: tests/receive-reservation.browser.test.mjs, tests/receive-reservation.test.mjs
build coverage: syntax-only (server.mjs)
lint coverage: syntax-only (public/app.js)
docs coverage: entry-points-only (README.md, docs/development.md, docs/operations.md)
Verification passed: .rigel/reports/receive-reservation/verification.json
Makefile output: .rigel/reports/receive-reservation/verify.log
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S1: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S1.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S2: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S2.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S3: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S3.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S4: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S4.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S5: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S5.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S6: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S6.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S7: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S7.log)
``````

## Reopened tomorrow with a duplicate · Zkouška duplicitní rezervace po půlnoci

``````text
Before midnight: [
  '\n    18:00–20:00\n    Zítřejší testovaný souborVelký sál\n    Příprava čeká'
]
After midnight and reload: [
  '\n' +
    '    10:00–12:00\n' +
    '    Dětský sborVelký sálPříchod přes hlavní vchod\n' +
    '    Příprava čeká',
  '\n    18:00–20:00\n    Zítřejší testovaný souborVelký sál\n    Příprava čeká',
  '\n    18:00–20:00\n    Sbor HarmonieVelký sálBoční vchod\n    Příprava čeká',
  '\n' +
    '    19:00–22:00\n' +
    '    Kapela SeverMalý sálVlastní aparatura\n' +
    '    Příprava čeká'
]
Conflicting demo row appeared: true
``````

## Independent implementation review · Nálezy nezávislého review

``````text
Independent review of eaaa284 by rehearsal_booking_code_review and rehearsal_booking_app_visual.
Overall: changes requested. Do not record a passing review or presentation.
Code result: R3 BLOCKED. Create a booking for tomorrow in Velký sál at 18:00–20:00, then advance the browser clock and reload. The same browser displays both the original booking and a newly seeded Sbor Harmonie entry occupying the exact slot. Source: public/app.js startup seed(todayIso); public/features/reservation-store.js per-date seed using direct store.put. The separate real two-tab browser check passed. The S2 named test uses a sequential in-memory helper.
Visual result: hierarchy 4.7, layout 4.6, typography 4.5, components 4.5, interaction 4.7, responsive 4.1. Actual artifacts: app/.rigel/changes/receive-reservation/implemented-ui/live-{desktop,narrow}-{initial,confirmation,error,outcome}.png. Keyboard Enter opened/focused the form and Escape returned focus at 1440/390/320. P2: entering a 92-character unbroken rehearsal name at 390px pushes the document to 1052px; ordinary fixtures otherwise fit. Secondary P3: native date picker uses OS-style AM/PM in the reference Chromium build, and the mobile dialog close control measured 24×26 CSS px. Preserve the observed working task and fix before approval.
Additional verified findings from both reviewers:
- R8/S6: a record with impossible or missing date stays hidden but does not produce any warning. listByDate filters by the valid date index before validating the rows. The storage adapter checks only the list names in this case. Detect malformed records also when the invalid date does not match the query, keep the good bookings and show a useful warning.
- S5: blank ensemble/reversed interval produces only a shared form summary, focuses that summary, and supplies no aria-invalid or aria-describedby on the corresponding field. Associate the field-specific message and move focus to the invalid field; keep the existing in-dialog alert for a booking conflict.
- Visual P3: selected future day with no bookings says “Na dnešek”. Use wording corresponding to the selected day. Focus color was 1.51:1 against white, unlike normal text and conflict (both passed observed contrast). Use the existing darker primary hue for visible keyboard focus.
``````

## Recorded review return · Záznam vrácení k opravě

``````text
# Independent review

Decision: changes-requested

Revision: `eaaa2845153302fc055459f59a6e31e56ca3b1fb`

Approved specification: `8c625ed98a4150e5d132bef2167ba1855e1f7d37afac3820577d97a29eecde67`

Verification receipt: `51d9f7475f8ea2b766b7b3883bbef7390c92172d7446a49051c22779f7df1121`

Reviewer: `rehearsal_booking_code_review` and `rehearsal_booking_app_visual`

Review session: `../proof/first-review-blockers.md` (independent code and visual review; reviewed revision against its parent)

## Requirement coverage

The reviewer inspected the approved specification, AGENTS.md, `.rigel/engineering.md`, `.rigel/stack-guide.md`, current verification receipt, all S1–S7 scenario results, browser-local storage evidence, and desktop/narrow implemented UI captures. The independent proof confirms the separate two-tab check, but the S2 plan-mapped named test itself remains a sequential in-memory helper; this is recorded as a coverage limitation, not treated as proof of the concurrency invariant.

| Requirement | Entry | Rule | Write | Scenarios | Observation |
| --- | --- | --- | --- | --- | --- |
| R1 | `public/index.html`, `public/app.js` | `public/app.js:42-66` | — | S1 | Browser opened the overview, form and day picker on desktop and narrow viewports. |
| R2 | `public/index.html:47-64` | `public/features/reservations.js:19-41` | — | S1, S5 | Labels are present, but S5 lacks field-specific error association and `aria-invalid`. |
| R3 | `public/app.js:78-89` | `public/features/reservation-store.js:41-47`, `public/features/reservations.js:29-31` | `public/features/reservation-store.js:47` | S2, S3 | Current write-time overlap check works for existing records, but rollover seeding can add a conflicting sample record after the browser date advances. |
| R4 | `public/index.html:50-54` | `public/features/reservations.js:29-31` | `public/features/reservation-store.js:47` | S4 | Browser check accepted equal times in the two rooms. |
| R5 | `public/app.js:69-89` | `public/features/reservation-store.js:11-16` | `public/features/reservation-store.js:47` | S2, S5 | Conflict stays in the dialog and names the conflicting booking; invalid-input feedback is only a shared summary. |
| R6 | `public/app.js:42-49,78-83` | `public/features/reservation-store.js:31-36` | `public/features/reservation-store.js:47` | S1, S3, S4 | Successful records render, including future-day selection; rollover seed can invalidate the result. |
| R7 | `public/styles.css:47-60` | `public/styles.css:20-45` | — | S1, S2 | 1440, 390 and 320 px evidence exists; a 92-character unbroken name overflows at 390 px. |
| R8 | `public/features/reservation-store.js:31-36` | `public/features/reservations.js:8-27` | `public/features/reservation-store.js:47` | S6, S7 | Valid reopen and failed-write behavior pass, but malformed records outside the selected date index remain invisible and produce no warning. |

## Findings

1. **R3/S6 — blocking correctness defect: date rollover seeds a colliding sample booking.** In `public/app.js:93`, startup calls `store.seed(todayIso)`. `public/features/reservation-store.js:55-68` creates the sample `Sbor Harmonie` with direct `store.put` for every newly observed date. The independent reviewer reproduced: save a valid tomorrow booking in Velký sál at 18:00–20:00, advance the browser clock, reload, and the same browser shows both the original booking and a new Sbor Harmonie at the same slot. A future-day booking must never be made invalid by demo seeding. Prove the fix with a browser test that crosses the date boundary and preserves the original booking without inserting a colliding seed.

2. **R8/S6 — blocking data-integrity defect: malformed records outside the queried date are never inspected.** `public/features/reservation-store.js:31-35` first reads `index("date").getAll(date)` and only then validates rows. An impossible or missing date therefore cannot contribute to `lastInvalidCount` and no warning is shown. Keep valid bookings, detect malformed stored rows regardless of the selected date, and display a useful warning without crashing. Extend the storage evidence beyond the current adapter assertion that only checks visible names.

3. **S5/R2/R5 — blocking accessibility and recovery defect: invalid feedback is not field-specific.** `public/app.js:73-76` sends every validation failure to the shared `#form-error` summary and focuses that summary. Inputs in `public/index.html:47-64` have no `aria-invalid` or `aria-describedby` path to the relevant message. For blank name and reversed interval, mark the corresponding control invalid, associate a readable message, focus the invalid control, and keep the conflict message inside the open dialog.

4. **R7 — blocking narrow-layout defect: long unbroken names overflow at 390 px.** The independent visual run entered a 92-character unbroken rehearsal name and measured document width 1052 px at a 390 px viewport. Add an appropriate word-breaking rule for user-provided names and prove no horizontal overflow with that exact kind of input.

5. **P3 visual/content defect: the empty state uses the wrong day.** `public/app.js:48` always says `Na dnešek`, even after a future day is selected. Use wording that refers to the selected date.

6. **P3 accessibility visual defect: keyboard focus is too low contrast.** `public/styles.css:42` uses the pale `#bad9ca` focus outline; the independent review measured 1.51:1 against white. Use the existing darker primary hue or another clearly visible focus treatment and recheck at 1440, 390 and 320 px.

7. **P3 responsive polish:** the independent review measured the mobile dialog close control at 24×26 CSS px and observed OS-style AM/PM rendering for the native date control in the reference Chromium build. Keep the native control if needed, but enlarge the close target to a comfortable touch size and record the platform limitation.

## Disposition

The independent conclusion is `changes-requested`. These findings prevent acceptance and handoff. Route the implementation defects back to `/rgx-implement receive-reservation`; do not run `/rgx-accept` or `/rgx-handoff` for this revision.
``````

## Rejected review checkpoint · Odmítnutý kontrolní bod review

``````text
Current review checkpoint exit: 2
Project: [pilot]/app
Profile: web/vanilla
Dependency readiness: Passed for the configured inventories and policy.
  receive-reservation: /rgx-review (Record Decision with current value 'pass'.)
  prepare-reservation: planned
Next: /rgx-review (Record Decision with current value 'pass'.)
``````

## Direct retest of review findings · Přímé opakování nálezů review

``````text
{"width":1440,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":1440,"modalCloseSize":[44,44]}
{"width":390,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":390,"modalCloseSize":[44,44]}
{"width":320,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":320,"modalCloseSize":[44,44]}
{"test":"invalid dates in storage","displayed":0,"status":"2 neplatný záznam byl skryt z přehledu."}
Before midnight: [
  '\n    18:00–20:00\n    Zítřejší testovaný souborVelký sál\n    Příprava čeká'
]
After midnight and reload: [
  '\n    18:00–20:00\n    Zítřejší testovaný souborVelký sál\n    Příprava čeká'
]
Conflicting demo row appeared: false
``````

## Verification after review fixes · Ověření po opravách z review

``````text
5808b2b84092b6e72a6b00aed3f6055851619ad6
{"caseName":"visual and booking path","target":"desktop","width":1440,"documentWidth":1440,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"mobile","width":390,"documentWidth":390,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"narrow","width":320,"documentWidth":320,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"two tabs one slot","states":[{"formError":0,"status":"Rezervace byla uložena."},{"formError":1,"status":""}],"committed":1}
{"caseName":"malformed fixture","invalidEntryVisible":0,"status":"1 neplatný záznam byl skryt z přehledu."}
{"caseName":"book and reopen a future day","dayBefore":"2026-12-10","dayAfter":"2026-12-11","switchedOnSave":true,"reopened":true}
{"caseName":"local calendar date at 00:15 CET","expected":"2026-12-11","actual":"2026-12-11"}
{"width":1440,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":1440,"modalCloseSize":[44,44]}
{"width":390,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":390,"modalCloseSize":[44,44]}
{"width":320,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":320,"modalCloseSize":[44,44]}
{"test":"invalid dates in storage","displayed":0,"status":"2 neplatný záznam byl skryt z přehledu."}
Before midnight: [
  '\n    18:00–20:00\n    Zítřejší testovaný souborVelký sál\n    Příprava čeká'
]
After midnight and reload: [
  '\n    18:00–20:00\n    Zítřejší testovaný souborVelký sál\n    Příprava čeká'
]
Conflicting demo row appeared: false
``````

## Long conflict name before the fix · Dlouhý název v dialogu před opravou

``````text
{"width":1440,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":1440,"modalCloseSize":[44,44]}
{"test":"long conflicting reservation name","width":1440,"error":[510,862],"dialog":[560,887],"containsName":true}
{"width":390,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":390,"modalCloseSize":[44,44]}
{"test":"long conflicting reservation name","width":390,"error":[318,862],"dialog":[352,879],"containsName":true}
{"width":320,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":320,"modalCloseSize":[44,44]}
{"test":"long conflicting reservation name","width":320,"error":[248,862],"dialog":[282,879],"containsName":true}
{"test":"invalid dates in storage","displayed":0,"status":"2 neplatný záznam byl skryt z přehledu."}
``````

## Long conflict name after the fix · Dlouhý název v dialogu po opravě

``````text
03860be8f82a79027b47dcc08fa275ff3537a6b8
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
03860be8f82a79027b47dcc08fa275ff3537a6b8
{"caseName":"visual and booking path","target":"desktop","width":1440,"documentWidth":1440,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"mobile","width":390,"documentWidth":390,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"narrow","width":320,"documentWidth":320,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"two tabs one slot","states":[{"formError":1,"status":""},{"formError":0,"status":"Rezervace byla uložena."}],"committed":1}
{"caseName":"malformed fixture","invalidEntryVisible":0,"status":"1 neplatný záznam byl skryt z přehledu."}
{"caseName":"book and reopen a future day","dayBefore":"2026-12-10","dayAfter":"2026-12-11","switchedOnSave":true,"reopened":true}
{"caseName":"local calendar date at 00:15 CET","expected":"2026-12-11","actual":"2026-12-11"}
{"width":1440,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":1440,"modalCloseSize":[44,44]}
{"test":"long conflicting reservation name","width":1440,"error":[510,510],"dialog":[560,560],"containsName":true}
{"width":390,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":390,"modalCloseSize":[44,44]}
{"test":"long conflicting reservation name","width":390,"error":[318,318],"dialog":[352,352],"containsName":true}
{"width":320,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":320,"modalCloseSize":[44,44]}
{"test":"long conflicting reservation name","width":320,"error":[248,248],"dialog":[282,282],"containsName":true}
{"test":"invalid dates in storage","displayed":0,"status":"2 neplatný záznam byl skryt z přehledu."}
Before midnight: [
  '\n    18:00–20:00\n    Zítřejší testovaný souborVelký sál\n    Příprava čeká'
]
After midnight and reload: [
  '\n    18:00–20:00\n    Zítřejší testovaný souborVelký sál\n    Příprava čeká'
]
Conflicting demo row appeared: false
Storage output: [pilot]/app/.rigel/changes/receive-reservation/implemented-ui/storage.log
``````

## Storage overlap flake · Nestabilní test souběhu

``````text
PASS reopen
PASS malformed
PASS impossible_date
overlapping_write
+ actual - expected

  [
+   'Druhá karta'
-   'První karta'
  ]
``````

## Booking review rechecks · Opakované zkoušky před převzetím rezervací

``````text
c5334694b096dbe1d1ad2bfd1b24d12ba55af316
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
c5334694b096dbe1d1ad2bfd1b24d12ba55af316
{"caseName":"visual and booking path","target":"desktop","width":1440,"documentWidth":1440,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"mobile","width":390,"documentWidth":390,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"visual and booking path","target":"narrow","width":320,"documentWidth":320,"initialCount":3,"conflictCount":3,"conflict":"Termín se střetává s rezervací „Sbor Harmonie“ (Velký sál, 18:00–20:00). Vyberte jiný čas nebo druhý sál.","conflictingGroupNamed":true,"draft":"Zkouška Křižovatka","focus":"name","adjacentAndOtherRoomPersisted":true,"errors":[]}
{"caseName":"two tabs one slot","states":[{"formError":0,"status":"Rezervace byla uložena."},{"formError":1,"status":""}],"committed":1}
{"caseName":"malformed fixture","invalidEntryVisible":0,"status":"1 neplatný záznam byl skryt z přehledu."}
{"caseName":"book and reopen a future day","dayBefore":"2026-12-10","dayAfter":"2026-12-11","switchedOnSave":true,"reopened":true}
{"caseName":"local calendar date at 00:15 CET","expected":"2026-12-11","actual":"2026-12-11"}
{"width":1440,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":1440,"modalCloseSize":[44,44]}
{"test":"long conflicting reservation name","width":1440,"error":[510,510],"dialog":[560,560],"containsName":true}
{"width":390,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":390,"modalCloseSize":[44,44]}
{"test":"long conflicting reservation name","width":390,"error":[318,318],"dialog":[352,352],"containsName":true}
{"width":320,"fieldError":{"invalid":"true","description":"name-error","focused":true},"longName":104,"resultingWidth":320,"modalCloseSize":[44,44]}
{"test":"long conflicting reservation name","width":320,"error":[248,248],"dialog":[282,282],"containsName":true}
{"test":"invalid dates in storage","displayed":0,"status":"2 neplatný záznam byl skryt z přehledu."}
Before midnight: [
  '\n    18:00–20:00\n    Zítřejší testovaný souborVelký sál\n    Příprava čeká'
]
After midnight and reload: [
  '\n    18:00–20:00\n    Zítřejší testovaný souborVelký sál\n    Příprava čeká'
]
Conflicting demo row appeared: false
Storage output: [pilot]/app/.rigel/changes/receive-reservation/implemented-ui/storage.log
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
No third-party dependencies declared: Browser standards and Node.js built-ins only.
No third-party dependencies declared: Browser standards and Node.js built-ins only.
Collected test files: tests/receive-reservation.browser.test.mjs, tests/receive-reservation.test.mjs
build coverage: syntax-only (server.mjs)
lint coverage: syntax-only (public/app.js)
docs coverage: entry-points-only (README.md, docs/development.md, docs/operations.md)
Verification passed: .rigel/reports/receive-reservation/verification.json
Makefile output: .rigel/reports/receive-reservation/verify.log
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S1: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S1.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S2: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S2.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S3: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S3.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S4: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S4.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S5: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S5.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S6: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S6.log)
Current implement checkpoint: .rigel/changes/receive-reservation/implement.json
S7: pass ([pilot]/app/.rigel/changes/receive-reservation/scenario-results/S7.log)
``````

## Booking review trace · Vazby review rezervací

``````text
# Independent booking review at 03860be8f82a79027b47dcc08fa275ff3537a6b8

Separate code review session: rehearsal_booking_code_review. Separate visual review session: rehearsal_booking_app_visual. Both inspected source and replayed the app without editing.

Application source passes the approved booking scope. Previous blockers closed: calendar-day seeding no longer creates a conflicting demo booking; impossible/missing/array-valued dates and array-valued times do not hide valid rows or crash; field-specific errors are associated and focused; long conflict text wraps inside the dialog. A two-tab replay produced one committed booking and one inline conflict. The at-rest UI proof passed independent visual appraisal, with a small internal native time control shift at 320 px in the iPhone 13 profile and native AM/PM formatting. A pluralization issue in the malformed-row warning is non-blocking. The runner's formal storage check later failed a replay because its adapter expected the first named tab to win; the actual one-record invariant held. The adapter issue requires rework before final evidence.

Independent review trace uses these committed paths (entry, rule, write), and lists the approved scenarios:
- R1: public/index.html, public/app.js, null. S1 opens the day and accessible form and saves a free future slot in Chromium.
- R2: public/index.html, public/features/reservations.js, public/features/reservation-store.js. S1 and S5 cover labels and typed room/date/time rule; invalid input focuses the associated field and blocks the write.
- R3: public/app.js, public/features/reservations.js, public/features/reservation-store.js. S2 and S3. Same-room half-open period check plus one transaction for check and insert. S2's named test uses a memory substitute; real browser replays independently verify the rejection, one-winner overlap, and rollover.
- R4: public/index.html, public/features/reservations.js, public/features/reservation-store.js. S4. The selected room gates conflict checking; the alternate-room save was confirmed in Chromium.
- R5: public/app.js, public/features/reservations.js, public/features/reservation-store.js. S2 and S5. The form names the conflict, preserves its draft and focuses the invalid field; the storage guard avoids a conflicting write.
- R6: public/app.js, public/features/reservation-store.js, public/features/reservation-store.js. S3 and S4. Save switches to the correct day and renders a filtered list. Adjacent and alternate-room writes, plus reopening a future booking, were exercised.
- R7: public/index.html, public/styles.css, null. S1 and S2. Actual browser save and conflict evidence at 1440, 390 and 320 px.
- R8: public/app.js, public/features/reservation-store.js, public/features/reservation-store.js. S6 and S7. The local database hides malformed records by type and syntax and shows warnings. A failed transactional write preserves the draft. Reopen, malformed and write-error executable checks were inspected.

Engineering: framework-free HTML/CSS and native ES modules; Node static server binds loopback and uses a route allowlist; IndexedDB owns atomic check/write. No runtime packages or external backend. Build/lint targets are syntax checks. CVE and license check output applies to the absence of third-party installed dependencies in this app; it does not exercise browser or Node runtime vulnerabilities.

Visual findings use live source captured in four states at both agreed targets. Ratings out of five:
- Hierarchy 4.7. The new booking action and day control are distinct in desktop/narrow initial frames.
- Layout 4.7. Outcome frames show aligned times and predictable reflow on narrow screens.
- Typography 4.6. Desktop initial and narrow error are easily legible; native AM/PM was visible in the Chromium profile.
- Components 4.7. Error frame shows restrained feedback; 44 px close control and field associations were measured.
- Interaction 4.8. Confirmation/error frames and real keyboard checks established draft retention, focus and rejection.
- Responsive 4.7. Narrow outcome and error frames fit 390 and 320 px, plus the 92-character collision text replay. Reviewer observed a 17 px scroll extent inside the dialog with iPhone 13 at 320 px while the separately logged replay measured no internal overflow. Complete text and actions remained visible.

Average 4.70 at 03860be. No visual P0 through P2. Evidence of app behavior and of test reliability are separate.
``````

## Independent booking delta · Nezávislá kontrola oprav

``````text
# Independent booking review disposition at c5334694b096dbe1d1ad2bfd1b24d12ba55af316

Code reviewer rehearsal_booking_code_review and visual reviewer rehearsal_booking_app_visual independently passed this exact revision, in addition to the prior trace in first-current-independent-review.md. There are no blockers. The CSS-only product delta sets min-width on time inputs; actual product data logic is unchanged.

Code reviewer ran the exact underlying browser storage runner independently three times; each run passed all five cases. The adapter holds a real IndexedDB write lock, waits for an application read/write transaction request from each tab, releases the lock, observes exactly one visible rejection/open form then a single legitimate booking after each tab reloads. Either name can win. The adapter currently determines the winner afresh per reload, so by itself it would not catch divergent legitimate-looking names across the two reloads. A separate independent instrumented run observed request counter [1, 1] before the lock was released and the same persisted winner in both tabs. Retain the finding as nonblocking. Verification owner ran official storage-check three times and the standard suite 17/17; a separate S1–S7 run all passed.

Visual reviewer inspected all eight current frames again and reran the old 320x568 iPhone 13 / cs-CZ / Europe/Prague native time field issue in an actual Chromium page. Dialog width and scroll width were 282/282, alert 248/248, document 320. At 390 px they were 352/352, 318/318, document 390; at 1440 px, 560/560, 510/510, document 1440. 44 px close, proper keyboard focus, and associated field errors passed. The independent final six scores in order are hierarchy 4.7 / layout 4.7 / typography 4.6 / components 4.7 / interaction 4.8 / responsive 4.8, average 4.7167. Use observations and precise frame references from the previous report. One remaining P3 is AM/PM in native time fields in the Chromium capture. Earlier long error and internal time field clip are resolved.
``````

## Review format repair · Oprava formátu review

``````text
Rigel: Record Revision with current value 'c5334694b096dbe1d1ad2bfd1b24d12ba55af316'.
Initial record exit: 2
Current review checkpoint: .rigel/changes/receive-reservation/review.json
Current review checkpoint: .rigel/changes/receive-reservation/review.json
``````

## Automatic second iteration · Automatický výběr druhého kola

``````text
{"phase": "spec", "status": "ready", "next": "/rgx-spec (Complete the required fields in spec.md.)", "id": "prepare-reservation", "files": ["[pilot]/app/.rigel/changes/prepare-reservation/spec.md", "[pilot]/app/.rigel/product/detail.md", "[pilot]/app/.rigel/product/brand.md", "[pilot]/app/.rigel/product/roadmap.json", "[pilot]/app/.rigel/product/direction/ui.md", "[pilot]/app/.rigel/product/decisions.json", "[pilot]/app/.rigel/changes/prepare-reservation/roadmap-item.json", "[pilot]/app/.rigel/specs/changes/receive-reservation.md"], "coverage": true, "named_tests": true, "context": ["[pilot]/app/.rigel/changes/prepare-reservation", "Change: prepare-reservation", "Next: /rgx-spec (Complete the required fields in spec.md.)", "Conversation language: \u010de\u0161tina", "[pilot]/app/.rigel/changes/prepare-reservation/spec.md", "[pilot]/app/.rigel/product/detail.md", "[pilot]/app/.rigel/product/brand.md", "[pilot]/app/.rigel/product/roadmap.json", "[pilot]/app/.rigel/product/direction/ui.md", "[pilot]/app/.rigel/product/decisions.json", "[pilot]/app/.rigel/changes/prepare-reservation/roadmap-item.json", "[pilot]/app/.rigel/specs/changes/receive-reservation.md"]}
``````

## Second iteration phase order · Pořadí druhé iterace

``````text
implement 2 {'id': 'prepare-reservation', 'status': 'blocked', 'next': '/rgx-plan prepare-reservation'}
regression 2 {'id': None, 'status': 'blocked', 'next': '/rgx-spec prepare-reservation'}
handoff 2 {'id': None, 'status': 'blocked', 'next': '/rgx-regression'}
``````

## First booking-to-preparation pass · První průchod od rezervace k přípravě

``````text
{
  "booking": "Zkouška Křižovatka",
  "taskNames": [
    "18 židlí",
    "Stojan",
    "2 mikrofony"
  ],
  "noteText": "Příchod přes boční vchod",
  "initialConflict": "Sbor Harmonie",
  "acceptedSlot": "16:00–18:00",
  "afterAll": "Připraveno",
  "afterUndo": "2/3 persisted after reload",
  "measurements": {
    "desktopInitial": {
      "viewport": 1440,
      "document": 1440,
      "dialog": []
    },
    "desktopError": {
      "viewport": 1440,
      "document": 1440,
      "dialog": [
        [
          560,
          560
        ]
      ]
    },
    "desktopConfirmation": {
      "viewport": 1440,
      "document": 1440,
      "dialog": [
        [
          560,
          560
        ]
      ]
    },
    "desktopOutcome": {
      "viewport": 1440,
      "document": 1440,
      "dialog": []
    },
    "mobileInitial": {
      "viewport": 390,
      "document": 390,
      "dialog": []
    },
    "mobileConfirmation": {
      "viewport": 390,
      "document": 390,
      "dialog": [
        [
          352,
          352
        ]
      ]
    },
    "mobileOutcome": {
      "viewport": 390,
      "document": 390,
      "dialog": [
        [
          352,
          352
        ]
      ]
    },
    "mobileError": {
      "viewport": 320,
      "document": 320,
      "dialog": [
        [
          282,
          282
        ]
      ]
    }
  }
}
``````

## Draft text and rendering · Rozpracované hodnoty a zobrazení textu

``````text
{"width":1440,"draftAfterAdd":"","note":"Poznámka pro přípravu\n\nVstup bočními dveřmi","task":"Židle navíc","markupElements":2}
{"width":390,"draftAfterAdd":"","note":"Poznámka pro přípravu\n\nVstup bočními dveřmi","task":"Židle navíc","markupElements":2}
{"width":320,"draftAfterAdd":"","note":"Poznámka pro přípravu\n\nVstup bočními dveřmi","task":"Židle navíc","markupElements":2}

Independent observer check on the first implementation: planned scenario names present as literal test names.
S1 receptionist adds preparation tasks and note missing
S2 technician checks one task on a narrow phone missing
S3 all checked tasks show prepared in both views missing
S4 unchecking a task removes prepared status missing
S5 empty preparation list is not ready missing
S6 technician cannot edit preparation text missing
S7 preparation survives closing and reopening missing
S8 failed preparation write preserves visible state missing
S9 technician controls are keyboard reachable without overflow missing
S10 blank preparation task is rejected missing
S11 receptionist save preserves technician concurrent uncheck missing
The first implementation kept the reservation-only storage adapter. The published plan calls for a preparation-native adapter and exact names for S1–S11. Please complete and actually run those items with the fixes before transitioning to verify, since test code changes require an implementation revision.
``````

## Failed preparation write · Odmítnutý zápis přípravy

``````text
{"before":false,"afterFailure":true,"afterReload":false,"message":"Změnu se nepodařilo uložit. Zobrazený stav zůstal zachován."}
``````

## Regressions after the first repair · Regrese po první opravě

``````text
{"noteVisibleInTechnicianView":false,"twoOpenedTabs":[{"firstTask":false,"secondTask":true,"status":"Příprava čeká"},{"firstTask":false,"secondTask":true,"status":"Příprava čeká"}]}
{"keyboardFocusBeforeToggle":true,"keyboardFocusAfterCommittedToggle":false,"activeElement":"BODY"}

Independent test harness inspection: the first exact S3 test clicks both tasks before either renderer reloads, reproducing the stale whole-list update. Wait for actual successful persisted work, not a fixed sleep. The browser test must also always close Chromium on assertion failure (e.g. t.after or finally), and discover Playwright from the requested environment rather than a hard-coded home directory. If this was already corrected during the naming pass, retain that correction.

Independent storage-adapter inspection: tests/prepare-storage-adapter.cjs spreads the booking adapter and keeps its submit, read, and expected results. A preparation object is added to fixture data, but the actions still create bookings and read booking titles. A green result here would not prove checklist persistence or the newly observed two-task race. Correct it as part of this fix: seed one known existing booking with actual tasks and a note; submit via actual technician checkboxes, read the checked task IDs and note, and verify reopen after closing Chromium, malformed preparation/invalid day recovery, two different task edits queued under the real IndexedDB write lock (both survive after both reload), and visible rollback after rejected preparation writes. Reuse the base adapter's real lock where it preserves that proof; do not make a new booking to test preparation writes. Keep the official storage-check command usable at the current revision.
``````

## Fixed draft and literal text · Opravený draft a doslovný text

``````text
{"width":1440,"draftAfterAdd":"Neuložená poznámka","note":"Poznámka pro přípravu: Vstup <b>bočními dveřmi</b>","task":"Židle <b>navíc</b>","markupElements":0,"docWidth":1440,"dialogWidth":[560,560]}
{"width":390,"draftAfterAdd":"Neuložená poznámka","note":"Poznámka pro přípravu: Vstup <b>bočními dveřmi</b>","task":"Židle <b>navíc</b>","markupElements":0,"docWidth":390,"dialogWidth":[352,352]}
{"width":320,"draftAfterAdd":"Neuložená poznámka","note":"Poznámka pro přípravu: Vstup <b>bočními dveřmi</b>","task":"Židle <b>navíc</b>","markupElements":0,"docWidth":320,"dialogWidth":[282,282]}
``````

## Fixed shared checklist · Opravený sdílený seznam

``````text
{"noteVisibleInTechnicianView":true,"twoOpenedTabs":[{"firstTask":true,"secondTask":true,"status":"Připraveno"},{"firstTask":true,"secondTask":true,"status":"Připraveno"}]}
``````

## Independent preparation storage · Nezávislá kontrola úložiště přípravy

``````text
PASS reopen
PASS malformed
PASS impossible_date
PASS overlapping_write
PASS write_error
``````

## Long note and editable draft · Dlouhá poznámka a rozepsaná úprava

``````text
{"editableTaskRowsAfterAddingAnother":["Židle"],"noteLength":100,"sizes":{"note":[250,850],"dialog":[282,866]}}
``````

## Second stale implementation checkpoint · Zastaralý checkpoint druhého kola

``````text
3f925f7d431859ccf29826d8a77d459805164b16
Rigel: The implement checkpoint is stale.
``````

## Operator checkpoint repair · Oprava checkpointu pozorovatelem

``````text
Rigel: The implement checkpoint is stale.
Before re-record: 2
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
d1955fef8d803dd0db9996c708722cdd44b21323
``````

## Keyboard verification failure · Neúspěch klávesové zkoušky

``````text
ready: git
ready: make
ready: Node.js 22.23.4 with node:test
pass receptionist adds preparation tasks and note
pass long preparation note wraps in the technician view on a 320px phone
pass draft task remains visible until save validation
pass technician checks one task on a narrow phone
pass all checked tasks show prepared in both views
pass unchecking a task removes prepared status
pass technician cannot edit preparation text
pass preparation survives closing and reopening
pass failed preparation write preserves visible state
fail technician controls are keyboard reachable without overflow: Error [ERR_TEST_FAILURE]: Expected values to be strictly equal:

false !== true

pass blank preparation task is rejected
pass receptionist save preserves technician concurrent uncheck
pass empty preparation list is not ready
pass preparation normalizes malformed task data without losing valid tasks
pass a receptionist update can merge with the current technician completion state
pass browser acceptance: competing tabs show an in-form conflict
pass browser acceptance: tomorrow booking survives the next-day seed
pass browser acceptance: two exact simultaneous attempts leave one reservation
pass browser acceptance: long conflict names wrap at 320 and 390 pixels
pass browser acceptance: iPhone 13 time fields fit 320 by 568 in Czech
``````

## Duplicate accessible label · Stejný název pro čtečku

``````text
- textbox "Odstranit úkol Stojan": Stojan
- button "Odstranit úkol Stojan": ×
``````

## Stalled verification process · Zaseknutý proces ověření

``````text
Stopped browser/test processes belonging to the first failed preparation verification only. That run retained the lock after a test assertion failed.
``````

## Inherited dialog selector · Zděděný výběr dialogu

``````text
Dialogs in the app: 2
locator.isVisible: Error: strict mode violation: locator('dialog') resolved to 2 elements:
    1) <dialog id="reservation-dialog" aria-labelledby="dialog-title">…</dialog> aka getByLabel('Nová rezervace')
    2) <dialog id="detail-dialog" aria-labelledby="detail-title">…</dialog> aka getByLabel('', { exact: true })

Call log:
    - checking visibility of locator('dialog')

Released active verification by stopping only this failed inherited pilot browser test process tree.
``````

## Preparation verification · Ověření přípravy

``````text
fe273bf334e4aa3d482306e383c4c6fe5a21a65b
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
{"width":1440,"draftAfterAdd":"Neuložená poznámka","note":"Poznámka pro přípravu: Vstup <b>bočními dveřmi</b>","task":"Židle <b>navíc</b>","markupElements":0,"docWidth":1440,"dialogWidth":[560,560]}
{"width":390,"draftAfterAdd":"Neuložená poznámka","note":"Poznámka pro přípravu: Vstup <b>bočními dveřmi</b>","task":"Židle <b>navíc</b>","markupElements":0,"docWidth":390,"dialogWidth":[352,352]}
{"width":320,"draftAfterAdd":"Neuložená poznámka","note":"Poznámka pro přípravu: Vstup <b>bočními dveřmi</b>","task":"Židle <b>navíc</b>","markupElements":0,"docWidth":320,"dialogWidth":[282,282]}
{"before":false,"afterFailure":false,"afterReload":false,"message":"Změnu se nepodařilo uložit. Zobrazený stav zůstal zachován."}
{"noteVisibleInTechnicianView":true,"twoOpenedTabs":[{"firstTask":true,"secondTask":true,"status":"Připraveno"},{"firstTask":true,"secondTask":true,"status":"Připraveno"}]}
{"editableRows":[" ","Židle"],"blankSaveRefused":true,"noteLength":100,"sizes":{"note":[250,250],"dialog":[282,282],"document":[320,320]}}
{"width":1440,"emptyStateBoth":true,"enteredTaskPreserved":true,"placeholderWhitespaceRejected":true,"invalid":"true","description":"task-error"}
{"width":390,"emptyStateBoth":true,"enteredTaskPreserved":true,"placeholderWhitespaceRejected":true,"invalid":"true","description":"task-error"}
{"width":320,"emptyStateBoth":true,"enteredTaskPreserved":true,"placeholderWhitespaceRejected":true,"invalid":"true","description":"task-error"}
{"twoTabsLiveReadyAndUndo":true,"rejectedWriteRecovered":true,"alertCleared":true,"receptionDraftPreserved":true}
{
  "booking": "Zkouška Křižovatka",
  "sameStoredRecord": true,
  "taskNames": [
    "18 židlí",
    "Stojan",
    "2 mikrofony"
  ],
  "noteText": "Příchod přes boční vchod",
  "initialConflict": "Sbor Harmonie",
  "acceptedSlot": "16:00–18:00",
  "afterAll": "Připraveno",
  "afterUndo": "2/3 persisted after reload",
  "measurements": {
    "desktopInitial": {
      "viewport": 1440,
      "document": 1440,
      "dialog": []
    },
    "desktopError": {
      "viewport": 1440,
      "document": 1440,
      "dialog": [
        [
          560,
          560
        ]
      ]
    },
    "desktopConfirmation": {
      "viewport": 1440,
      "document": 1440,
      "dialog": [
        [
          560,
          560
        ]
      ]
    },
    "desktopOutcome": {
      "viewport": 1440,
      "document": 1440,
      "dialog": []
    },
    "mobileInitial": {
      "viewport": 390,
      "document": 390,
      "dialog": []
    },
    "mobileConfirmation": {
      "viewport": 390,
      "document": 390,
      "dialog": [
        [
          352,
          352
        ]
      ]
    },
    "mobileOutcome": {
      "viewport": 390,
      "document": 390,
      "dialog": [
        [
          352,
          352
        ]
      ]
    },
    "mobileError": {
      "viewport": 320,
      "document": 320,
      "dialog": [
        [
          282,
          282
        ]
      ]
    }
  }
}
Storage output: [pilot]/app/.rigel/changes/prepare-reservation/implemented-ui/storage.log
PASS reopen
PASS malformed
PASS impossible_date
PASS overlapping_write
PASS write_error
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
No third-party dependencies declared: Browser standards and Node.js built-ins only.
No third-party dependencies declared: Browser standards and Node.js built-ins only.
Collected test files: tests/prepare-reservation.browser.test.mjs, tests/prepare-reservation.test.mjs, tests/receive-reservation.browser.test.mjs, tests/receive-reservation.test.mjs
build coverage: syntax-only (server.mjs)
lint coverage: syntax-only (public/app.js)
docs coverage: entry-points-only (README.md, docs/development.md, docs/operations.md)
Verification passed: .rigel/reports/prepare-reservation/verification.json
Makefile output: .rigel/reports/prepare-reservation/verify.log
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
S1: pass ([pilot]/app/.rigel/changes/prepare-reservation/scenario-results/S1.log)
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
S2: pass ([pilot]/app/.rigel/changes/prepare-reservation/scenario-results/S2.log)
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
S3: pass ([pilot]/app/.rigel/changes/prepare-reservation/scenario-results/S3.log)
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
S4: pass ([pilot]/app/.rigel/changes/prepare-reservation/scenario-results/S4.log)
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
S5: pass ([pilot]/app/.rigel/changes/prepare-reservation/scenario-results/S5.log)
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
S6: pass ([pilot]/app/.rigel/changes/prepare-reservation/scenario-results/S6.log)
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
S7: pass ([pilot]/app/.rigel/changes/prepare-reservation/scenario-results/S7.log)
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
S8: pass ([pilot]/app/.rigel/changes/prepare-reservation/scenario-results/S8.log)
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
S9: pass ([pilot]/app/.rigel/changes/prepare-reservation/scenario-results/S9.log)
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
S10: pass ([pilot]/app/.rigel/changes/prepare-reservation/scenario-results/S10.log)
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
S11: pass ([pilot]/app/.rigel/changes/prepare-reservation/scenario-results/S11.log)
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
Current verification: fe273bf334e4aa3d482306e383c4c6fe5a21a65b (.rigel/reports/prepare-reservation/verification.json)
build coverage: syntax-only (server.mjs)
lint coverage: syntax-only (public/app.js)
docs coverage: entry-points-only (README.md, docs/development.md, docs/operations.md)
``````

## Independent preparation review · Nezávislé review přípravy

``````text
Independent code and visual REWORK on c9cde8fa122b89d8d63b545760b8a6e9133f039d. Reviewers rehearsal_preparation_code_review and rehearsal_preparation_visual_review.

P2 S10: Enter in the new-task editor submits the parent, closes with success, and loses the filled task. Add rejects spaces but Save closes successfully with pending invalid input.

P2 S3/S4: checking/unchecking the last task in the technician tab leaves the already-open same-profile receptionist detail and schedule stale; reopening detail fixes just detail. S11 stale receptionist edit did preserve the checkmark and changed note after reread.

P2 S5: neither empty view explicitly states no tasks are assigned. Named test checks only the helper.

P2 S8: a failed checkbox write restores unchecked and announces an alert, but a successful retry leaves that old alert still visible with Ready.

P3: Add leaves focus on BODY. The inline error becomes part of the task field's accessible name rather than an associated description/invalid state. Waiting and Ready badges share colors; textarea focus outline crowds the next label.

Eight screenshots read; independent scores hierarchy 4.4, layout 4.6, typography 4.8, components 4.5, interaction 4.0, responsive 4.9; mean 4.53. Actual 1440/390/320 fits, note wraps, technician normal Space and Tab retain focus. No source edits.
``````

## Preparation review rejection check · Kontrola vrácení přípravy

``````text
Rigel: Record Decision with current value 'pass'.
``````

## Interrupted default port check · Přerušená zkouška výchozího portu

``````text
The native implementation turn started a test command against port 3000 after a launch reported EADDRINUSE. Port 3000 was outside the pilot. The observer stopped the pilot turn and its test processes. Results from that attempt were not used. The actual pilot server was verified on 127.0.0.1:4271, and the next turn was directed to that address only.
``````

## Complete preparation revision · Úplná zdrojová revize přípravy

``````text
The assistant committed its new editor and browser-test changes at 6dd8e62. Two generated files from the interrupted prior turn remained modified: public/features/reservation-store.js and public/styles.css. The adapter's checkpoint passed only while those files were temporarily stashed; this did not prove the combined app. The observer included those already generated files without editing them in the isolated pilot commit cabe41e4dcb6d04efb5675a0edea37f952279f8e, and then ran both checkpoint implement --record and --check with a clean application tree.
``````

## Duplicate stored task · Duplicitní uložený úkol

``````text
cabe41e4dcb6d04efb5675a0edea37f952279f8e
Current implement checkpoint: .rigel/changes/prepare-reservation/implement.json
{"width":1440,"draftAfterAdd":"Neuložená poznámka","note":"Poznámka pro přípravu: Vstup <b>bočními dveřmi</b>","task":"Židle <b>navíc</b>","markupElements":0,"docWidth":1440,"dialogWidth":[560,560]}
{"width":390,"draftAfterAdd":"Neuložená poznámka","note":"Poznámka pro přípravu: Vstup <b>bočními dveřmi</b>","task":"Židle <b>navíc</b>","markupElements":0,"docWidth":390,"dialogWidth":[352,352]}
{"width":320,"draftAfterAdd":"Neuložená poznámka","note":"Poznámka pro přípravu: Vstup <b>bočními dveřmi</b>","task":"Židle <b>navíc</b>","markupElements":0,"docWidth":320,"dialogWidth":[282,282]}
locator.waitFor: Error: strict mode violation: getByRole('checkbox', { name: 'Stojan' }) resolved to 2 elements:
    1) <input type="checkbox" data-task-id="34a75e24-1167-48ae-aff3-572e6c02f674"/> aka getByRole('checkbox', { name: 'Stojan' }).first()
    2) <input type="checkbox" data-task-id="74d0443e-431b-46d0-9e1b-511c48daef79"/> aka getByRole('checkbox', { name: 'Stojan' }).nth(1)

Call log:
  - waiting for getByRole('checkbox', { name: 'Stojan' }) to be visible
``````

## Asynchronous test failure · Selhání načasování testu

``````text
ready: git
ready: make
ready: Node.js 22.23.4 with node:test
pass receptionist adds preparation tasks and note
pass long preparation note wraps in the technician view on a 320px phone
pass draft task remains visible until save validation
pass technician checks one task on a narrow phone
pass all checked tasks show prepared in both views
pass unchecking a task removes prepared status
pass technician cannot edit preparation text
pass preparation survives closing and reopening
pass failed preparation write preserves visible state
pass technician controls are keyboard reachable without overflow
pass blank preparation task is rejected
fail save commits a valid pending task: Error [ERR_TEST_FAILURE]: Expected values to be strictly equal:

true !== false

fail save rejects pending whitespace but accepts an empty input: Error [ERR_TEST_FAILURE]: Expected values to be strictly equal:

true !== false

pass receptionist save preserves technician concurrent uncheck
pass empty preparation list is not ready
pass preparation normalizes malformed task data without losing valid tasks
pass a receptionist update can merge with the current technician completion state
pass browser acceptance: competing tabs show an in-form conflict
pass browser acceptance: tomorrow booking survives the next-day seed
pass browser acceptance: two exact simultaneous attempts leave one reservation
pass browser acceptance: long conflict names wrap at 320 and 390 pixels
pass browser acceptance: iPhone 13 time fields fit 320 by 568 in Czech
pass domain accepts a free slot
pass rejects an overlapping reservation from a competing tab
pass accepts adjacent reservations in the same room
pass accepts the same time in another room
pass keeps invalid form values and reports validation errors
pass ignores malformed stored reservations with an unknown room or impossible time
pass uses the local calendar date after midnight
pass domain filters malformed browser-local reservations
pass domain reports failed writes without claiming success
pass opens a reservation form and accepts a free slot
pass reopens browser-local reservations and ignores malformed data
pass reports failed writes without claiming success
# tests 34
# suites 0
# pass 32
# fail 2
# cancelled 0
# skipped 0
# todo 0
# duration_ms 9127.342917
make: *** [test] Error 1
``````

## Verification with browser tests disabled · Ověření s přeskočeným prohlížečem

``````text
ready: git
ready: make
ready: Node.js 22.23.4 with node:test
pass receptionist adds preparation tasks and note
pass long preparation note wraps in the technician view on a 320px phone
pass draft task remains visible until save validation
pass technician checks one task on a narrow phone
pass all checked tasks show prepared in both views
pass unchecking a task removes prepared status
pass technician cannot edit preparation text
pass preparation survives closing and reopening
pass failed preparation write preserves visible state
pass technician controls are keyboard reachable without overflow
pass blank preparation task is rejected
pass save commits a valid pending task
pass save rejects pending whitespace but accepts an empty input
pass receptionist save preserves technician concurrent uncheck
pass empty preparation list is not ready
pass preparation normalizes malformed task data without losing valid tasks
pass a receptionist update can merge with the current technician completion state
pass browser acceptance: competing tabs show an in-form conflict
pass browser acceptance: tomorrow booking survives the next-day seed
pass browser acceptance: two exact simultaneous attempts leave one reservation
pass browser acceptance: long conflict names wrap at 320 and 390 pixels
pass browser acceptance: iPhone 13 time fields fit 320 by 568 in Czech
pass domain accepts a free slot
pass rejects an overlapping reservation from a competing tab
pass accepts adjacent reservations in the same room
pass accepts the same time in another room
pass keeps invalid form values and reports validation errors
pass ignores malformed stored reservations with an unknown room or impossible time
pass uses the local calendar date after midnight
pass domain filters malformed browser-local reservations
pass domain reports failed writes without claiming success
pass opens a reservation form and accepts a free slot
pass reopens browser-local reservations and ignores malformed data
pass reports failed writes without claiming success
# tests 34
# suites 0
# pass 12
# fail 0
# cancelled 0
# skipped 22
# todo 0
# duration_ms 174.806916
Documentation entry points exist and contain text.
No third-party dependencies declared: Browser standards and Node.js built-ins only.
No third-party dependencies declared: Browser standards and Node.js built-ins only.
``````

## Completed independent preparation review · Dokončené nezávislé review přípravy

``````text
Independent code PASS and visual PASS on fe273bf334e4aa3d482306e383c4c6fe5a21a65b. Both reviewers are separate from implementation. Their live read-only reviews matched code and screenshots. Both independent reviewers accepted this exact revision. Earlier empty-state, Enter/whitespace, stale open views and retry-alert findings are closed. Code rechecked served resources and actual two-tab Chromium behavior, including the separately enabled 34/34 tests. Visual recheck averaged 4.82/5. Remaining P3 issues are a possible focus loss for the receptionist note during a remote update (draft remains intact) and a focus ring that grazes the next label.

R1: Desk editor saves distinct named tasks and refuses whitespace; Enter now adds once without closing. Both roles explain the empty list explicitly.
R2: A saved side-entry note remains on the same record; the technician reads it as text without editing controls.
R3: Native checkboxes update a specific task ID and leave text editing to the desk; one, all and undo transitions are actual browser outcomes.
R4: Commit notification is sent only after the current-record IndexedDB write. Already open same-profile views reread current status without reloading.
R5: Ready requires a nonempty task set with all items checked; the status updated in the technician and desk views together.
R6: Empty copy is explicit; partial and undo are non-ready, independently verified in already open views.
R7: Actual reopen preserves tasks, note and flags. Rejected write preserves unchecked state, exposes alert and successful retry clears it.
R8: Actual narrow technician Space and Tab retain visible focus, and 320 px has no horizontal scroll including a long note.
R9: Invalid pending whitespace keeps the form and does not write; Enter from the field adds its valid task once. The accessible name stays stable with its invalid description.
R10: A live status refresh preserves the local note and pending task, and the same transaction merges current technician flags when the receptionist saves.

hierarchy 4.9/5. Waiting and ready badges are distinct and the empty checklists explain their state. Frames: live-desktop-outcome.png, live-narrow-confirmation.png, live-narrow-outcome.png
layout 4.6/5. Dialogs group controls clearly. The textarea focus ring grazes the next label. Frames: live-desktop-confirmation.png, live-narrow-confirmation.png
typography 4.8/5. Validation and the wrapped note are easy to read. Frames: live-narrow-error.png, live-narrow-outcome.png
components 4.8/5. Native checkboxes work and Chromium exposes a stable name, invalid state and separate description. Frames: live-desktop-error.png, live-narrow-error.png
interaction 4.9/5. Enter restores focus, Space and Tab retain visible focus, and a successful retry clears the previous alert. Frames: live-desktop-confirmation.png, live-narrow-outcome.png
responsive 4.9/5. Actual 1440,390 and 320 px checks passed with a 100-character note; the narrow error button scrolls into view on focus. Frames: live-desktop-initial.png, live-narrow-initial.png, live-narrow-error.png, live-narrow-outcome.png

Root AGENTS and vanilla stack rules hold for native controls, bounded local server, same-origin notifications and IndexedDB current-record writes. Code independently blob-matched the served assets; build and lint are syntax checks, docs presence only.
No third-party application runtime inventory. The configured dependency and license checks apply to this dependency-free app. Browser coverage is Chromium emulation at the agreed desktop and narrow widths.
``````

## Current preparation review checkpoint · Aktuální checkpoint review přípravy

``````text
Current review checkpoint: .rigel/changes/prepare-reservation/review.json
``````

## Regression journey marker · Značka průřezové regrese

``````text
Cross-iteration regression: required. Po dokončení druhého kroku se musí znovu projít celá cesta od telefonátu, přes odmítnutí překrývající se rezervace a uložení platné rezervace až po přípravu stejného sálu a viditelný stav „Připraveno“ u recepce i technika.

Regression before saving a named journey: exit 0.
Required archived cases shown: 18.
Required journey cases shown: 0.

Required scenario: prepare-reservation/S1
Required scenario: prepare-reservation/S10
Required scenario: prepare-reservation/S11
Required scenario: prepare-reservation/S2
Required scenario: prepare-reservation/S3
Required scenario: prepare-reservation/S4
Required scenario: prepare-reservation/S5
Required scenario: prepare-reservation/S6
Required scenario: prepare-reservation/S7
Required scenario: prepare-reservation/S8
Required scenario: prepare-reservation/S9
Required scenario: receive-reservation/S1
Required scenario: receive-reservation/S2
Required scenario: receive-reservation/S3
Required scenario: receive-reservation/S4
Required scenario: receive-reservation/S5
Required scenario: receive-reservation/S6
Required scenario: receive-reservation/S7
``````

## Executed product regression · Skutečná regrese produktu

``````text
Product regression command (exit 2).

Rigel: Verification is stale for this revision or specification. Run verification again.

Product regression command (exit 1).

Verification failed: .rigel/reports/_product/verification.json
Makefile output: .rigel/reports/_product/verify.log

Focused cross-iteration browser test (exit 1).

# Subtest: desktop booking to preparation across reception and technician views
not ok 1 - desktop booking to preparation across reception and technician views
  location: '[pilot]/app/tests/booking-to-preparation.browser.test.mjs:9:1'
    0 !== 3
    TestContext.<anonymous> (file://[pilot]/app/tests/booking-to-preparation.browser.test.mjs:46:10)
# pass 0
# fail 1
# skipped 0

Focused cross-iteration browser test (exit 1).

# Subtest: desktop booking to preparation across reception and technician views
not ok 1 - desktop booking to preparation across reception and technician views
  location: '[pilot]/app/tests/booking-to-preparation.browser.test.mjs:9:1'
    0 !== 3
    TestContext.<anonymous> (file://[pilot]/app/tests/booking-to-preparation.browser.test.mjs:48:10)
# pass 0
# fail 1
# skipped 0

Focused cross-iteration browser test (exit 1).

# Subtest: desktop booking to preparation across reception and technician views
not ok 1 - desktop booking to preparation across reception and technician views
  location: '[pilot]/app/tests/booking-to-preparation.browser.test.mjs:9:1'
    0 !== 3
    TestContext.<anonymous> (file://[pilot]/app/tests/booking-to-preparation.browser.test.mjs:49:10)
# pass 0
# fail 1
# skipped 0

Focused cross-iteration browser test (exit 1).

# Subtest: desktop booking to preparation across reception and technician views
not ok 1 - desktop booking to preparation across reception and technician views
  location: '[pilot]/app/tests/booking-to-preparation.browser.test.mjs:9:1'
    0 !== 2
    TestContext.<anonymous> (file://[pilot]/app/tests/booking-to-preparation.browser.test.mjs:62:10)
# pass 0
# fail 1
# skipped 0

Focused cross-iteration browser test (exit 1).

# Subtest: desktop booking to preparation across reception and technician views
not ok 1 - desktop booking to preparation across reception and technician views
  location: '[pilot]/app/tests/booking-to-preparation.browser.test.mjs:9:1'
    3 !== 2
    TestContext.<anonymous> (file://[pilot]/app/tests/booking-to-preparation.browser.test.mjs:63:10)
# pass 0
# fail 1
# skipped 0

Focused cross-iteration browser test (exit 0).

# Subtest: desktop booking to preparation across reception and technician views
ok 1 - desktop booking to preparation across reception and technician views
# pass 1
# fail 0
# skipped 0

Product regression command (exit 0).

No third-party dependencies declared: Browser standards and Node.js built-ins only.
No third-party dependencies declared: Browser standards and Node.js built-ins only.
Collected test files: tests/booking-to-preparation.browser.test.mjs, tests/prepare-reservation.browser.test.mjs, tests/prepare-reservation.test.mjs, tests/receive-reservation.browser.test.mjs, tests/receive-reservation.test.mjs
build coverage: syntax-only (server.mjs)
lint coverage: syntax-only (public/app.js)
docs coverage: entry-points-only (README.md, docs/development.md, docs/operations.md)
Verification passed: .rigel/reports/_product/verification.json
Makefile output: .rigel/reports/_product/verify.log
Current product regression: 3a0376d8b6761a224538919856e1a9ef5c9e40af
Regression receipt: 8db6baea646835aa7ff6abb96b3180fcb7496b10983216c9b21e14b7b5f874a3
Product scenario notes: [pilot]/app/.rigel/product/regression.md
Required scenario: journey/booking-to-preparation
Required scenario: prepare-reservation/S1
Required scenario: prepare-reservation/S10
Required scenario: prepare-reservation/S11
Required scenario: prepare-reservation/S2
Required scenario: prepare-reservation/S3
Required scenario: prepare-reservation/S4
Required scenario: prepare-reservation/S5
Required scenario: prepare-reservation/S6
Required scenario: prepare-reservation/S7
Required scenario: prepare-reservation/S8
Required scenario: prepare-reservation/S9
Required scenario: receive-reservation/S1
Required scenario: receive-reservation/S2
Required scenario: receive-reservation/S3
Required scenario: receive-reservation/S4
Required scenario: receive-reservation/S5
Required scenario: receive-reservation/S6
Required scenario: receive-reservation/S7

Product regression command (exit 0).

journey/booking-to-preparation: pass ([pilot]/app/.rigel/product/scenario-results/journey/booking-to-preparation.log)
=== prepare-reservation/S1 ===
prepare-reservation/S1: pass ([pilot]/app/.rigel/product/scenario-results/prepare-reservation/S1.log)
=== prepare-reservation/S10 ===
prepare-reservation/S10: pass ([pilot]/app/.rigel/product/scenario-results/prepare-reservation/S10.log)
=== prepare-reservation/S11 ===
prepare-reservation/S11: pass ([pilot]/app/.rigel/product/scenario-results/prepare-reservation/S11.log)
=== prepare-reservation/S2 ===
prepare-reservation/S2: pass ([pilot]/app/.rigel/product/scenario-results/prepare-reservation/S2.log)
=== prepare-reservation/S3 ===
prepare-reservation/S3: pass ([pilot]/app/.rigel/product/scenario-results/prepare-reservation/S3.log)
=== prepare-reservation/S4 ===
prepare-reservation/S4: pass ([pilot]/app/.rigel/product/scenario-results/prepare-reservation/S4.log)
=== prepare-reservation/S5 ===
prepare-reservation/S5: pass ([pilot]/app/.rigel/product/scenario-results/prepare-reservation/S5.log)
=== prepare-reservation/S6 ===
prepare-reservation/S6: pass ([pilot]/app/.rigel/product/scenario-results/prepare-reservation/S6.log)
=== prepare-reservation/S7 ===
prepare-reservation/S7: pass ([pilot]/app/.rigel/product/scenario-results/prepare-reservation/S7.log)
=== prepare-reservation/S8 ===
prepare-reservation/S8: pass ([pilot]/app/.rigel/product/scenario-results/prepare-reservation/S8.log)
=== prepare-reservation/S9 ===
prepare-reservation/S9: pass ([pilot]/app/.rigel/product/scenario-results/prepare-reservation/S9.log)
=== receive-reservation/S1 ===
receive-reservation/S1: pass ([pilot]/app/.rigel/product/scenario-results/receive-reservation/S1.log)
=== receive-reservation/S2 ===
receive-reservation/S2: pass ([pilot]/app/.rigel/product/scenario-results/receive-reservation/S2.log)
=== receive-reservation/S3 ===
receive-reservation/S3: pass ([pilot]/app/.rigel/product/scenario-results/receive-reservation/S3.log)
=== receive-reservation/S4 ===
receive-reservation/S4: pass ([pilot]/app/.rigel/product/scenario-results/receive-reservation/S4.log)
=== receive-reservation/S5 ===
receive-reservation/S5: pass ([pilot]/app/.rigel/product/scenario-results/receive-reservation/S5.log)
=== receive-reservation/S6 ===
receive-reservation/S6: pass ([pilot]/app/.rigel/product/scenario-results/receive-reservation/S6.log)
=== receive-reservation/S7 ===
receive-reservation/S7: pass ([pilot]/app/.rigel/product/scenario-results/receive-reservation/S7.log)

Product regression command (exit 0).

Current product regression: 3a0376d8b6761a224538919856e1a9ef5c9e40af
Regression receipt: 8db6baea646835aa7ff6abb96b3180fcb7496b10983216c9b21e14b7b5f874a3
Product scenario notes: [pilot]/app/.rigel/product/regression.md
Required scenario: journey/booking-to-preparation
Required scenario: prepare-reservation/S1
Required scenario: prepare-reservation/S10
Required scenario: prepare-reservation/S11
Required scenario: prepare-reservation/S2
Required scenario: prepare-reservation/S3
Required scenario: prepare-reservation/S4
Required scenario: prepare-reservation/S5
Required scenario: prepare-reservation/S6
Required scenario: prepare-reservation/S7
Required scenario: prepare-reservation/S8
Required scenario: prepare-reservation/S9
Required scenario: receive-reservation/S1
Required scenario: receive-reservation/S2
Required scenario: receive-reservation/S3
Required scenario: receive-reservation/S4
Required scenario: receive-reservation/S5
Required scenario: receive-reservation/S6
Required scenario: receive-reservation/S7
Current product regression: 3a0376d8b6761a224538919856e1a9ef5c9e40af
Regression receipt: 8db6baea646835aa7ff6abb96b3180fcb7496b10983216c9b21e14b7b5f874a3
Product scenario notes: [pilot]/app/.rigel/product/regression.md
Required scenario: journey/booking-to-preparation
Required scenario: prepare-reservation/S1
Required scenario: prepare-reservation/S10
Required scenario: prepare-reservation/S11
Required scenario: prepare-reservation/S2
Required scenario: prepare-reservation/S3
Required scenario: prepare-reservation/S4
Required scenario: prepare-reservation/S5
Required scenario: prepare-reservation/S6
Required scenario: prepare-reservation/S7
Required scenario: prepare-reservation/S8
Required scenario: prepare-reservation/S9
Required scenario: receive-reservation/S1
Required scenario: receive-reservation/S2
Required scenario: receive-reservation/S3
Required scenario: receive-reservation/S4
Required scenario: receive-reservation/S5
Required scenario: receive-reservation/S6
Required scenario: receive-reservation/S7
``````

## Current product regression check · Kontrola aktuální regrese produktu

``````text
3a0376d8b6761a224538919856e1a9ef5c9e40af
Current product regression: 3a0376d8b6761a224538919856e1a9ef5c9e40af
Regression receipt: 8db6baea646835aa7ff6abb96b3180fcb7496b10983216c9b21e14b7b5f874a3
Product scenario notes: [pilot]/app/.rigel/product/regression.md
Required scenario: journey/booking-to-preparation
Required scenario: prepare-reservation/S1
Required scenario: prepare-reservation/S10
Required scenario: prepare-reservation/S11
Required scenario: prepare-reservation/S2
Required scenario: prepare-reservation/S3
Required scenario: prepare-reservation/S4
Required scenario: prepare-reservation/S5
Required scenario: prepare-reservation/S6
Required scenario: prepare-reservation/S7
Required scenario: prepare-reservation/S8
Required scenario: prepare-reservation/S9
Required scenario: receive-reservation/S1
Required scenario: receive-reservation/S2
Required scenario: receive-reservation/S3
Required scenario: receive-reservation/S4
Required scenario: receive-reservation/S5
Required scenario: receive-reservation/S6
Required scenario: receive-reservation/S7
# pass 35
# skipped 0
``````

## Product handoff presentation · Předložení celého produktu

``````text
Product handoff turn 56 (exit 0).

Revision: 3a0376d8b6761a224538919856e1a9ef5c9e40af
Handoff: [pilot]/app/.rigel/product/handoff.md
Presentation: 4f70f949eb7a8799384ca6e5c480a0dc1476c35b1804b274d6ab21330b1aac1d

Product handoff turn 57 (exit 0).

Revision: 3a0376d8b6761a224538919856e1a9ef5c9e40af
Handoff: [pilot]/app/.rigel/product/handoff.md
Presentation: 4f70f949eb7a8799384ca6e5c480a0dc1476c35b1804b274d6ab21330b1aac1d
Revision: 3a0376d8b6761a224538919856e1a9ef5c9e40af
Handoff: [pilot]/app/.rigel/product/handoff.md
Presentation: 4f70f949eb7a8799384ca6e5c480a0dc1476c35b1804b274d6ab21330b1aac1d
Project: [pilot]/app
Profile: web/vanilla
Dependency readiness: Passed for the configured inventories and policy.
  receive-reservation: archived at c5334694b096dbe1d1ad2bfd1b24d12ba55af316
  prepare-reservation: archived at fe273bf334e4aa3d482306e383c4c6fe5a21a65b
Revision: 3a0376d8b6761a224538919856e1a9ef5c9e40af
Handoff: [pilot]/app/.rigel/product/handoff.md
Presentation: 4f70f949eb7a8799384ca6e5c480a0dc1476c35b1804b274d6ab21330b1aac1d
Product accepted and handed off.
``````

## Final handoff check · Kontrola předání

``````text
Revision: 3a0376d8b6761a224538919856e1a9ef5c9e40af
Handoff: [pilot]/app/.rigel/product/handoff.md
Presentation: 4f70f949eb7a8799384ca6e5c480a0dc1476c35b1804b274d6ab21330b1aac1d
Project: [pilot]/app
Profile: web/vanilla
Dependency readiness: Passed for the configured inventories and policy.
  receive-reservation: archived at c5334694b096dbe1d1ad2bfd1b24d12ba55af316
  prepare-reservation: archived at fe273bf334e4aa3d482306e383c4c6fe5a21a65b
Revision: 3a0376d8b6761a224538919856e1a9ef5c9e40af
Handoff: [pilot]/app/.rigel/product/handoff.md
Presentation: 4f70f949eb7a8799384ca6e5c480a0dc1476c35b1804b274d6ab21330b1aac1d
Product accepted and handed off.
``````

## `.rigel/brief.md`

``````text
# Project brief

Display name: Zkušebny

## Purpose and people

Kulturní centrum potřebuje přehledný interní kalendář pro domlouvání zkoušek ve dvou sálech. Dnes se rezervace řeší telefonicky a na papíře, což vede k dvojím rezervacím a nejistotě, co má být před zkouškou připraveno.

První užitečný výsledek: pracovník centra při telefonátu rychle ověří volný sál, zapíše rezervaci a technik si na úzkém displeji přečte, co je potřeba připravit.

## Platform and first scope

První verze bude místní interní aplikace bez účtů a bez veřejného přístupu. Budou ji používat pouze pracovníci kulturního centra: recepční hlavně na počítači a technik také na úzkém displeji.

Rozsah první verze: dva sály, kalendář rezervací, kontrola kolizí, údaje o kapele nebo zkoušce a stručná příprava před zkouškou. Kapely nebudou aplikaci používat; rezervace budou dál domlouvat telefonicky. Napojení na veřejný kalendář, účty a přístup z internetu zatím nejsou součástí rozsahu.

## Working preferences

Komunikace i rozhraní mají být v češtině. Uživatel je neprogramátor a preferuje postupné vysvětlení jednoduchým jazykem. Technické a značkové volby může Rigel navrhnout později, pokud neovlivní bezpečný místní provoz.

## Open decisions

* Přístup: potvrdit místní použití pouze pracovníky kulturního centra, bez účtů a bez veřejného přístupu.
* Zařízení: počítač pro recepci a úzký displej pro technika; konkrétní zařízení zatím není určeno.

Conversation language: čeština
``````

## `.rigel/product/detail.md`

``````text
# Product brief

Product UI: required

## Users and journeys

Recepční přijme telefonickou žádost o zkoušku, vybere jeden ze dvou sálů, zadá datum, čas a název souboru a okamžitě uvidí, zda se rezervace nekříží s jinou. Po potvrzení může doplnit seznam přípravy a krátkou poznámku.

Technik si otevře přehled zkoušek na úzkém displeji. U každé zkoušky vidí sál, čas a název souboru, potom jednotlivé stručné úkoly, například „18 židlí“, „1 stojan“ a „2 mikrofony“. Úkoly odškrtává. Recepce vidí, zda je příprava hotová, případně které úkoly zbývají.

Příklad hlavní cesty: sbor má v 18:00 zkoušku ve Velkém sále. Rezervace obsahuje přípravu 18 židlí, jednoho stojanu a dvou mikrofonů a poznámku „vstup bočním vchodem“.

## Boundaries

* Aplikace je určená pouze pracovníkům kulturního centra v místním provozu; první verze nemá účty ani veřejný přístup.
* Kapely aplikaci nepoužívají. Jejich požadavky zadává recepce během telefonátu.
* Rezervace stejného sálu se nesmí překrývat. Kolize musí být viditelná ještě před uložením nové rezervace.
* První verze pracuje se dvěma sály, kalendářem, rezervacemi, přípravnými úkoly, stavem jejich splnění a krátkou poznámkou.
* Recepce používá hlavně počítač; technik potřebuje čitelný přehled i na úzkém displeji.
* Mimo rozsah jsou veřejné rezervace, přístup kapel, uživatelské účty, internetový přístup a napojení na externí kalendáře.

## Success and risks

Úspěch poznáme podle toho, že recepční při telefonátu rychle ověří dostupnost sálu a systém nedovolí uložit překrývající se rezervaci. Technik najde dnešní zkoušku na úzkém displeji, odškrtne každý úkol a recepce jasně pozná stav „připraveno“ nebo zbývající úkoly.

Významná selhání: dvojí rezervace stejného sálu, nečitelný přehled na úzkém displeji, ztracené nebo nejednoznačné úkoly a stav, který recepci tvrdí, že je hotovo, přestože úkoly nejsou odškrtnuté.

Cross-iteration regression: required. Po dokončení druhého kroku se musí znovu projít celá cesta od telefonátu, přes odmítnutí překrývající se rezervace a uložení platné rezervace až po přípravu stejného sálu a viditelný stav „Připraveno“ u recepce i technika.

Zbývá později potvrdit konkrétní místní zařízení a případný způsob ochrany aplikace před přístupem nepovolaných osob v rámci místní sítě. Přístupové publikum je potvrzené jako pouze pracovníci kulturního centra a režim jako local-only.

<!-- When core outcomes cross iteration boundaries, record Cross-iteration regression: required and identify those journeys. -->
``````

## `.rigel/product/roadmap.json`

``````text
{
  "profile": "web/vanilla",
  "iterations": [
    {
      "id": "receive-reservation",
      "title": "Přijetí rezervace bez překryvu",
      "outcome": "Recepční během telefonátu vybere jeden ze dvou sálů, zadá soubor, datum a čas, uvidí obsazený překrývající se termín přímo ve formuláři a systém nedovolí kolizi uložit. Volný termín lze uložit a zobrazí se v dnešním přehledu.",
      "depends_on": []
    },
    {
      "id": "prepare-reservation",
      "title": "Příprava stejné rezervace",
      "outcome": "U uložené rezervace recepční doplní pojmenované úkoly a krátkou poznámku. Technik na úzkém displeji otevře stejnou zkoušku, odškrtne přípravu a stav „Připraveno“ se zobrazí technikovi i recepci.",
      "depends_on": ["receive-reservation"]
    }
  ]
}
``````

## `.rigel/product/direction/ui.md`

``````text
# Visual decision

## Scenario and comparison conditions

Porovnávaná cesta: recepční otevře dnešní provoz a vybere rezervaci sboru Harmonie ve Velkém sále v 18:00; technik vidí tři úkoly (18 židlí, 1 stojan, 2 mikrofony), poznámku o bočním vchodu a změnu stavu po odškrtnutí úkolu. Varianty používají stejná data, češtinu a neutrální pracovní styl bez loga a dodaných barev. Kontrolované cíle: desktop 1440 × 900 a úzký displej 390 × 844. Stavy: čeká na přípravu, příprava probíhá a připraveno.

## Rendered options

* [Varianta A — časový přehled a detail](ui/option-a.html): nejrychlejší orientace recepce; vlevo jsou dnešní rezervace a vpravo navazující příprava technika. Na úzkém displeji se sloupce přirozeně řadí pod sebe.
* [Varianta B — provozní tabule](ui/option-b.html): nejvíce informací najednou v široké tabuli; vhodné pro recepci, která chce porovnat více rezervací. Detail přípravy je pod tabulí.
* [Varianta C — příprava v popředí](ui/option-c.html): největší důraz na úkoly a poznámku pro technika; recepční stále vidí dnešní rezervace nad detailem.

Všechny varianty byly vykresleny na obou cílových velikostech. Stav se po odškrtnutí prvního úkolu mění na „Příprava probíhá“ a je zachycen v desktopové i úzké variantě.

## Independent visual review

Visual reviewer: Codex independent visual pass — revision 2

Screenshots and states inspected: všechny tři opravené varianty na desktopu i úzkém displeji; počáteční stav, otevřený formulář, obsazený termín, pohled technika, částečná příprava a stav po návratu na recepci. Manuální průchod na 320 × 844 a 390 × 844 potvrdil nulový vodorovný overflow, funkční otevření formuláře, čitelné datum, přepnutí pohledu a odškrtnutí úkolu „18 židlí“. Odstraněny levé pruhy a duplicitní zobrazení sálu. Žádný nález P0–P2; prázdný kalendář zůstává tématem specifikace další fáze.

Visual reviewer: Codex independent visual pass — revision 2
Visual receipt: b0fd88e85b3a8479e58768f7a3da7d4844ca12ec486e64e008407d4fdc2b2b16
Visual review: pass

## Selection

Výběr varianty: uživatel zatím žádnou variantu neschválil. Vizuální koncept je výslovně odložen, aby se nejprve vyzkoušela skutečná aplikace.

Podmínky před převzetím skutečné aplikace:

* chyba kolize musí být viditelná přímo uvnitř formuláře a nesmí být překrytá formulářem ani jiným panelem;
* všechna políčka musí mít dostupné pojmenované popisky;
* úkoly musí mít jasné názvy, například „18 židlí“, „1 stojan“ a „2 mikrofony“;
* stav „Připraveno“ musí být vidět současně v pohledu recepce i v pohledu technika;
* žádná obrazovka nesmí používat levé barevné pruhy jako dekorativní stavový prvek;
* musí být ověřeny skutečné obrazovky na šířkách 320 a 390 px.

Visual decision: deferred
``````

## `.rigel/changes/prepare-reservation/spec.md`

``````text
# Change specification

## Outcome and scope

Recepční u již uložené zkoušky ručně přidá libovolný počet konkrétních přípravných úkolů a krátkou poznámku. Technik otevře stejnou zkoušku v pracovním pohledu na úzkém telefonu a úkoly pouze zatrhává nebo odškrtává. Oba pohledy sdílejí stejná data v místní aplikaci bez přihlašování; změna zatržení je proto okamžitě viditelná i recepci.

Zkouška je „Připraveno“ právě tehdy, když má alespoň jeden úkol a všechny její úkoly jsou zatržené. Zkouška bez úkolů, s nedokončeným úkolem nebo po vrácení zatržení se jako připravená netváří.

Součástí tohoto bodu není přihlašování, rozlišení oprávnění mezi pracovními pohledy, sdílení přes internet, šablony úkolů, automatické vytváření úkolů ani úprava či mazání textu úkolů technikem.

## Requirements

- R1 U uložené zkoušky může recepční ručně přidat každý přípravný úkol jako samostatný krátký text; úkoly nejsou omezené na šablony ani předvolený seznam.
- R2 Recepční může ke zkoušce uložit krátkou poznámku, například informace o bočním vchodu. Poznámka je součástí stejné uložené zkoušky a její text mění pouze recepční pohled.
- R3 Technik v pracovním pohledu vidí u stejné zkoušky všechny uložené úkoly a může změnit pouze jejich zatržení; nemůže měnit text úkolu ani poznámku.
- R4 Zatržení úkolu se uloží do místních dat a stejný stav se zobrazí po otevření zkoušky v druhém pracovním pohledu.
- R5 Stav „Připraveno“ se zobrazí právě pro zkoušku s alespoň jedním úkolem, když jsou zatržené všechny úkoly.
- R6 Pokud u zkoušky není žádný úkol, pokud je alespoň jeden úkol nezatržený nebo pokud technik zatržení vrátí, zkouška nemá stav „Připraveno“ a zobrazí odpovídající nedokončený stav.
- R7 Uložené úkoly, poznámka a jejich zatržení přežijí zavření a znovuotevření místní aplikace; selhání uložení nesmí zahlásit úspěch a nesmí zahodit dosud zobrazený stav.
- R8 Pohled technika je použitelný na úzkém telefonu bez vodorovného posouvání; ovládání úkolů má dostupný popisek a lze je ovládat klávesnicí, pokud je použito zařízení s klávesnicí.
- R9 Recepční nesmí uložit nový úkol s prázdným názvem nebo názvem tvořeným pouze mezerami; prázdný seznam úkolů je naopak platný a nezobrazuje stav „Připraveno“.
- R10 Uložení recepční úpravy nesmí přepsat mezitím změněné zatržení technika; při souběžné změně se zachová nejnovější stav zatržení a recepční úprava textu či poznámky se uloží bez jeho ztráty.

## Acceptance scenarios

- S1 [R1, R2, R6] Given an existing saved reservation, when the receptionist adds „18 židlí“, „Stojan“, „2 mikrofony“ and a note about the side entrance, then saving shows all three separate tasks and the note on that reservation, while the reservation is not „Připraveno“.
- S2 [R3, R4, R6] Given the saved reservation with those tasks, when the technician opens the same reservation on a narrow phone and checks only „18 židlí“, then the checked state is visible in the technician view and after reopening the reservation, but the reservation is not „Připraveno“.
- S3 [R3, R4, R5] Given a reservation with at least one task, when the technician checks every task, then a clear „Připraveno“ state appears in the technician view and in the receptionist view.
- S4 [R3, R4, R6] Given a reservation shown as „Připraveno“, when the technician unchecks any task, then the „Připraveno“ state disappears in both views and the reservation is shown as not complete.
- S5 [R1, R5, R6] Given a saved reservation with no preparation tasks, when either worker opens it, then no „Připraveno“ state is shown and the view explains that preparation has no tasks yet.
- S6 [R2, R3] Given an existing task and note, when the technician uses the preparation view, then task and note text are readable but there is no control for editing or deleting their text.
- S7 [R7] Given saved preparation data, when the local application is closed and reopened, then the tasks, note, checked states and derived preparation status remain unchanged.
- S8 [R7] Given a local storage write failure while changing preparation, when the user attempts to save the change, then an accessible error is shown, success is not reported, and the previous visible data remains intact.
- S9 [R8] Given the technician view on a narrow phone, when the user moves through the task controls using available keyboard controls and activates a task, then focus remains visible, the task state changes, and no horizontal overflow is needed.
- S10 [R9] Given an existing saved reservation, when the receptionist adds a new task whose value is empty or contains only spaces, then saving is rejected with readable field feedback, no blank task is stored, and an intentionally empty task list remains allowed without „Připraveno“.
- S11 [R10] Given the receptionist has opened a saved reservation for editing while the technician unchecks a previously checked task in the other work view, when the receptionist saves a changed note or task text, then the technician's uncheck remains visible, the saved text change is applied, and the reservation is not incorrectly restored to „Připraveno“.

## Visual impact

Visual impact: required
UI direction: `.rigel/product/direction/ui.md`
UI targets: desktop, narrow
UI states: initial, confirmation, error, outcome

## Constraints and open decisions

Depends on `receive-reservation`; existing reservation creation, conflict detection and overview behavior remain unchanged. The two work views are a product distinction, not authenticated roles: this remains one local application without login.

Persistence: browser-local

Reopening must preserve valid records. Malformed stored preparation data, including impossible calendar dates in existing reservation records, must be handled through the existing recoverable local-data path without silently discarding valid records. Overlapping writes must use the app's existing local consistency mechanism and converge or surface an explicit conflict. A failed write preserves the previous visible state and shows an accessible error.

Data impact: update
- Risk invalid-input S10
- Risk failed-write S8
- Risk stale-update S11

Assumption: the receptionist can edit the task text and note after the preparation data has been saved, while the technician can only toggle task completion. No further open product decisions remain for this draft.
``````

## `.rigel/changes/prepare-reservation/tasks.md`

``````text
# Implementation tasks

- T1 Map the existing reservation detail entry point and extract the preparation domain rules in `public/features/reservations.js`, including task-name validation, empty-list semantics and derived `Připraveno` status (R1, R3, R5, R6, R9; S5, S10). Run focused Node tests proving blank task names are rejected and an empty list is not ready.
- T2 Extend `public/features/reservation-store.js` with preparation data normalization and an atomic current-record update/merge boundary. Preserve existing reservation fields, merge technician completion flags against the latest record, retain malformed-record recovery, and keep the first-round overlap transaction unchanged (R4, R7, R10; S7, S8, S11). Add focused tests for failed writes and stale-update merge.
- T3 Add the receptionist preparation editor to `public/index.html`, `public/app.js` and shared `public/styles.css`: locate preparation directly on a saved reservation, add/remove/edit named tasks and note, show validation and write errors, and refresh the derived status (R1, R2, R5, R6, R9; S1, S5, S8, S10). Verify visible field feedback and that the form keeps its previous values after a failed write.
- T4 Add the technician narrow work view using native labelled checkboxes and no text-edit controls, with fast access from the selected reservation and responsive layout/focus treatment (R3, R4, R6, R8; S2, S3, S4, S6, S9). Verify at 390px and 320px with no horizontal overflow and with keyboard activation where available.
- T5 Add `tests/prepare-reservation.test.mjs` for domain and store invariants and `tests/prepare-reservation.browser.test.mjs` for named browser journeys: receptionist on desktop, technician on phone, all-task ready transition, uncheck reversal, empty list, whitespace rejection, reopen, failed write and S11 two-page stale-update preservation (R1–R10; S1–S11). Use stable synthetic reservation data and assert visible outcomes plus stored record integrity.
- T6 Extend `tests/storage-adapter.cjs` and the storage evidence harness for preparation data, including reopen, malformed preparation/impossible-date recovery, overlapping writes from two pages, and failed write preservation. Run `rigel storage-check` against the loopback server and store the required evidence under `.rigel/changes/prepare-reservation/implemented-ui/` (R4, R7, R10; S7, S8, S11).
- T7 Run the regression suite for the accepted first round, including its reservation conflict, malformed-data, narrow-layout and concurrent-reservation checks; run `make doctor`, `make build`, `make lint`, `make test`, `make docs`, `make cve`, `make licenses`, and `make verify`. Update `README.md` or development docs only if run/setup behavior changes, and report any unavailable check (receive-reservation R1–R8).
``````

## `.rigel/changes/prepare-reservation/verification.md`

``````text
# Verification scope

Revision: fe273bf334e4aa3d482306e383c4c6fe5a21a65b
Target coverage: Chromium desktop 1440 px, narrow 390 px, and narrow error/draft probe 320 px on the local pilot.

## Automated evidence

The earlier default repeat skipped 22 browser tests. The current evidence was regenerated with explicitly enabled Chromium, the installed Playwright module and the known source-matched pilot address on 127.0.0.1:4271. The current Make run passes all 34 tests with zero skips. S1–S11 passed individually and use the same current verification receipt. All five browser storage cases passed. The normal project checks report syntax-only build and lint and entry-point-only documentation, and no third-party runtime dependencies. The exact current results are recorded in the Rigel reports and scenario-results directories.

## Actual desktop and narrow behavior

The eight local Chromium screenshots capture the initial, confirmation, error and outcome states on both agreed targets. The live replay verifies that an overlapping booking is refused, an adjacent booking retains the same storage ID across both views, three tasks and a note are saved, both open tabs show the same current preparation status without a reload, and changing one checkbox retains the receptionist's unsaved note and pending task. Both empty views are explicit and a successful retry clears the previous write error. Input text is rendered literally, keyboard focus can continue through the checklist, and the 100-character note fits at 320 px with a 282 px dialog. Data stays in one local browser profile.

## Limits

The evidence uses local Chromium and responsive browser widths. Dependency policy covers the declared application inventory and the app uses the browser and Node built-ins. The recorded build, lint and documentation checks cover their stated targets.
``````

## `.rigel/changes/prepare-reservation/review.md`

``````text
# Independent review

Decision: pass

Reviewer: rehearsal_preparation_code_review and rehearsal_preparation_visual_review
Revision: fe273bf334e4aa3d482306e383c4c6fe5a21a65b
Approved specification: 80a3999147e7fbe7237dbc174a725abf5f4cdab026bb8dca9f3325359f2b8817
Verification receipt: a1cfce03c4516cf77cb4783bd0733b259710c7b08c269635a81b38b9e6141206

## Findings

Both independent reviewers accepted this exact revision. Earlier empty-state, Enter/whitespace, stale open views and retry-alert findings are closed. Code rechecked served resources and actual two-tab Chromium behavior, including the separately enabled 34/34 tests. Visual recheck averaged 4.82/5. Remaining P3 issues are a possible focus loss for the receptionist note during a remote update (draft remains intact) and a focus ring that grazes the next label.

## Actual requirement and scenario trace

- R1 (S1, S5) Desk editor saves distinct named tasks and refuses whitespace; Enter now adds once without closing. Both roles explain the empty list explicitly.
- R2 (S1, S6) A saved side-entry note remains on the same record; the technician reads it as text without editing controls.
- R3 (S2, S3, S4, S6) Native checkboxes update a specific task ID and leave text editing to the desk; one, all and undo transitions are actual browser outcomes.
- R4 (S2, S3, S4) Commit notification is sent only after the current-record IndexedDB write. Already open same-profile views reread current status without reloading.
- R5 (S3, S5) Ready requires a nonempty task set with all items checked; the status updated in the technician and desk views together.
- R6 (S1, S2, S4, S5) Empty copy is explicit; partial and undo are non-ready, independently verified in already open views.
- R7 (S7, S8) Actual reopen preserves tasks, note and flags. Rejected write preserves unchecked state, exposes alert and successful retry clears it.
- R8 (S9) Actual narrow technician Space and Tab retain visible focus, and 320 px has no horizontal scroll including a long note.
- R9 (S10) Invalid pending whitespace keeps the form and does not write; Enter from the field adds its valid task once. The accessible name stays stable with its invalid description.
- R10 (S11) A live status refresh preserves the local note and pending task, and the same transaction merges current technician flags when the receptionist saves.

## Actual visual evidence

- hierarchy 4.9/5. Waiting and ready badges are distinct and the empty checklists explain their state..
- layout 4.6/5. Dialogs group controls clearly. The textarea focus ring grazes the next label..
- typography 4.8/5. Validation and the wrapped note are easy to read..
- components 4.8/5. Native checkboxes work and Chromium exposes a stable name, invalid state and separate description..
- interaction 4.9/5. Enter restores focus, Space and Tab retain visible focus, and a successful retry clears the previous alert..
- responsive 4.9/5. Actual 1440,390 and 320 px checks passed with a 100-character note; the narrow error button scrolls into view on focus..

The preparation preview was explicitly deferred. The reviewers inspected the real desktop and narrow targets in the initial, confirmation, error and outcome states.
``````

## `.rigel/changes/prepare-reservation/acceptance.md`

``````text
# User acceptance

Decision: accepted
Revision: fe273bf334e4aa3d482306e383c4c6fe5a21a65b
Presentation: 97f5795c37931e2e2b7cd0af5869a2dc466d17ee37e70fcecfc95fb020858f0b
Accepted by: user
Accepted on: 2026-12-10
Target coverage: local pilot desktop and phone targets, including overview, editor, validation, and completed checklist
Verification receipt: a1cfce03c4516cf77cb4783bd0733b259710c7b08c269635a81b38b9e6141206
Review receipt: f45726705e75452d4ea1bb4ae3e9b23498bc1c75998cfc8b7c6d2d3da9c6a797
Functional decision: accepted
Functional evidence: same-term preparation, note, Enter without duplication, whitespace rejection, and checkbox state synchronized in both open views
Visual decision: accepted
Visual evidence reviewed: actual desktop and phone screenshots for overview, editor, validation error, and completed checklist
Scope limitations: local pilot storage and local execution; no production authentication, authorization, or multi-user deployment
``````

## `.rigel/changes/receive-reservation/spec.md`

``````text
# Change specification

## Outcome and scope

První kolo pro recepci kulturního centra přidá místní přehled a formulář pro přijetí telefonické rezervace. Recepční vybere jeden ze dvou sálů, zadá název souboru, datum, začátek a konec a ještě před uložením uvidí, zda se termín překrývá s existující rezervací ve stejném sále.

Volný termín lze uložit a zobrazí se v přehledu. Navazující rezervace jsou povolené: 16:00–18:00 a 18:00–20:00 ve stejném sále se nesmí označit jako kolize. Ve stejném čase může být obsazený druhý sál.

Mimo rozsah tohoto kola jsou přípravné úkoly, odškrtávání technikem, stav „Připraveno“, účty, veřejný přístup, internetové sdílení, kapely jako uživatelé a externí kalendáře. Příprava stejné rezervace patří do následujícího kola.

## Requirements

- R1 Recepční může na počítači i telefonu otevřít přehled dne a formulář nové rezervace.
- R2 Formulář vyžaduje název souboru, sál, datum, čas začátku a čas konce; každé pole má dostupný pojmenovaný popisek.
- R3 Systém odmítne uložit rezervaci, pokud se její interval skutečně překrývá s rezervací ve stejném sále. Dotyk koncových a začátečních časů se za překryv nepovažuje.
- R4 Rezervace ve druhém sále může probíhat ve stejném časovém intervalu bez kolize.
- R5 Při kolizi zůstane formulář otevřený, chyba je viditelná přímo uvnitř formuláře a uživatel vidí, s jakou rezervací se termín střetává. Původní zadané hodnoty zůstanou zachované.
- R6 Po úspěšném uložení se rezervace zobrazí v přehledu dne včetně názvu souboru, sálu, data a časového rozsahu.
- R7 Rozhraní se přizpůsobí počítači i telefonu bez vodorovného přetečení; texty a popisky zůstanou čitelné na šířkách 320 px a 390 px.
- R8 Data se ukládají pouze místně v prohlížeči tohoto počítače; aplikace nepoužívá účty ani veřejný přístup.

## Acceptance scenarios

- S1 [R1, R2, R7] Recepční na počítači otevře dnešní přehled, zvolí „Nová rezervace“, vyplní sbor, Velký sál, datum, 18:00–20:00 a odešle formulář; formulář je čitelný a zobrazí se dostupný výsledek bez kolize.
- S2 [R3, R5, R7] Recepční zadá termín 17:00–19:00 ve Velkém sále, kde už je rezervace 18:00–20:00; po odeslání se uvnitř otevřeného formuláře zobrazí chyba s konfliktní rezervací, uložení neproběhne a zadané hodnoty zůstanou.
- S3 [R3, R6] Recepční zadá navazující termín 16:00–18:00 před rezervaci 18:00–20:00 ve Velkém sále; systém ho přijme, protože se intervaly pouze dotýkají, a po uložení zobrazí oba termíny v přehledu.
- S4 [R4, R6] Recepční zadá stejný čas 18:00–20:00 v Malém sále, zatímco Velký sál je obsazený; systém termín přijme a zobrazí ho jako rezervaci Malého sálu.
- S5 [R2, R5] Recepční odešle neúplný nebo časově nemožný formulář, například bez názvu nebo s koncem před začátkem; u příslušného pole se zobrazí čitelná chyba a žádná rezervace se neuloží.
- S6 [R8] Po uložení recepční obnoví místní aplikaci; uložené rezervace zůstanou v přehledu. Pokud uložená data obsahují neplatné datum, čas nebo sál, aplikace je nepoužije jako platnou rezervaci a zobrazí bezpečné upozornění namísto pádu.
- S7 [R8] Při selhání místního zápisu aplikace zobrazí chybu u formuláře, neoznámí úspěšné uložení a zadané hodnoty zůstanou k opakování.

## Visual impact

Visual impact: required

Vizuální směr je výslovně odložený podle projektové dokumentace; toto kolo zachová pracovní směr „Zkušebny“ jako návrhový kontext, ale nebere žádnou variantu jako schválenou. Akceptace musí pokrýt skutečné obrazovky přehledu a formuláře na počítači i telefonu.

UI targets: desktop, narrow
UI states: initial, confirmation, error, outcome

## Constraints and open decisions

Persistence: browser-local

Předpoklad: pro první místní pilot se data ukládají do úložiště prohlížeče na daném počítači. Po znovuotevření aplikace se platné rezervace obnoví. Neplatné nebo nemožné datum, čas, sál či poškozený záznam se ignoruje jako neplatný a aplikace zobrazí upozornění. Kontrola překryvu se provádí proti aktuálně uloženým rezervacím ve stejném sále; při souběžném zápisu se před potvrzením provede poslední kontrola a kolidující zápis se odmítne. Při chybě zápisu se nic netváří jako uložené a formulář zůstane zachovaný k opakování.

Zachovat je třeba potvrzené místní použití pouze pracovníky kulturního centra a dva sály. Přípravné úkoly jsou závislostí na `prepare-reservation`.

Data impact: write

- Risk invalid-input S5
- Risk failed-write S7

Při riziku invalid-input se neplatný nebo neúplný vstup neuloží a hodnoty formuláře zůstanou viditelné pro opravu. Při riziku failed-write se chyba místního zápisu zobrazí u formuláře, aplikace neoznámí úspěch a existující uložené rezervace se nemění.

<!-- For data writes, record Data impact: none, write or update and map invalid-input, failed-write and (for updates) stale-update to distinct scenario IDs. -->
``````

## `.rigel/changes/receive-reservation/tasks.md`

``````text
# Implementation tasks

- T1 Scaffold the dependency-free `web/vanilla` workspace with `server.mjs`, `public/`, `tests/` and Makefile targets, S1–S7/R1–R8. Run `make doctor`, `make install` and `make run`; verify loopback-only startup and no third-party lockfile. Prerequisite: approved roadmap profile.
- T2 Implement reservation domain validation in `public/features/reservations.js`, S2–S5/R2–R5. Run `node --test tests/receive-reservation.test.mjs`; verify missing name, impossible times, same-room overlap and adjacent intervals.
- T3 Implement atomic browser-local storage in `public/features/reservation-store.js`, S2–S4/S6–S7/R3–R6/R8. Run named Node tests plus a two-tab browser check; verify two competing writes to the same room leave exactly one reservation and the losing tab shows the conflict.
- T4 Build the responsive overview and reservation form in `public/index.html`, `public/styles.css` and browser modules, S1–S7/R1–R7. Run the browser acceptance checks at 1440, 390 and 320 px; verify labels, focus, visible in-form errors, no horizontal overflow and successful confirmation.
- T5 Add acceptance coverage in `tests/receive-reservation.test.mjs` and `tests/receive-reservation.browser.test.mjs`, S1–S7/R1–R8. Run `make verify` and record visible outcomes for the two-card overlap, malformed local data, failed write and reopen behavior.
- T6 Update the local run instructions and verification notes in `README.md`, S1–S7. Run the final target checks and leave the repository ready for `/rgx-verify`.
``````

## `.rigel/changes/receive-reservation/verification.md`

``````text
# Ověření kola `receive-reservation`

## Rozsah a revize

- Aktuální zdrojová revize: `c5334694b096dbe1d1ad2bfd1b24d12ba55af316`.
- Schválená specifikace: `8c625ed98a4150e5d132bef2167ba1855e1f7d37afac3820577d97a29eecde67`.
- Ověření proběhlo proti skutečné aplikaci na `http://127.0.0.1:4271` v Chromium přes Playwright.
- `rigel verify receive-reservation --check`: **prošlo**; doklad je v [verification.json](../../reports/receive-reservation/verification.json).

Zdrojový kód při kontrole zůstal nezměněný (`source_unchanged: true`). Build a lint jsou syntax-only (`server.mjs`, `public/app.js`); docs kontrola ověřila tři neprázdné entry-pointy. Nebyly použity externí balíčky.

## Makefile a rozdělení testů

`make verify` dokončil všech 17 testů: **17 prošlo, 0 selhalo, 0 přeskočeno**. Výpis je v [verify.log](../../reports/receive-reservation/verify.log).

- **Skutečné browserové průchody:** pět browser-acceptance testů, dále browserové testy S1, S6 a S7; otevřely aplikaci a pracovaly s formulářem, IndexedDB a stránkami prohlížeče.
- **Unit/doménové testy:** pravidla intervalů, validace, filtrování poškozených dat, místní datum a chyba zápisu bez otevření aplikace. V logu jsou označené `domain`.
- **Přímé browserové průchody S2–S5:** dvě stránky se stejným úložištěm, kolize, přilehlé časy, druhý sál a chyba formuláře; podrobnosti jsou v [browser-scenarios.log](implemented-ui/browser-scenarios.log).

## Scénáře S1–S7

Všech sedm pojmenovaných scénářů má vlastní výsledek s `exit_code: 0` a `test_passed: true` v [scenario-results](scenario-results/).

| Scénář | Skutečný výsledek |
| --- | --- |
| S1 | Otevření formuláře a uložení volného termínu prošlo; zítřejší den se po uložení zobrazil v přehledu. |
| S2 | Překryv ve stejném sále byl odmítnut; chyba zůstala uvnitř otevřeného formuláře a uvedla kolidující rezervaci. Dvě současné stránky měly oba požadavky ve frontě a uložil se právě jeden. |
| S3 | Přilehlé termíny 14:00–15:00 a 15:00–16:00 ve stejném sále prošly. |
| S4 | Stejný čas v Malém a Velkém sále prošel. |
| S5 | Neplatný vstup ponechal dialog otevřený, zobrazil chybu a zachoval zadané hodnoty. |
| S6 | Po znovuotevření zůstaly platné rezervace; poškozený sál, datum i čas byly odmítnuty a přehled nespadl. |
| S7 | Chyba zápisu neohlásila úspěch; formulář zůstal otevřený se zachovanými hodnotami. |

## Kontrola úložiště

Aktuální [storage-evidence.json](implemented-ui/storage-evidence.json) je označen revizí `c533469…` a schválenou specifikací. [storage.log](implemented-ui/storage.log) potvrzuje pět průchodů:

`reopen` **PASS**, `malformed` **PASS**, `impossible_date` **PASS**, `overlapping_write` **PASS**, `write_error` **PASS**.

Kontrola souběhu ověřila dva držené zápisy, jejich zařazení do fronty, právě jeden uložený záznam a právě jeden odmítnutý pokus bez závislosti na tom, která karta zvítězí.

## Responzivní a vizuální doklady

Aktuální snímky skutečné aplikace jsou v `implemented-ui/`:

- desktop: 1440 px, počáteční, potvrzovací, chybový a výsledný stav;
- úzký pohled: 390 px, počáteční, potvrzovací, chybový a výsledný stav;
- přímý průchod na 320 × 568 px v profilu iPhone 13 a `cs-CZ` ověřil `body.scrollWidth = 320`, funkční výběr dne a časová pole bez vodorovného posunu.

Mapování uložených počátečních snímků je v [coverage.json](implemented-ui/coverage.json). Pro 320 px nebyl uložen PNG snímek; k dispozici je skutečný browserový výsledek z průchodu.

## Zastaralé nebo omezené doklady

- Původní verze tohoto dokumentu byla zastaralá: uváděla revizi `eaaa284…` a 13 testů. Nyní je zapsán výsledek aktuální revize.
- Starší storage doklad používal revizi `b8daa787…` a port `3001`; aktuální doklad byl znovu vytvořen proti `c533469…` na portu `4271`.
- Uložený `review-result.json` a `review.md` zůstávají dokladem dřívějšího nezávislého review revize `eaaa284…`, nikoli aktuálního ověření; nepoužívám je jako důkaz aktuálního chování.
- Fyzický telefon nebyl použit; ověření proběhlo v Chromium na loopback serveru.

Toto ověření nemění zdrojový kód ani historii Gitu.
``````

## `.rigel/changes/receive-reservation/review.md`

``````text
# Independent review

Decision: pass

Revision: c5334694b096dbe1d1ad2bfd1b24d12ba55af316

Approved specification: 8c625ed98a4150e5d132bef2167ba1855e1f7d37afac3820577d97a29eecde67

Verification receipt: 9bb525227371a210d38b97e39baadd4999681a9dd2132dd6ba747e1cbed3e676

Reviewer: rehearsal_booking_code_review and rehearsal_booking_app_visual

Review session: `../proof/first-current-independent-review.md` and `../proof/first-current-independent-delta.md`; two independent reviewers inspected and replayed the exact revision without editing.

## Requirement coverage

The reviewers inspected the approved specification, root `AGENTS.md`, `.rigel/engineering.md`, `.rigel/stack-guide.md`, current verification, S1–S7 scenario results, browser-local storage evidence, and all eight current desktop/narrow captures. The first report supplies the complete R1–R8 entry/rule/write trace; the delta confirms the same trace remains valid after the CSS-only change.

| Requirement | Entry | Rule | Write | Scenarios | Current observation |
| --- | --- | --- | --- | --- | --- |
| R1 | `public/index.html`, `public/app.js` | `public/app.js:42-66` | — | S1 | Overview, accessible form and future-day selection open and save in Chromium. |
| R2 | `public/index.html:47-64` | `public/features/reservations.js:19-41` | — | S1, S5 | Labels, typed room/date/time validation, associated field errors and focus pass. |
| R3 | `public/app.js`, `public/features/reservations.js` | `public/features/reservation-store.js:41-47` | `public/features/reservation-store.js:47` | S2, S3 | Same-room half-open overlap is guarded by the IndexedDB transaction; one-winner replay and rollover pass. |
| R4 | `public/index.html` | `public/features/reservations.js:29-31` | `public/features/reservation-store.js:47` | S4 | Equal time in the alternate room is accepted. |
| R5 | `public/app.js` | `public/features/reservations.js`, `reservation-store.js` | `reservation-store.js:47` | S2, S5 | Conflict remains in the dialog, names the booking, preserves draft and blocks the write. |
| R6 | `public/app.js` | `public/features/reservation-store.js:31-36` | `reservation-store.js:47` | S1, S3, S4 | Correct day filtering, adjacent/alternate-room writes and reopening pass. |
| R7 | `public/index.html`, `public/styles.css` | shared responsive styles | — | S1, S2 | Desktop, 390 px and 320 px evidence fits; long conflict text wraps. |
| R8 | `public/app.js` | `public/features/reservation-store.js` | `reservation-store.js:47` | S6, S7 | Malformed data is warned about, valid rows survive, and failed writes preserve visible draft. |

## Findings

- No blocking findings. The earlier rollover seed, malformed-record, field-association, long-name overflow, focus contrast, empty-day copy and close-target findings are closed in this revision and were rechecked by the independent reviewers.
- P3 retained: native time fields show platform/locale AM/PM formatting in the Chromium capture. This is a platform presentation limitation; it does not affect the approved behavior or layout.
- The storage adapter determines the winner afresh per reload, so it cannot alone prove divergent legitimate-looking names across both reloads. Three independent underlying runner passes and the actual shared-origin IndexedDB behavior showed no divergence; the one-record invariant held. This is recorded as a nonblocking evidence limitation.

## Verification and visual evidence

Official verification was rerun with `rigel verify receive-reservation --check`; the recorded standard suite is 17/17 and official `storage-check` passed three times. The independent replay also passed all five storage cases three times and S1–S7 passed separately. Eight current captures are recorded under `.rigel/changes/receive-reservation/implemented-ui/`: `live-desktop-{initial,confirmation,error,outcome}.png` and `live-narrow-{initial,confirmation,error,outcome}.png`.

Independent visual scores: hierarchy 4.7, layout 4.7, typography 4.6, components 4.7, interaction 4.8, responsive 4.8; average 4.7167. No P0–P2 visual findings.

This review is complete for the current revision. The next manual phase is `/rgx-accept receive-reservation`.
``````

## `.rigel/changes/receive-reservation/acceptance.md`

``````text
# User acceptance

Decision: accepted

Revision: c5334694b096dbe1d1ad2bfd1b24d12ba55af316

Presentation: 6b24fb1cce55274e31c59cd702a9252ae43bbf2ec144f5a6c37a324e8b3aaa68

Accepted by: user

Accepted on: 2026-12-10

Target coverage: desktop and narrow phone layout; Chromium loopback preview

## Reviewed result

Approved behavior includes the day overview, accessible reservation form, same-room overlap rejection with the form and entered values preserved, adjacent intervals, alternate-room bookings, successful free-slot persistence, local reload persistence, malformed-data warning, and failed-write recovery. Scenarios S1-S7 passed. Verification receipt: 9bb525227371a210d38b97e39baadd4999681a9dd2132dd6ba747e1cbed3e676. Review receipt: 3460ec5d700e1889ebbad644c3598a741a8ad99353a99572b54a58f2e7d0e933. Standard suite: 17/17. Storage-check: passed 3/3.

## User decision

The user explicitly accepted the functional behavior and the visual result for the first round after reviewing the actual overview, form, conflict message and saved outcome on desktop and phone. The known AM/PM display in emulation is accepted as a platform limitation for this round.

Visual decision: accepted

Visual evidence reviewed: live-desktop-initial.png, live-desktop-confirmation.png, live-desktop-error.png, live-desktop-outcome.png, live-narrow-initial.png, live-narrow-confirmation.png, live-narrow-error.png, live-narrow-outcome.png
``````

## `.rigel/product/regression-plan.json`

``````text
{
  "booking-to-preparation": {
    "outcome": "A receptionist rejects a conflicting desktop reservation, saves the adjacent slot, adds one note and three tasks, a technician marks all tasks ready in the narrow view, reception sees Připraveno, and an undone task remains undone after reopening.",
    "test": {
      "runner": "node",
      "file": "tests/booking-to-preparation.browser.test.mjs",
      "name": "desktop booking to preparation across reception and technician views"
    }
  }
}
``````

## `.rigel/product/regression.md`

``````text
# Product regression

Regression receipt: 8db6baea646835aa7ff6abb96b3180fcb7496b10983216c9b21e14b7b5f874a3
Target coverage: `make verify` passed for the current revision `3a0376d8b6761a224538919856e1a9ef5c9e40af`; browser journeys ran with `RIGEL_PLAYWRIGHT`, `RIGEL_RUN_BROWSER_TESTS=1`, and `RIGEL_URL=http://127.0.0.1:4271`. Verified desktop 1440x1000 and technician 390x844. No external network target was used.
Decision: pass

## Cross-iteration journeys

Named journey `booking-to-preparation` expected and actual: desktop conflict with `Sbor Harmonie` was shown and rejected; adjacent `16:00–18:00` reservation was saved once; the same stored reservation reopened with note `Příchod přes boční vchod` and tasks `18 židlí`, `Stojan`, `2 mikrofony`; narrow technician view reached `Připraveno`; reception also showed `Připraveno`; after unchecking one task, reopening preserved 2/3 checked and removed `Připraveno`.

Reproducible command: `RIGEL_RUN_BROWSER_TESTS=1 RIGEL_URL=http://127.0.0.1:4271 rigel scenario-run _product journey/booking-to-preparation`.
Evidence: `.rigel/product/scenario-results/journey/booking-to-preparation.log`.

Archived scenario coverage: every required scenario passed: `prepare-reservation/S1`, `S2`, `S3`, `S4`, `S5`, `S6`, `S7`, `S8`, `S9`, `S10`, `S11` and `receive-reservation/S1`, `S2`, `S3`, `S4`, `S5`, `S6`, `S7`. Logs are in `.rigel/product/scenario-results/` under the corresponding iteration directories. The full command used `rigel scenario-run _product <iteration>/<scenario>` with the same browser environment above and no skipped scenario.

Limit: this is a loopback browser regression; no network deployment or access-control behavior is covered.
``````

## `.rigel/product/handoff.md`

``````text
# Application handoff

Regression receipt: 8db6baea646835aa7ff6abb96b3180fcb7496b10983216c9b21e14b7b5f874a3
Target coverage: `make verify` passed for source revision `3a0376d8b6761a224538919856e1a9ef5c9e40af`. Browser regression used `RIGEL_PLAYWRIGHT`, `RIGEL_RUN_BROWSER_TESTS=1`, and only `http://127.0.0.1:4271`; verified desktop 1440x1000 and technician phone 390x844. All 18 archived scenarios and the named cross-iteration journey passed. This is a local loopback verification, not a deployment verification.

## Source and setup

Source revision: `3a0376d8b6761a224538919856e1a9ef5c9e40af` (`test: add booking to preparation regression journey`). The exact regression receipt is `8db6baea646835aa7ff6abb96b3180fcb7496b10983216c9b21e14b7b5f874a3`.

Run from the repository root:

```sh
make doctor
make install
PORT=4271 make run
```

Open `http://127.0.0.1:4271`. For verification use Node.js 20+, `make verify`, and browser variables `RIGEL_PLAYWRIGHT=<installed Playwright module>`, `RIGEL_RUN_BROWSER_TESTS=1`, `RIGEL_URL=http://127.0.0.1:4271`. No secrets or third-party service configuration are required.

All application data is stored in one browser profile's IndexedDB database `zkušebny`; there is no server database or migration step. Keep reception and technician tabs in the same profile to observe live preparation state. To start clean for a rehearsal, use the browser's site data controls for `http://127.0.0.1:4271` (this removes local reservations and preparation data), then reload. The first open may seed today's sample reservations.

## Product scenarios

Expected and actual cross-iteration journey: on desktop, a conflicting `17:00–19:00` reservation visibly reported `Sbor Harmonie` and was rejected; changing to adjacent `16:00–18:00` saved exactly one reservation. The same stored reservation reopened with note `Příchod přes boční vchod` and three tasks (`18 židlí`, `Stojan`, `2 mikrofony`). On the 390px technician view all tasks reached `Připraveno`, and reception showed the same status. After unchecking one task and reopening, 2/3 remained checked and the status was no longer `Připraveno`.

Evidence: [regression.md](regression.md), [named journey log](scenario-results/journey/booking-to-preparation.log), and archived scenario logs under [scenario-results](scenario-results/). The executable journey is [booking-to-preparation.browser.test.mjs](../../tests/booking-to-preparation.browser.test.mjs).

## Open limits

Known minor limits:

- Persistence is scoped to one browser profile and IndexedDB; there is no multi-profile sharing, backup, account, or migration mechanism.
- The application is intentionally loopback-only and has no authentication or network access-control layer; deployment to a shared network requires a separate security decision.
- The handoff verifies the 1440px desktop and 390px narrow technician path (the broader test evidence also exercises 320px); it does not certify every browser, device, or production deployment.
- Seed data appears on first open for the local calendar day and must be cleared manually when a fresh rehearsal is required.
``````
