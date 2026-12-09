<img src="assets/rigel-symbol.png" alt="" width="56" height="56" align="right">

# Rigel

Rigel guides your coding agent from an app idea to reviewed source. You approve the scope before implementation and accept the result after verification and independent review.

## Get started

Paste this into your local AI coding assistant:

> Help me install Rigel and use it to create an app. Check that I have Node.js 22 or newer and Python 3.11 or newer. Run `npx --yes @codegress/rigel@latest setup` once they are ready. If anything needs my attention, tell me the next step in plain language. After setup, help me open my app folder and start with rgx-init. Then ask what I want my app to do.

You can also run the setup command directly once the package is published. If you have access to the GitHub repository, the [installation guide](docs/install.md) also covers [installing without npm](docs/install.md#install-without-npm).

- **New app.** Open an empty folder and start with `rgx-init`. [Build your first app](docs/user-guide.md#build-your-first-app)
- **Existing app.** Start with `rgx-onboard`. [Adopt a repository](docs/user-guide.md#adopt-an-existing-app)
- **Work in progress.** Check `rgx-status`. [Resume a change](docs/user-guide.md#resume-work-and-find-outputs)

## Pick a starting stack

[Web standards](stacks/web/vanilla/guide.md) · [Next.js (web)](stacks/web/nextjs/guide.md) · [Expo (mobile)](stacks/mobile/expo/guide.md) · [Tauri (desktop)](stacks/desktop/tauri/guide.md)

[Workflow](docs/workflow.md) · [Troubleshooting](docs/troubleshooting.md) · [Development](docs/development.md) · [Feedback](CONTRIBUTING.md) · [MIT License](LICENSE)
