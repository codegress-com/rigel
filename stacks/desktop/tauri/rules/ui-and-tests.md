# Tauri UI and verification

Use shared shadcn atoms and semantic theme values for webview controls. Build dialog content, entity editors and result views in their owning feature. Use the OS dialog, shortcut or menu convention when the task crosses into the native shell. Keep shortcuts discoverable and restore focus after the operation. Check resize, text scaling and keyboard navigation. Display cancellation, permission denial and I/O failure explicitly.

| Change | Evidence |
| --- | --- |
| React-only behavior | A feature test or webview journey of the visible state |
| Native rule or persistence | A Rust test using controlled temporary paths with the relevant denied or interrupted case |
| JavaScript to Rust contract | A test of request and response shapes plus the visible outcome of a native error |
| Platform affordance | A real run on the intended OS and architecture with the affected window, dialog or shortcut |

Use the root Makefile and map Rust tests to the project verification plan when native code changes. A host binary proves compilation for that host. Record each runtime target exercised and both JavaScript and Cargo scan inventories. Keep any additional automation privileges inside test configuration.
