---
name: lang-dart
description: Dart and Flutter engineering conventions for cross-platform mobile, web, and desktop apps. Use when working with .dart files, pubspec.yaml, Flutter widgets and state management, Dart null safety, async streams, flutter test/analyze, or fixing layout and build issues.
---

# Dart

Detect SDK and Flutter version first: `dart --version`, `flutter --version`, `environment.sdk` and `flutter` constraints in `pubspec.yaml`.

## Commands

| Task | Command |
|---|---|
| Get packages | `flutter pub get` (or `dart pub get`) |
| Run | `flutter run` |
| Analyze | `flutter analyze` |
| Test | `flutter test` |
| Format | `dart format .` |
| Build | `flutter build apk --release` / `flutter build web` / `flutter build ios` |

## Conventions

- Sound null safety: prefer non-nullable types; avoid `!` unless invariant is proven; use `late` deliberately.
- `final` locals and fields wherever possible; `const` constructors for widgets with constant args.
- Immutable state with `copyWith`; `freezed`/`json_serializable` when the project uses code generation (run `dart run build_runner build --delete-conflicting-outputs` after changes).
- State management: follow the project's choice (Riverpod, Bloc, Provider, signals). Separate UI widgets from business logic.
- Widgets: small, focused widgets; extract when build methods exceed roughly 60 lines; pass callbacks up, data down.
- Async: `Future` for one-shot, `Stream`/`StreamController` for sequences; cancel subscriptions in `dispose`; handle errors with `try/catch` or `onError`.
- Error handling: typed exceptions, avoid catching `Error` types as control flow.
- Imports: package imports over deep relative imports; keep barrel files light.
- Naming: `lowerCamelCase` identifiers, `UpperCamelCase` types, `snake_case.dart` files.

## Flutter layout and accessibility

- `const` widgets reduce rebuilds; `Key` for lists and stateful children; `ListView.builder` for long lists.
- Avoid unbounded height/width inside `Column`/`Row` (use `Expanded`, `Flexible`, `SizedBox`).
- Use `MediaQuery` textScaler checks; layouts must hold at 200% text scale.
- `Semantics`/`contentDescription` for icon-only buttons; 48dp minimum touch targets.
- Honor `MediaQuery.disableAnimations` / `accessibleNavigation` and reduced motion.
- Theme via `ThemeData`/`ColorScheme.fromSeed` tokens rather than hardcoded colors in widgets.

## Pitfalls

| Pitfall | Fix |
|---|---|
| `setState` after dispose | Check `mounted`; cancel async work |
| Rebuilding whole tree from a top-level notifier | Scope providers/selectors |
| Overflowing `Row` on small screens | `Expanded`/`Flexible`, `Wrap`, responsive breakpoints |
| Blocking JSON parse on UI isolate | `compute()` or `Isolate.run` for large payloads |
| Hardcoded colors/clients ignoring Theme | Tokens from theme extensions |
| `BuildContext` across async gaps | Check `mounted`, capture dependencies before await |
| Platform channel call on wrong thread | Follow plugin API; main isolate for UI |

## Verify

- `flutter analyze` reports no issues; `dart format --output=none --set-exit-if-changed .` passes if used.
- `flutter test` passes; widget tests cover new states.
- Layout checked on a small and a large screen size, and at 200% text scale.
- No `!` or `late` introduced without proof.
