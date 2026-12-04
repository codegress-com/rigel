<img src="assets/docs/rigel-hero.svg" alt="" width="1080">

# Rigel

**Build an app with your coding agent, from the first brief to reviewed source.** Shape requirements and compare UI previews in chat. You approve the scope before the agent builds it and accept the result after verification and independent review.

[Install Rigel](docs/install.md) · [Build your first app](docs/user-guide.md#build-your-first-app) · [Browse the workflow](docs/workflow.md)

## Choose where to start

- **I have an app idea.** Open a project folder in your agent, invoke `rgx-new`, and describe what someone should be able to do. [Follow the first app tutorial](docs/user-guide.md#build-your-first-app).
- **I have a codebase.** Open its repository and invoke `rgx-onboard` to capture how the app works today before proposing a change. [Adopt an existing app](docs/user-guide.md#adopt-an-existing-app).
- **I have work in progress.** Invoke `rgx-status` to see the next step and which decision or check is holding it up. [Resume work](docs/user-guide.md#resume-work-and-find-outputs).

## How a change moves through Rigel

[![Set scope, approve, build, verify and review, accept, then hand off.](assets/docs/change-workflow.svg)](docs/workflow.md)

You start each phase in the agent chat. The approved scope, review findings, and acceptance record stay with the project. Verification records the actual Makefile results for the source revision under review. The handoff gives the receiving team that revision and instructions to build and run it.

## Pick a starting stack

| Building | Built-in profile |
| --- | --- |
| A browser app | [`web/nextjs`](stacks/web/nextjs/guide.md) |
| An Android or iOS app | [`mobile/expo`](stacks/mobile/expo/guide.md) |
| A Windows or macOS app | [`desktop/tauri`](stacks/desktop/tauri/guide.md) |

Use the [adoption guide](docs/user-guide.md#adopt-an-existing-app) for a repository with an existing stack.

[Get unstuck](docs/troubleshooting.md) · [Develop Rigel](docs/development.md) · [Ask a question or share feedback](CONTRIBUTING.md) · [MIT License](LICENSE)
