---
name: rgx-brief
description: Clarify the product journeys, boundaries, and success criteria before planning iterations.
---

# Clarify the product

Use when explicitly invoked. Run `rigel product brief`; read the existing brief and reuse prior answers. Work in the recorded conversation language. Capture the key journeys, relevant rules and failure paths, meaningful restrictions and required target environments. Ask only the highest-impact missing question and use provisional defaults for reversible choices. Read the decision ledger and carry unanswered access or privacy questions forward as open. A record contains an `id`, `category` (`access`, `privacy` or `product`), `status` (`open`, `assumed`, `confirmed` or `not-applicable`), and the `statement`. Use `applies_to` with iteration IDs when a decision only affects those items. Record `confirmed` after the user actually chooses. Do not equate an unlisted link with an access restriction.

Complete `.rigel/product/detail.md`. Set exactly one `Product UI: required` or `Product UI: none` line. Complete `.rigel/product/brand.md` with the supplied assets, references, rights, accessibility needs and starting direction, or explain why branding does not apply. For a product with an interface, suggest `/rgx-ui` to compare directions. Otherwise suggest `/rgx-roadmap`. End this phase.
