---
name: lang-swift
description: Swift engineering conventions for iOS, macOS, and server-side Swift. Use when working with .swift files, SwiftUI views, Swift Package Manager or Xcode projects, optionals, async/await and actors, Swift 6 concurrency errors, or XCTest and Swift Testing suites.
---

# Swift

Detect platform and toolchain first: `swift --version` (or Xcode version), `Package.swift` vs `.xcodeproj`, deployment target, and Swift language mode (5 or 6).

## Commands

| Task | Command |
|---|---|
| Build package | `swift build` |
| Test package | `swift test` |
| Run package | `swift run` |
| Xcode build | `xcodebuild -scheme <Scheme> -destination '<destination>' build` |
| Xcode test | `xcodebuild test -scheme <Scheme> -destination '<destination>'` |
| Format / lint | `swift format` and `swiftlint` if configured |

## Conventions

- Value types (`struct`, `enum`) by default; classes for identity, shared mutable state, or frameworks requiring them.
- Optionals: avoid `!` force unwrap and `try!`; use `guard let`, `if let`, `??`, or fail with a clear error. `@unchecked Sendable` only with documented invariants.
- Errors: `Error` enums with associated values; `throws` and `try`; `Result` only for callbacks/APIs expecting it.
- Concurrency: `async`/`await`, structured `TaskGroup`, actor isolation for shared mutable state, `@MainActor` for UI state. Enable strict concurrency checks where possible. Avoid detached tasks unless isolation is intentional.
- Protocols for seams and testability; protocol extensions for shared defaults.
- `Codable` DTOs with explicit `CodingKeys` when wire names differ; dates with ISO8601 strategy.
- Access control: default internal, `private` for implementation details, `public` for package API.
- Use `defer` for cleanup; `autoreleasepool` in loops over large object graphs on Apple platforms.

## SwiftUI notes

- `@Observable` models owned by a parent and passed as `@State`/`@Environment`; `@State` for view-local value state; `@Binding` for child mutation.
- Keep `body` cheap: no network, no heavy computation; derive display state in model or computed helpers.
- Identity: stable `id` in `ForEach`; avoid indices for dynamic lists.
- Accessibility: labels for icon-only controls, Dynamic Type with text styles, VoiceOver order, 44pt touch targets.
- Animation from `withAnimation` or `.animation(_:value:)`; respect `accessibilityReduceMotion`.

## Pitfalls

| Pitfall | Fix |
|---|---|
| Retain cycle with closures capturing self | `[weak self]` or `unowned` where proven |
| `@StateObject`/`@ObservedObject` misuse | Correct wrapper for ownership |
| Force unwrap crash from storyboard/IBOutlets | Guard and fail safely |
| Concurrency warnings under Swift 6 | Isolate to actor/MainActor, use `Sendable` types |
| `DateFormatter` created per row | Cache or use `Date.FormatStyle` |
| Main-thread UI update from background | `@MainActor` or `await MainActor.run` |
| Large synchronous work on main thread | `Task.detached`/`Task` + actor boundaries |

## Verify

- `swift build` and `swift test`, or `xcodebuild` build and test, pass for the touched scheme.
- No new force unwraps or `try!`.
- Concurrency diagnostics clean under the project's language mode.
- UI states check Dynamic Type and VoiceOver labels.
