# Expo UI and verification

Put accessible React Native atoms and semantic variants in `src/components/ui/`. Compose recurring, domain-neutral controls in the shared component area. Put feature screens, forms and list row behavior in the owning feature. Keep the route responsible for arguments, navigation and screen composition. Reuse an existing control before adding another package or creating a second accessibility behavior.

Check safe areas, font scaling, long labels, keyboard visibility and expected hardware or gesture back behavior. Keep the primary action reachable. For a permission request, the feature explains its purpose before the system prompt where appropriate. Render the pending, denied and recoverable states. Preserve unsaved input when a system action is cancelled or the app is interrupted.

Use a pure unit test for domain behavior and an adapter case for failed I/O. Run the default Make checks and confirm which suites ran. A JavaScript export verifies bundling. Use a development build and a target device or simulator for affected native behavior. Record OS, device and which permission, navigation or lifecycle cases actually passed. Evaluate native dependency changes against the corresponding inventory. [Expo development builds](https://docs.expo.dev/develop/development-builds/introduction/).
