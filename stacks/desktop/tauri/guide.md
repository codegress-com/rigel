# Tauri profile

Use this profile for a Windows or macOS app with a React and TypeScript interface in the webview and Rust for OS-facing capabilities. The manifest pins the creator and requests Tauri 2.

## Project setup

1. Install the native prerequisites for each intended OS and architecture. Run `make doctor`, `make install`, and `make run`. Keep both the JavaScript and Cargo lockfiles in source.
2. Initialize the project's Vite-compatible shadcn setup when shared browser-surface atoms are needed. Reuse semantic tokens and prefer operating system conventions for desktop integration.
3. Wire a real package `test` script. Include Rust tests when native behavior changes, either under the same Make target or through another target included in verification. Add WebdriverIO automation for suitable journeys using a test-only driver configuration where supported.

## Structure and decisions

Use the project root `AGENTS.md` for the stack-specific source layout, coding rules and a worked feature path.

- Keep React views and domain workflows in regular feature modules. Keep Tauri commands and native adapters in `src-tauri/`. Define the frontend-to-native contract with explicit shapes, validate inputs on the Rust side, and make error status actionable in the interface.
- Give each window the smallest capability set. Scope file access and URL handling to the required operations. Keep shell, filesystem, native plugins, and untrusted input behind explicit boundaries. Review changes to app permissions as part of the diff.
- Use native file pickers and window behavior where they fit. Check menus, keyboard shortcuts, focus, text scaling, and cancellation around native dialogs and filesystem actions.

## Evidence

`make build` builds an unbundled binary for the host target. Record OS, architecture, toolchain, UI behavior, exercised native capabilities, and both `pnpm-lock.yaml` and `src-tauri/Cargo.lock` scan coverage. A macOS run establishes macOS evidence. Use an appropriate Windows host or runner for Windows acceptance. State checks limited by the target's available automation and observe the affected scenarios manually when appropriate.

On a fresh scaffold, `make install` creates the Cargo lockfile before installing JavaScript dependencies. Run `rigel readiness` from the app root to check both inventories.
