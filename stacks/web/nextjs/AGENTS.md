## Next.js project guidance

Read the approved change, `.rigel/engineering.md`, and the relevant sections of `.rigel/stack-guide.md`. Follow the installed Next.js version when a framework API or convention matters.

### Load the rules for the current change

- Read `.rigel/stack-rules/data.md` before choosing a data path, integration, or persistence boundary.
- Read `.rigel/stack-rules/ui-and-tests.md` when composing screens, selecting primitives, or planning verification.

### Place code by ownership

| Location | Responsibility |
| --- | --- |
| `src/app/` | App Router segments, layouts, metadata, loading and error boundaries, route handlers, and page composition |
| `src/features/<feature>/` | Feature rules, use cases, feature UI, and their tests. Add subfolders when responsibilities actually diverge. |
| Feature `server/` modules | Privileged data access and integrations. Keep them out of client imports and mark modules with `server-only` where applicable. |
| `src/components/ui/` | Shared shadcn/ui atoms and their variants |
| `src/components/` | Shared layouts and compositions with a demonstrated cross-feature use |

A page that renames an item can compose a feature form. The Server Action authenticates the caller, validates the requested name and item ID, and authorizes the operation against the actual item. The use case owns the rename rule. The persistence adapter owns the write. Tests cover a valid rename, an invalid name and a denied item. Keep a small feature in a few files until it benefits from a split.

### Use the server and client deliberately

- Keep pages and layouts as Server Components by default. Put browser APIs, interactions and component state in small Client Component entry points. Pass minimal serializable values to clients.
- Fetch server data through the feature boundary. Use Server Actions for app-owned form mutations and Route Handlers when an actual HTTP client needs a contract. Treat both as externally reachable entry points.
- Authenticate and authorize on the server for each restricted read and write. Validate route params, form data and imported payloads at the boundary. Keep database handles, tokens and raw private records out of client props and public environment variables.
- Define who can see data and when it becomes stale before adding caching. Scope cache keys to the relevant ownership and inputs. Refresh affected views after successful mutations. Keep personalized results out of broadly shared caches.
- Reuse the generated TypeScript and ESLint settings. Model loading, denied, failed and successful states explicitly. Avoid blanket type casts, effect-driven copies of server data, global stores for local UI state, and a second API layer solely for a Server Component to call it internally.

### Compose the interface

- Use the existing shadcn atoms first. Treat each imported shadcn component as an atom in the Rigel design system. Put product workflows, fetching and domain props into feature compositions. Keep the atom's keyboard and focus behavior when styling it.
- Use semantic theme tokens and shared variants for brand, feedback, focus and density. Check for an existing field, dialog or notification pattern before creating another. Use HTML landmarks and native form semantics where they fit.
- Follow the selected preview. Check long content, a meaningful narrow viewport, error recovery, keyboard focus and the primary action in the real browser. Route and form state should remain understandable on refresh when the spec calls for it.

### Verify the boundary

Use the root Makefile. Exercise pure domain rules, server input and authorization, and the affected browser journey. For browser-local data use the storage evidence contract. Record browsers, viewports, migrations or configuration changes and coverage limits. Review the lockfile and run both dependency checks after changing dependencies.

[Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components) · [Data security](https://nextjs.org/docs/app/guides/data-security) · [shadcn/ui theming](https://ui.shadcn.com/docs/theming)
