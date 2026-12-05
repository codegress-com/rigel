# Next.js profile

Use this profile for an application with a browser interface and optional server-side capabilities. The manifest uses pinned create-next-app, the App Router, TypeScript, Tailwind, ESLint, and pnpm.

## Project setup

1. Run `make doctor` and `make install`; review and commit the first lockfile.
2. Run `make run` to confirm the dev entry point. For shared UI, run `make ui-init` once if shadcn has not already been set up. Inspect the generated alias, theme, components, and lockfile. Prefer semantic application tokens.
3. Add real tests as the first verified behavior is implemented. The scaffold uses the built-in Node runner when the upstream package has no test script. Use Playwright for important browser journeys, with stable fixture data and assertions based on visible behavior.

## Structure and decisions

Use the project root `AGENTS.md` for the stack-specific source layout, coding rules and a worked feature path.

- Use `src/app/` for layouts, route handlers, and pages. Place runtime-neutral rules under a feature, for example `src/features/<feature>/domain/` when complexity merits it. Use cases coordinate data adapters in server-only modules. Keep auth and input validation close to server entry points.
- Use `src/components/ui/` for shadcn atoms, shared layouts where they are reusable, and feature-specific screens and compositions in the feature. Align loading and error boundaries with a meaningful task and account for narrow screens and long content.
- For durable shared relational data, evaluate PostgreSQL and Prisma against the project needs and existing data stack. Pin the chosen tools, keep DB credentials server-only, commit migrations, test against controlled data, and document initial setup and migration. Decide how to handle retries and concurrent writes when commands mutate shared records.

## Evidence

`make build` covers the production build and `make lint` covers configured rules. `make test` covers the test script in the consuming app. Inspect affected scenarios in a browser including focus, narrow width, error and empty states, and role or access transitions as applicable. Capture which browsers and environments ran. Dependency coverage starts with `pnpm-lock.yaml`; separately account for deployed runtimes or services introduced by the project.
