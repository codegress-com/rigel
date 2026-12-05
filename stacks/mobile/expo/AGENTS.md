## Expo project guidance

Read the approved change, `.rigel/engineering.md`, and the relevant sections of `.rigel/stack-guide.md`. Preserve the Expo SDK and Router conventions established by the project.

### Load the rules for the current change

- Read `.rigel/stack-rules/data.md` before choosing a data path, integration, or persistence boundary.
- Read `.rigel/stack-rules/ui-and-tests.md` when composing screens, selecting primitives, or planning verification.

### Place code by ownership

| Location | Responsibility |
| --- | --- |
| `src/app/` | Expo Router segments, layouts, navigation guards, deep-link and screen wiring |
| `src/features/<feature>/` | Screen compositions, application behavior, feature rules, and tests |
| Feature adapters | Network, local storage, sensors and native modules for the feature |
| `src/components/ui/` | Shared accessible native atoms and semantic UI variants |

For a note-capture flow, the route validates its navigation inputs and opens a feature screen. The feature owns draft and save behavior. Native storage or a remote API sits behind an adapter when the flow uses it. The screen can render editing, saving, saved and failed outcomes using shared controls. A focused test checks that failed writes preserve the draft and allow retry.

### Use native capabilities deliberately

- Use Expo Router for navigation and shared layouts. Validate external deep-link params. Navigation guards help people reach the right screen. Access to protected data remains enforced at its owning service.
- Keep network and storage state explicit. For offline or background work define retry, duplicate prevention, conflict behavior and what the user sees when the app returns to the foreground. Add those facilities when the scope needs them.
- Use SDK-compatible Expo modules for device capabilities. Request permissions in context and cover denied, restricted and revoked states as applicable. Declare the required permissions and config plugins in app configuration. Use platform-backed credential storage such as SecureStore on supported targets. Keep credentials out of ordinary app preferences, route params, previews and logs.
- Keep platform differences at small adapter or component boundaries. Avoid checking the platform throughout a feature, session secrets in bundle configuration, silent retries that duplicate writes, and heavyweight global state for one screen.

### Compose the interface

- Use accessible React Native primitives and Expo navigation. Apply shared typography, spacing and feedback tokens to reusable native atoms. Keep task orchestration in feature compositions.
- Honor safe areas, font scaling, touch targets, keyboard and back behavior. Check the screen with long labels and realistic data. Use a list designed for the expected data size. Provide visible feedback for saves, network changes and permission denial.

### Verify the boundary

Use `make` for install, development and verification. Use a development build when a changed native module or configuration needs it. Match evidence to the affected Android or iOS target. Exercise the relevant simulator or device, including permissions, foreground transitions, keyboard or offline behavior when part of the scope. Record the OS and environment. The JavaScript export covers bundling. Native build and runtime evidence come from the corresponding target. Identify any resolved Gradle or CocoaPods inventory and record its scan coverage.

[Expo Router conventions](https://docs.expo.dev/router/basics/core-concepts/) · [Development builds](https://docs.expo.dev/develop/development-builds/introduction/) · [SecureStore](https://docs.expo.dev/versions/latest/sdk/securestore/)
