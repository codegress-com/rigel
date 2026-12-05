# Expo application data and native adapters

| Need | Default path |
| --- | --- |
| Screen controls, draft input or selection | Component or feature-local state |
| Remote API reads and mutations | A feature transport adapter. Use TanStack Query when results need shared client caching, invalidation, retries or refetching. |
| Durable structured local records | A persistence adapter with explicit migrations if the product needs them |
| Session credentials | Platform-backed storage on supported targets, behind a small authentication adapter |
| Sensors, notifications or device capabilities | A native adapter that exposes availability, permission and outcome to the feature |

`src/app/` defines Expo Router screens and navigation. Validate deep link data before it reaches a feature operation. Keep native imports and storage implementation behind the feature. Domain rules consume stable data and publish typed results so they can be tested without Expo. Keep API and device secrets outside bundle configuration.

For TanStack Query, keep a stable provider and feature-owned query keys. Use native connectivity and app lifecycle information where the product needs reconnect or foreground refetch. Add screen-focus refresh when a visible use case calls for it. Configure retries deliberately and avoid repeating unsafe writes. Treat persistent cache and offline edits as separate design decisions. Define how replay, conflicts and account changes affect local data. [TanStack Query on React Native](https://tanstack.com/query/latest/docs/framework/react/react-native).
