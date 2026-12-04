## Next.js project guidance

- Use the App Router under `src/app/`. Keep routes responsible for routing and response composition. Use server components by default and client components for browser state and interaction.
- Put domain modules and use cases near the owning feature. Keep secrets, services with privileged access, and persistence in server-only modules. Validate inputs and enforce access on each server action or route boundary.
- Keep shadcn/ui primitives in shared `components/ui/` and feature compositions in their feature modules. Use semantic tokens and cover browser responsiveness, keyboard navigation, and visible states.
- Use the root Makefile. Document production builds, any database migration procedure, and which browser journeys ran. Review initial choices in `.rigel/stack-guide.md`.
