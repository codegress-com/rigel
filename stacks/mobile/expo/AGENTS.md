## Expo project guidance

- Use Expo Router for navigation and regular feature modules for business behavior. Isolate storage, networking, sensors, and native integrations behind the owning feature boundary.
- Use React Native accessible primitives and platform navigation, safe area, keyboard, and back conventions. Request device permissions in context and design denied and recovery states.
- Use the root Makefile and identify platform-specific behavior in evidence. Exercise affected native features on the target device or simulator and document what each target check covers.
