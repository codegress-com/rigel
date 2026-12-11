[Rigel](../../README.md) · [Documentation](README.md) · [Česky](../cs/reference.md)

# Rigel reference

| Task | Skills |
| --- | --- |
| Prepare a project | `rgx-init`, `rgx-new`, `rgx-brief`, `rgx-ui`, `rgx-roadmap` |
| Deliver a change | `rgx-spec`, `rgx-ui` when needed, `rgx-plan`, `rgx-implement`, `rgx-verify`, `rgx-review`, `rgx-accept`, `rgx-archive` |
| Close the product | `rgx-regression`, `rgx-handoff` |
| Find the next step or adopt a project | `rgx-status`, `rgx-onboard` |

| Path | Contains |
| --- | --- |
| `.rigel/brief.md`, `.rigel/product/` | Brief, roadmap, shared visual direction and handoff |
| `.rigel/changes/<id>/` | Specification, plan and review of one change |
| `.rigel/reports/` | Verification and regression reports |
| `.rigel/specs/`, `.rigel/archive/` | Accepted behavior and archive records |
| App `README.md`, `Makefile` and `docs/` | App instructions and development commands |

Run `rigel --help` in the terminal for the installed CLI. See the [complete workflow](../workflow.md), [stack and coverage reference](../verification-coverage.md), and [development documentation](../development.md).

## Starting stacks

Tell your assistant where the app should run and what you need it to do. It can suggest a stack, the tools used to build and run the app.

| Target | Starting points |
| --- | --- |
| Web | [Web standards](../../stacks/web/vanilla/guide.md) for a browser app with no server code, or [Next.js](../../stacks/web/nextjs/guide.md) when you need both browser and server features |
| Mobile | [Expo](../../stacks/mobile/expo/guide.md) for Android and iOS |
| Desktop | [Tauri](../../stacks/desktop/tauri/guide.md) for a desktop application |
