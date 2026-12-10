# Small web apps without third-party dependencies

Use this profile for focused browser apps where HTML, CSS and Node.js built-ins meet the scope. It starts with a local HTTP server and a minimal page. Choose a framework when the approved features justify its dependencies.

Run `make doctor`, `make install`, then `make run`. The app listens only on this computer. Use `make verify` after adding real application tests. `make build` and `make lint` perform built-in syntax checks. The dependency checks validate the dependency-free declaration and fail if packages or a lockfile are added without configuring inventory coverage.

Use `public/` for browser resources. Keep server handlers and feature rules outside that folder. Register new public paths explicitly. Add acceptance tests using the built-in Node test framework, including browser-backed tests when the related behavior is visible in the UI.

The starter uses Node.js 20.0.0 or later and the built-in Node test runner. If the application adds a built-in that requires a newer release, declare the new minimum and built-ins in `.rigel/project.json` so doctor diagnoses an incompatible executable.
