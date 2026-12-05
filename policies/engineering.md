# Engineering standards

Read this policy with the approved specification, applicable `AGENTS.md`, and the stack guide. Use the same terms for behavior in code, tests, and product copy. Record project-specific exceptions with their rationale and impact in the implementation design.

## Domain and boundaries

- Organize behavior around capabilities such as billing, booking, or inventory. Give each capability an owner for its rules and data. A small app can use feature modules with clear entry points. Split a bounded context when ownership, invariants, or change patterns actually differ.
- Put decisions and invariants in domain code that can run independently of rendering, a database, or network access. Application use cases coordinate permissions, transactions, and adapters. Routes, views, and platform callbacks translate input and output at the boundary.
- Use entities for identity and lifecycle, value objects for constrained values, and aggregates for rules that must stay consistent in a transaction. Add an adapter interface where I/O or a platform dependency needs a stable contract. Keep a single source of truth for each rule.
- Keep module responsibilities narrow and prefer existing abstractions and conventions. Carry errors with enough context for callers and diagnostics. Check compatibility with previously stored data, existing clients, retries, and concurrent writes where relevant.

## Choose the smallest useful structure

For a small feature, prefer a route or screen, a feature module, and a focused test. Introduce separate domain, application, and adapter files when a feature has real invariants, more than one entry point, or I/O that needs testing or isolation. Put business vocabulary in feature names. Share technical primitives and truly reusable components. Keep domain-specific code in the owning feature and expose a small public interface when another feature needs it.

Trace the normal path and one material failure through entry point, validation, rule, operation and user-visible result. Use an explicit failure or denied result when the caller can recover. Keep a single owner for mutable state and choose where it belongs. Start with route state, local UI state or the feature's data source. Add shared state, background work or abstraction when a concrete requirement needs it.

## Data and access

- Validate inputs at entry points and enforce authorization on the server or native boundary that owns the action. Scope access by principal, resource, and operation. Include explicit denied and invalid cases in acceptance scenarios where applicable.
- Keep credentials, signing material, and sensitive data out of source, logs, previews, and diagnostic artifacts. Document environment variable names and show synthetic examples. Request platform permissions only for the feature and provide a denial or recovery path.
- Use explicit schema migrations when storage changes. Preserve existing records and use transactions, constraints, or idempotency where partial writes or retries could break invariants. Document a safe recovery path for important data changes.
- Avoid exposing internal error details to users. Use actionable messages in the UI and structured diagnostics that avoid sensitive values.

## UI composition and design

| Layer | Responsibility |
| --- | --- |
| Atoms | Shared primitives and variants such as button, input, dialog, and select. Rigel classifies each imported shadcn/ui component as a shared atom. |
| Molecules | A small composition with one purpose, such as a filter field or a field with its label, hint, and error. |
| Organisms | A product region such as a searchable results list or editor. |
| Templates | Layout and navigation structure with slots for states and content. |
| Pages or screens | Real use-case data, route state, and actions wired into the template. |

Use shadcn/ui primitives on compatible React surfaces and native accessible primitives for native interfaces. Share semantic typography, spacing, focus, contrast, status, and interaction tokens. Put feature-specific behavior above the shared layer and keep variants purposeful. Use the hierarchy where it communicates ownership and keep simple features in fewer files.

Start from the approved look and user task. Use a restrained palette, clear type hierarchy, appropriate density, a prominent primary action, and familiar interaction patterns. Keep decorative labels and duplicate explanation out of the way. Review enough real content to reveal overflow, awkward wrapping, empty layouts, and weak hierarchy. Use legitimate assets and retain the brand's intended tone and rights.

Show consequential loading, empty, error, disabled, confirmation, and success states in context. For layouts check an appropriate narrow viewport and content growth. For interactions check focus order and restoration, labels, keyboard or touch behavior, contrast, and semantics. Match platform conventions for navigation and destructive actions.

## Dependencies and project checks

- Add dependencies for a named need and prefer existing capabilities where suitable. Pin upstream generators, commit lockfiles, and reproduce clean installs. Review lockfile changes and the origin of external code and assets.
- Route repeated setup, build, lint, test, docs, vulnerability, and license operations through Make. Adapt target recipes to the actual stack. Required unavailable checks fail or are recorded as incomplete. A placeholder script or a file presence check proves only its declared scope.
- For vulnerability findings, record advisory IDs, affected versions, inventory, and remediation or open issue. For licenses, check direct and transitive packages, including relevant JavaScript and native inventories. Flag copyleft, other unapproved terms, and unknown metadata. Changing policy requires an explicit project owner decision with scope and rationale. Keep out-of-coverage dependencies visible.
- Map tests and manual observations to acceptance scenarios. Use focused tests for invariants, integration tests for boundaries, and a small set of real application journeys. State exactly which environments ran. Independently review the diff, the rules, and the evidence for the same source revision.
- Keep user and development docs outside `.rigel/`. Update setup, run commands, configuration, migration, supported platform, and troubleshooting information when behavior changes. Store specs and workflow evidence in `.rigel/`.

## Test and review by observable behavior

Start with stable fixtures and a test at the cheapest boundary that provides confidence. Exercise rules with their edge values, integrations with invalid input and a failing dependency, and important journeys through their normal entry point. Assertions should observe the result and integrity of the affected records. Mock outside the boundary under test. Include a regression when fixing a reproducible defect. Confirm the standard Make target collects any new suite.

An independent reviewer traces a representative requirement from the approved spec through the entry point, owning rule, write boundary and actual test. They examine the diff that changes those areas, related `AGENTS.md` guidance, and the recorded revision. A claim of platform behavior needs evidence on that target. For a finding, record the affected file or scenario, user impact and the observation that would demonstrate a fix.

## Visual references and implementation

Use one semantic token set and shared components and variants across a comparison. Calibrate from rendered products with a similar primary task. Note useful evidence about hierarchy, density, controls, and empty or error states. Use a clear primary action, consistent spacing and control alignment, visible keyboard focus, and status indicators that remain legible without color. Keep the same fixture, text, controls, and states while comparing layouts. Narrow layouts preserve the essential actions and information even when their composition changes. Compare rendered desktop and narrow implementation states against the approved preview during review.

## Browser-local persistence

Where a specification uses browser-local persistence, validate stored data and user input at the boundary, including dates, and define an explicit recoverable path for malformed or unsupported data. Preserve recoverable data and communicate storage errors before reporting success. Apply each mutation against current state within a transaction or equivalent cross-tab coordination, such as a browser lock around the read, update, and write. A storage event can refresh the display. The mutation path still needs its own consistency guarantee.

Run `rigel storage-check` against the locally served implementation from the verified source revision. Close and reopen a page with the same storage and assert data survives. Seed malformed JSON and an impossible calendar day. Demonstrate recovery without normalizing the invalid day or losing any valid current records. Use two tabs to force overlapping writes, prove both accepted outcomes persist or that an explicit conflict is surfaced, and reload both tabs to confirm convergence. Force a storage write failure and check that the previous visible state remains and the app shows an accessible error. Record synchronization limits. The browser check writes revision-bound evidence under `.rigel/changes/<id>/implemented-ui/`.
