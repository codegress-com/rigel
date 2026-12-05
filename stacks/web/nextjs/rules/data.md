# Next.js data and application boundaries

## Choose the data path per feature

| Need | Default path |
| --- | --- |
| Read data to render a page or generate metadata | Server Component calls the owning feature's server-side read function directly |
| Submit an app-owned form | Server Action calls the use case after validation and authorization |
| Poll, paginate, refetch, or share remote results across interactive views | TanStack Query in the feature's client boundary, backed by an existing API or a Next.js Route Handler |
| Provide a contract to another client, receive a webhook, or accept a file | Route Handler or the existing API that owns the contract |
| Operate without a remote system | Local application state or the feature's persistence adapter as the source of truth |

A separate service such as NestJS belongs in the chosen profile or an approved architecture decision. Consider it when a domain needs independent operation, shared API ownership across products, or background processing outside the web runtime. Start the basic Next.js profile with its built-in server boundaries. Keep a single owner for each mutation when the architecture evolves. [Next.js Backend for Frontend](https://nextjs.org/docs/app/guides/backend-for-frontend).

## Source and import rules

- `src/app/` composes layouts, pages and entry points. A route-specific component can stay in a private folder under its route. Put shared business behavior under `src/features/<feature>/`.
- Feature rules and value types import other pure code and approved public contracts. Keep React, Next.js request types and ORM records outside those rules. The application use case owns the sequence of checks and updates. Persistence owns database queries, mapping and constraints.
- Put privileged adapters under the feature's `server/` boundary. Client components import serializable types and approved client functions. Avoid exporting server code from a shared barrel imported by both sides.
- At each privileged entry point validate route params, form fields and remote responses before using them. Check the actor, resource and operation at the owner. Return only client-needed fields and deliberate error states. Keep request internals and database diagnostics on the server.
- Give cross-feature consumers a small public interface. Do not import another feature's mutable aggregate, database model, deep helper or page state.

## TanStack Query when the client owns remote state

1. Place the stable QueryClient provider at the nearest layout that needs it. Keep keys, query functions and mutations with the owning feature. Keep local UI state and form drafts separate from the remote cache.
2. Use a typed transport helper that checks HTTP status and handles the cancellation signal. Put account or tenant scope, resource ID and relevant filters into the query key. Clear private cached data when the session changes.
3. After a successful mutation, reconcile the returned record or invalidate the exact affected keys. Use an optimistic update only when its rollback and conflict behavior are specified. Preserve form input and show an actionable error when a save fails.
4. Choose one owner for a value displayed to the user. When a Server Component prefetches a client-owned query, establish the hydration boundary and matching query key. Keep server-side query clients request-scoped. Avoid rendering one mutable value independently from both the server snapshot and the client cache.
5. Exercise initial loading, a stale or empty result, a denied or failed mutation, and the final correct data state. Use stable test fixtures and simulate an error at the actual transport boundary.

[Query keys](https://tanstack.com/query/latest/docs/framework/react/guides/query-keys) · [Advanced server rendering](https://tanstack.com/query/latest/docs/framework/react/guides/advanced-ssr)
