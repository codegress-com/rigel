[Rigel](../../README.md) · [Documentation](README.md) · [Česky](../cs/tutorial.md)

# Build a reading list

[Install Rigel](install.md), create an empty folder for this project and open it in your assistant. Send one skill at a time in chat. The examples use Codex syntax. In Claude Code, replace the leading `$` with `/`.

1. Run `$rgx-init`, then `$rgx-new`. Say “I want a small browser app where I can save links to articles and find them after reopening.”
2. Run `$rgx-brief` to agree on who uses the list and what saving a link means. Use `$rgx-ui` to review the look and `$rgx-roadmap` to approve the work order and starter.
3. Run `$rgx-spec`. Check that a valid link is visible after reopening and agree how the app should respond to an invalid link. Resolve any visual decision the assistant identifies, then approve the shown scope.
4. Run `$rgx-plan`, `$rgx-implement` and `$rgx-verify` separately. Open the running app at the address your assistant gives you. Save a sample article and refresh. Check that the link stays visible. Try an invalid link.
5. Run `$rgx-review` and address any blocking findings. Run `$rgx-accept` to check the behavior and, if requested, explicitly accept the implemented appearance. Then run `$rgx-archive`.
6. When the agreed work is archived, run `$rgx-regression` and `$rgx-handoff`. The handoff should identify the verified source and the steps to run it.

If Rigel pauses, use `$rgx-status` to see the next step. [Look up phases and saved files](reference.md).
