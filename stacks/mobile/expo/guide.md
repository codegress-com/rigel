# Expo profile

Use this profile for an Android or iOS app built with Expo, React Native, TypeScript, and Expo Router. The manifest pins the default upstream generator and template. An explicit lint configuration and hydration-safe web theme hook are applied against the pinned output. Review the adaptation before upgrading the generator.

## Project setup

1. Run `make doctor` and `make install`; review and commit the lockfile. Follow the project docs for the required SDKs, simulators or devices, and native toolchains.
2. Run `make run` to launch the project. Use a development build when native integrations require one. Keep permission strings and plugin settings in the app configuration, and document their impact on each target.
3. Add a real package `test` script for domain and component behavior. Use Maestro for supported device journeys where appropriate. Keep simulator state and test accounts controlled.

## Structure and decisions

Use the project root `AGENTS.md` for the stack-specific source layout, coding rules and a worked feature path.

- Put navigation and screen wiring in the generated Expo Router app directory. Keep feature rules in feature modules and wrap native capabilities in adapters. Use accessible React Native primitives as atoms and apply semantic color, type, and spacing across platforms.
- Plan touch targets, safe areas, orientation, keyboard, platform back behavior, permission denial, interruption, and network loss as applicable. Simulate foreground and background transitions when features depend on them.
- Use SQLite when durable local app data calls for it. Keep migrations explicit and define who owns data when the app can work offline. For authenticated flows use platform-backed credential storage and keep personal information out of previews and logs.

## Evidence

`make build` checks the JavaScript export. `make build-android` and `make build-ios` run the native build and run commands and require their local toolchains. Record device or simulator, OS version, important scenarios, and permission and offline outcomes where required. Scanning starts at `pnpm-lock.yaml`. When native libraries are resolved in Gradle or CocoaPods, identify the actual native inventories and configure coverage or record the gap. A JavaScript export or dependency scan has only that scope.
