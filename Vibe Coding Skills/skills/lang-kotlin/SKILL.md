---
name: lang-kotlin
description: Kotlin engineering conventions for Android (Jetpack Compose), JVM backends, and multiplatform code. Use when working with .kt files, Gradle Kotlin DSL, coroutines and Flow, null safety, sealed classes, data classes, ktlint/detekt, or debugging Android and JVM Kotlin issues.
---

# Kotlin

Detect target and toolchain first: `./gradlew --version`, Kotlin plugin version in `build.gradle.kts`, target (Android, JVM server, multiplatform), and linter setup (ktlint, detekt).

## Commands

| Task | Android | JVM |
|---|---|---|
| Compile | `./gradlew :app:compileDebugKotlin` | `./gradlew compileKotlin` |
| Unit test | `./gradlew :app:testDebugUnitTest` | `./gradlew test` |
| Lint | `./gradlew lintDebug` and `./gradlew detekt` | `./gradlew detekt` |
| Format | `./gradlew ktlintFormat` if configured | same |

Use the project's Gradle wrapper.

## Conventions

- `val` by default; `var` only when mutation is required.
- Data classes for value data; sealed interfaces/classes for state machines and results; `object` only for stateless singletons.
- Null safety: eliminate `!!`; use `?.`, `?:`, `requireNotNull` with a message, or early return.
- Scope functions by intent: `let` for null transforms, `apply` for configuration, `run` for blocks producing a result, `also` for side effects. Do not nest more than two.
- Coroutines: `suspend` functions for async work; `Dispatchers.IO` for blocking I/O, `Dispatchers.Default` for CPU; structured concurrency with `coroutineScope`/`supervisorScope`; cancel on lifecycle end; `StateFlow` for UI state, `SharedFlow` for events.
- Composition over inheritance; extension functions for utilities without hiding side effects.
- Exhaustive `when` over sealed types; no `else` when all subclasses are covered.
- Result handling: `Result` or sealed result types instead of exceptions for expected failures.
- Strings: string templates, `trimIndent()`/`trimMargin()` for multiline.
- Java interop: annotate platform types carefully, use `@JvmStatic`/`@JvmOverloads` when needed from Java.

## Android / Compose notes

- Hoist state; stateless composables for previews; `remember` and `rememberSaveable` chosen deliberately; keys in `LazyColumn`.
- Side effects with `LaunchedEffect`, `DisposableEffect`, `rememberCoroutineScope`; never launch coroutines in composition directly.
- Material 3 tokens, `contentDescription` on icon-only controls, dynamic type and 48dp touch targets.
- Lifecycle-aware collection with `collectAsStateWithLifecycle`.

## Pitfalls

| Pitfall | Fix |
|---|---|
| `GlobalScope.launch` leak | Structured concurrency with lifecycle scope |
| Blocking call on main thread | `Dispatchers.IO`, strict mode checks |
| `!!` crash on nullable | Safe calls or explicit validation |
| Collecting Flow without lifecycle in UI | `collectAsStateWithLifecycle` |
| Data class `equals` on mutable fields | Keep data classes immutable |
| Heavy work in composable body | `remember` or effect/ViewModel |
| Platform type NPE from Java | Declare Java nullability annotations |

## Verify

- Gradle compile, unit tests, and detekt/ktlint pass.
- No `!!` or `GlobalScope` added.
- Compose previews not broken; state driven from ViewModel.
