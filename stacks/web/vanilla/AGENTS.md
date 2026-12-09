# Web standards and Node.js

Use HTML for semantics, CSS for presentation, and browser modules for interactions. Keep feature rules in feature modules and enforce state transitions at the server boundary. Use native accessible controls and keep visible feedback in the owning view.

Keep the development server loopback-only. A service that will be reachable by other people needs a scoped access decision and a deployment that implements it. Start with Node built-ins and browser APIs. Adding third-party packages requires choosing an inventory, reviewing the resulting policy checks, and documenting setup changes.

Use `make run`, `make verify` and focused `node --test` tests. Cover the approved user-visible outcome and material failure paths, including keyboard use and narrow layouts when relevant.
