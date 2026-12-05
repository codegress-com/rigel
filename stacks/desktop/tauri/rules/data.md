# Tauri native and remote data boundaries

| Need | Default path |
| --- | --- |
| Window UI state or a form draft | React component or feature state |
| Local file, database or OS operation | A typed feature adapter calling a named Rust command |
| Remote API data with shared cache, invalidation or refetch | A typed transport with TanStack Query where the React client owns those results |

Keep the authoritative native operation in Rust. Keep UI presentation and remote cache orchestration in the owning React feature. TanStack Query can coordinate results in a webview. A local `invoke` call can stay a direct feature operation when it only has one caller and simple state. Choose a stable owner for durable data when more than one window reads or writes it.

Validate command inputs on the Rust side. Assign capabilities to the window and operation that need them and restrict filesystem scope. Define request and response types that match across the boundary. Map I/O failures into actionable error categories with private diagnostics on the native side. For a file export, include destination validation, cancellation, an incomplete-write cleanup policy and handling for a destination that already exists. Keep shell arguments and raw paths away from generic frontend interfaces.

Review changes to the command surface, plugin permissions, window labels and content security policy together. Route extended I/O through an appropriate native execution boundary and exercise failure using a controlled fixture. [Tauri commands](https://v2.tauri.app/develop/calling-rust/) · [Capabilities](https://v2.tauri.app/security/capabilities/).
