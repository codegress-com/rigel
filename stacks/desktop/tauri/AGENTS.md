## Tauri project guidance

Read the approved change, `.rigel/engineering.md`, and the relevant sections of `.rigel/stack-guide.md`. Preserve the established React, Vite and Tauri 2 conventions.

### Load the rules for the current change

- Read `.rigel/stack-rules/data.md` before choosing a data path, integration, or persistence boundary.
- Read `.rigel/stack-rules/ui-and-tests.md` when composing screens, selecting primitives, or planning verification.

### Place code by ownership

| Location | Responsibility |
| --- | --- |
| `src/` | React app shell, window UI and feature entry points |
| `src/features/<feature>/` | Feature views, presentation state, use-case composition and typed calls to native adapters |
| `src/components/ui/` | Shared shadcn/ui atoms and variants for the webview |
| `src-tauri/src/` | Typed native commands, privileged use cases and OS-facing adapters |
| `src-tauri/capabilities/` | Access assigned to the specific windows or webviews that need it |

For export, the feature UI opens a save dialog and sends a typed request to the native command. Rust validates the data and the destination under the intended file-access rules. The native adapter owns the write and cleanup of interrupted output. The UI presents cancellation, successful export and write failure as separate states. Test the behavior with a temporary file before exercising the actual dialog on the target OS.

### Keep the native boundary narrow

- Treat arguments from the webview as untrusted. Validate and authorize them at the native boundary. Keep command inputs and errors small and typed, and give the business rule one owner across Rust and TypeScript.
- Wrap `invoke` and plugin calls around typed feature operations. Return actionable error categories to the UI. Keep Rust credentials, private paths and diagnostic detail out of UI responses unless the user needs them.
- Limit window capabilities and plugin scopes to the approved action. Review affected capability files and content security policy with the change. Avoid arbitrary filesystem or shell interfaces from the webview, widened capabilities as a workaround, and remote content in a privileged window.
- Put blocking file or process work behind an appropriate native execution boundary. For mutations that cross file or process boundaries, plan cancellation, cleanup, concurrency and recovery. Handle user-selected files and target filesystem differences deliberately.

### Compose the interface

- Reuse shadcn atoms and semantic tokens where applicable. Keep app-specific behaviors in feature components, and keep menus, dialogs and shortcuts aligned with the OS when native affordances exist.
- Verify keyboard navigation, focus restoration after dialogs, resize, text scaling and closing behavior for affected windows. Ensure feedback is visible when a native action is cancelled, denied or fails.

### Verify the boundary

Use the root Makefile. Test native behavior in Rust with controlled fixtures and cover the frontend-to-native contract when it changes. Exercise real capabilities and UI on the intended OS and architecture. Keep automation settings that grant additional access in test configuration. Record the JavaScript and Cargo inventories and run both dependency checks. A successful host build is evidence for that host target.

[Tauri commands](https://v2.tauri.app/develop/calling-rust/) · [Capabilities](https://v2.tauri.app/security/capabilities/) · [Content security policy](https://v2.tauri.app/security/csp/) · [shadcn/ui theming](https://ui.shadcn.com/docs/theming)
