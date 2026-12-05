# Next.js UI and verification

## Place each component

| Component | Place and dependencies |
| --- | --- |
| Button, Input, Select, Dialog or another shadcn primitive | `src/components/ui/` as an atom. Use semantic theme tokens and the primitive's documented composition. |
| Reusable field with label and error | A shared molecule composed from atoms. Accept values, labels and callbacks. |
| Reusable toolbar or navigation region | A shared organism composed from atoms and molecules. Keep it independent of feature fetching and permissions. |
| Reusable application shell | A shared template with layout slots. |
| Booking editor, inventory row, or similar product region | The owning feature or route-private folder. Compose shared controls and pass feature data from its view. |

Look for an existing primitive or variant before creating one. Check the configured shadcn registry when an applicable atom is missing. Keep a form or table in the feature until a stable, domain-neutral pattern has demonstrated reuse. Avoid nested interactive elements and preserve the generated primitive's focus, keyboard and accessibility behavior.

For forms, keep one explicit input schema at the boundary. Share constraints with the client where useful and validate again in the server operation. Show field errors with associated labels, preserve input on a failed save, and end with a clear next action. Use the same catalog for supported locales, including validation copy, and format dates and numbers at the view boundary. Keep rendering deterministic across hydration.

| Change | Evidence |
| --- | --- |
| Domain rule | A focused test beside the feature or in its existing suite covering a valid and invalid transition |
| Server action or route | An integration case reaching the real boundary with valid input plus denied access or bad input |
| Interaction | An actual browser journey with role or label selectors and a visible result, focus order and relevant error or empty state |
| Responsive composition | A rendered narrow view and the normal desktop view with realistic copy and fixture sizes |
| Browser-local persistence | The Rigel storage checks for reopen, malformed data, overlapping writes and write failure |

Run the root Make targets and check test collection. A screenshot demonstrates layout and visible state. Use browser interactions to verify data changes and keyboard behavior. [shadcn/ui theming](https://ui.shadcn.com/docs/theming).
