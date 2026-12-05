---
name: rgx-ui
description: Render and compare UI directions for a draft specification before final approval.
---

# Select a user interface direction

Use when explicitly invoked. Read the draft scope, brand notes, the UI sections of `.rigel/engineering.md`, and the stack AGENTS guidance. Use the platform control and navigation patterns in that guide. Pick the most consequential journey and the realistic synthetic records, messages, and failure states needed to compare it. Use the same records, words, interactions, component variants, type, and tokens in every option.

Inspect three to five relevant rendered benchmarks in a browser. For each, save its URL, the screen and viewport inspected, a capture or observation, a pattern to adopt, and a pattern to avoid. Prefer products that solve a similar task or information-density problem. Apply the observations to the current brand and scope.

For the first visual direction or a substantial redesign, render three options with meaningfully different hierarchy, navigation, or layout. For a scoped change, render one preview using the existing design. Use one shared stylesheet and reusable component layer. On compatible web surfaces use shadcn-compatible primitives as atoms and keep the preview variants aligned with the stack's production components. For native apps use accessible platform primitives and label what an HTML representation can establish.

1. Run `rigel prepare ui <id>`. Set `rigel visual <id> pending --kind first` for a substantial redesign. Write the preview files and browser plan inside the change's `ui/` directory. Read the generated `ui/preview-guide.md` and edit the seeded manifest. Keep the browser toolkit outside the app manifest and lockfile.
2. Run `rigel visual <id> render`. Check that the first screen and an observable before/after journey agree across candidates. Include a relevant validation or failure assertion and an actual content or state change. Fixture counts must match the rows or items shown. Keep every action within scope. Use a common validation and primary action in both viewport sizes.
3. Give actual desktop and narrow captures and the runnable references to a fresh independent reviewer. Ask for concrete findings against typography, alignment, density, token and component consistency, action hierarchy, status contrast, keyboard focus, and whether every task-essential field and action remains readable and reachable at narrow sizes. Inspect meaningful empty and error states. Revise any material finding, rerender, and review the revised files. Write checked states and outcome in `ui.md`, with `Visual reviewer: <reviewer>`, the current `Visual receipt: <digest>` from Rigel and `Visual review: pass` only after a pass.
4. Use `rigel visual <id> links` for absolute preview paths. Present clickable Markdown links with angle brackets around paths that contain spaces. Link each reference and capture by relative path inside `ui.md`. Describe the layout differences briefly and ask which to use. After the user's choice, record it with `rigel visual <id> selected <relative-html-path>`.
5. If Chromium cannot launch, use `rigel visual <id> command` and present the exact command for a trusted local terminal. Check the resulting receipt before recording selection. If the preview cannot be rendered or independently checked, explain the reason. Ask explicitly whether to defer and record that decision with `rigel visual <id> deferred "<reason approved by the user>"`. Complete `ui.md` with the reason, the user decision, and any design choices and validation left open.

Suggest `/rgx-spec <id>` to approve the selected specification version. End this phase.
