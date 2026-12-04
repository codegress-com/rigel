## Tauri project guidance

- Keep Tauri commands small and typed. Validate arguments and enforce access in the Rust code that owns file, OS, or process actions. Give windows only the capabilities they use.
- Keep app behavior and UI in regular feature modules. Use shared React atoms for the webview interface and native conventions for menus, dialogs, shortcuts, focus, and close behavior.
- Use the root Makefile. Check the Rust and JavaScript dependency inventories and exercise affected integrations on the target operating system. Keep automation instrumentation in test builds.
