---
name: lang-java
description: Java engineering conventions for services, libraries, and JVM applications. Use when working with .java files, Maven or Gradle builds, Spring Boot, records and sealed types, streams, virtual threads (Java 21+), JUnit tests, or debugging classpath and concurrency issues.
---

# Java

Detect build tool and version first: `java -version`, `mvn -version` or `./gradlew --version`, `pom.xml` or `build.gradle(.kts)` source/target compatibility.

## Commands

| Build | Compile | Test | Package |
|---|---|---|---|
| Maven | `./mvnw -q compile` | `./mvnw test` | `./mvnw -q package` |
| Gradle | `./gradlew compileJava` | `./gradlew test` | `./gradlew build` |

Use the project's wrapper scripts, not a globally installed Maven/Gradle.

## Conventions

- Target the project's configured Java LTS version; use records, sealed interfaces, pattern matching, and switch expressions when source level allows (17+).
- Immutability by default: `final` fields, records for value objects, `List.copyOf` for defensive copies.
- Streams and collectors for transformations; avoid streams when a simple loop is clearer or needs checked exceptions.
- `Optional` for return values where absence is expected; not as fields or parameters.
- Null safety: annotate with `@Nullable`/`@NonNull` if the project uses them; validate constructor arguments with `Objects.requireNonNull`.
- Exceptions: checked only for recoverable contract; unchecked for programming errors; never swallow; use try-with-resources for closeables.
- Concurrency: prefer `ExecutorService`, `CompletableFuture`, and immutable data; on Java 21+ use virtual threads for blocking I/O with bounded concurrency; document thread-safety.
- `equals`/`hashCode` via records or IDE-generated; consistent with `compareTo`.
- Logging via SLF4J (`LoggerFactory`), parameterized messages, no `System.out` in libraries.

## Pitfalls

| Pitfall | Fix |
|---|---|
| `==` on strings/boxed integers | `equals`, or primitives |
| Mutating collections returned by methods | Return unmodifiable views/copies |
| `HashMap` iteration order assumption | Use `LinkedHashMap` or `TreeMap` |
| Catching `Exception` and ignoring | Catch specific, log with context |
| Resource leak on exception | try-with-resources |
| Thread pool exhaustion with blocking calls | Virtual threads (21+) or sized pools + timeouts |
| `String.format` in hot loops | `StringBuilder` |
| Time zone bugs | `java.time` (`Instant`, `ZonedDateTime`) |

## Spring Boot notes

Constructor injection, `@Valid` on request DTOs, `@RestControllerAdvice` for error mapping, `@Transactional` on service methods, actuator health checks. `spring.jpa.open-in-view=false` avoids lazy loading in views.

## Verify

- `./mvnw test` or `./gradlew test` passes from the project root.
- No new compiler warnings or unchecked casts.
- Resources closed, exceptions specific, added concurrency bounded or documented.
