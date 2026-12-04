# Contributing to Rigel

Feature requests and bug reports are welcome through the repository's issue templates. Feature implementation is maintainer-led during the initial development phase. If you have an implementation proposal, open a short issue first so the maintainers can discuss scope.

## Maintainer workflow

1. Start from the latest `main` on a `feature/<short-name>` or `fix/<short-name>` branch.
2. Keep commits and pull request titles and descriptions in English.
3. Run `make verify` and document target-specific verification.
4. Open a pull request into `main`. Review the changes and require the **verify** check to pass before squash-merging.
5. Update user documentation when commands, outputs, or behavior change.

The intended server policy requires pull requests, passing CI, and resolved review conversations, and blocks direct updates and force pushes to `main`. Repository administrators manage GitHub enforcement.
