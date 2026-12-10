[Rigel](../../README.md) · [Detailed walkthrough](workbook.md) · [Česky](visual-rework-cs.md)

# How the repair desk interface changed

Revision `31ec86b` passed the agreed operational checks. The project owner rejected the visual result after seeing it. The earlier visual review had rated it as passing. That score did not reflect the owner's decision. The recorded walkthrough keeps both pieces of evidence.

## Compare the same data

Both screenshots are taken in Chromium at 1280 px. They show the same five fictional repairs, including two completed items. The first is the recorded original. The second is the later local design rework, revision `b42f9b1`. I made that change after the feedback and inspected the result in the running app.

**Original**

![Original repair queue at 1280 px with five example items](images/rework-original-desktop.webp)

**Design rework**

![Reworked repair queue at 1280 px, with named columns and integrated search](images/rework-desktop.webp)

| What made the task harder | What changed | What to try |
| --- | --- | --- |
| The collection had no column labels to tie together the contact, status and action. | A shared four-column grid with column labels and the item description as the primary text. | Use similar rows and locate the intended repair and status without reading across every cell. |
| Search looked detached from the queue. | Search and the result count are part of the list toolbar. | Search for “kávovar”, then an unmatched value. Check the visible count and empty state. |
| Rows became long stacks on narrow screens. | The status sits beside the item. Contact and action have stable positions. The form has associated labels, inline errors and a clear save action. | At 390 px open the form and submit the required fields empty. |
| The add action and routine row actions competed in the original screen. | **Add item** uses the primary color and completing one record uses a lighter button. | Complete a coffee machine and check that other rows remain unchanged. |

[Reworked list on a phone-width viewport](images/rework-mobile.webp) · [Reworked form with errors at phone width](images/rework-mobile-form.webp)

## What ran again

- `make verify` ran 12 tests. Separate browser checks exercised the normal entry point.
- All five existing storage cases passed in Chromium. I repeated the blank form, search, completion, reopening in the same profile, overlapping tabs, and recovery after a forced write error.
- At 320, 390, 768, 1024 and 1280 px the rework had no horizontal overflow or page errors. A blank form moved focus to its first required field at each width. Both captures at the comparison widths used the same five records.

The new design revision is available for visual inspection. The recorded handoff applies to revision `31ec86b`.

## How Rigel's workflow changes

The follow-up [workflow pull request](https://github.com/codegress-com/rigel/pull/21) lists implemented screenshots by target and state when it presents a visual change for acceptance. Recording a new acceptance requires a distinct visual decision from the owner and the evidence they reviewed. The implementation guidance asks for early calibration of one working screen and rework before calling the interface ready for review.

Against a copy of the original pilot records, the new command showed all 12 screenshots and rejected an attempt to record fresh acceptance without `Visual decision`, returning exit code 2. The original archived handoff continued to pass. The runner checks the recorded decision and evidence. A person still judges the screens after seeing them.
