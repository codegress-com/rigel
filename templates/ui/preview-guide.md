# Preview contract

Run `rigel prepare ui <id>` to seed `ui/preview-plan.json` and this reference. Replace the example paths and observations. Use three layouts for a first design or a redesign, or one for scoped work. Match the user-approved brand, shared CSS, visible records and copy across options.

Capture three to five rendered benchmarks for a first design or an unfamiliar interaction. For a scoped change that reuses the established design, use `"references": []` and link the shared direction in `ui.md`. Keep distinct PNGs under `ui/references/`, record real HTTPS URLs and the observed screen and viewport, and describe a pattern to adopt and a pattern to avoid. Keep preview files and assets local. Review benchmark rights before redistributing captures.

Use shared baseline assertions and a journey. An assertion can be `visible`, `hidden`, `text`, `count` or `visible_count`. Interactions are `click`, `fill` and `select`. Every step has a CSS selector. Text, fill and select use a string value. Counts use an integer. The primary selector identifies a visible task record with different before and after text. Keep transient feedback outside the primary assertion.

Install the browser toolkit separately from application dependencies:

```sh
npm install --prefix "$HOME/.local/share/rigel-preview" --no-audit --no-fund playwright@1.58.2
"$HOME/.local/share/rigel-preview/node_modules/.bin/playwright" install chromium
```

Run `rigel visual <id> render`. The app-local runner checks the actual browser at both viewport sizes and binds the plan, sources and capture hashes. Run `rigel visual <id> command` for the same operation in a trusted local terminal if Chromium cannot launch in the coding host. Give the user the copyable command and wait for evidence. Keep the host sandbox intact.

For a durable state announced through a live region, put the state inside an `article`, `li`, `tr` or `[data-rigel-record]` container and set `primary.record` to the container selector. A journey step such as `{"action":"capture","selector":"dialog","value":"confirmation"}` captures the visible intermediate state at both sizes. Use stable labels that match `UI states` in the specification.

For a design-quality-enabled scope, complete `design-direction.md` before rendering. Inspect each candidate independently with the rendered desktop and narrow evidence. Record `preview-design-review.json` beside `ui.md` and run `rigel visual <id> quality` before presenting choices. Use the scorecard contract in the workflow evidence reference.
