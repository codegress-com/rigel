# Engineering standards

## Domain-driven design

Use the terms in the accepted specification consistently in code, tests, and product copy. Organize complex behavior around business capabilities and their ownership boundaries. Put business invariants and decisions in the domain, coordinate use cases in the application layer, and isolate persistence, I/O, and framework details behind clear boundaries. Use entities, value objects, aggregates, and repository interfaces where the domain calls for them. A small project can keep a compact structure with explicit boundaries.

Keep dependencies pointing toward business policy. Validate data and permissions at entry points. Cover domain rules with focused tests and prove wired behavior with integration or acceptance tests. Prefer clear modules, explicit contracts, and reuse when there is established repetition.

## Atomic Design

Use atoms, molecules, organisms, templates, and pages to describe composition. Every imported shadcn/ui component is a Rigel atom. Keep these primitives in a shared UI directory and reuse variants and semantic tokens across the application. Compose domain-aware molecules and organisms from those atoms. Templates establish layout and pages supply actual content and task state.

Use shadcn/ui as the preferred base in browser-based React profiles. With native surfaces, use the platform's accessible primitives as atoms and apply the same composition model. Use related typography, spacing, focus, contrast, status, and responsive patterns across the app.

Review the real interface for empty, loading, failure, and narrow-screen states where relevant. Include keyboard behavior and meaningful action names. Treat an architectural or visual exception as a reasoned decision recorded with the change.
