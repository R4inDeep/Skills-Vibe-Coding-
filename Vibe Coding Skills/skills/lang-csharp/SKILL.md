---
name: lang-csharp
description: C# and .NET engineering conventions for web APIs, desktop, and libraries. Use when working with .cs files, .csproj/.sln, dotnet CLI, async/await, LINQ, records, nullable reference types, ASP.NET Core, Entity Framework Core, or xUnit/NUnit tests.
---

# C#

Detect SDK and target first: `dotnet --version`, `TargetFramework` in `.csproj` (for example `net8.0` or `net9.0`), nullable setting, and test framework.

## Commands

| Task | Command |
|---|---|
| Restore/build | `dotnet build` |
| Run | `dotnet run --project src/App` |
| Test | `dotnet test` |
| Format | `dotnet format` |
| Add package | `dotnet add package <Name>` |
| Watch | `dotnet watch run` |

## Conventions

- Enable `<Nullable>enable</Nullable>` and treat warnings seriously.
- Async all the way: `async Task`/`async Task<T>`, pass `CancellationToken`, never `.Result`/`.Wait()` in request paths, `async` does not need `ConfigureAwait(false)` in modern ASP.NET Core.
- `record` for DTOs and immutable value data; `class` for entities with behavior.
- Use dependency injection through constructors in ASP.NET Core; register services in `Program.cs` with clear lifetimes (scoped for DbContext).
- LINQ for queries; materialize with `ToListAsync` only when needed; avoid N+1 by projecting with `Select` and using `Include`.
- Model validation with DataAnnotations or FluentValidation at API boundaries.
- Use `ILogger<T>` structured logging; no `Console.WriteLine` in services.
- `using` statements for `IDisposable`; `await using` for async disposables.
- Pattern matching and switch expressions for state handling.
- Nullable analysis: fix warnings by narrowing, not with `!`.

## Pitfalls

| Pitfall | Fix |
|---|---|
| Async deadlock from `.Result` | Await instead |
| `DbContext` shared across threads | Scoped lifetime per request |
| `DateTime.Now` in business logic | `DateTimeOffset.UtcNow` injected via `TimeProvider` |
| String concatenation in loops | `StringBuilder` |
| Catching `Exception` broadly | Catch specific exceptions; log and rethrow or handle |
| Enum serialization mismatch in JSON | Explicit `JsonStringEnumConverter` or string DTOs |
| Large tracked EF queries | `AsNoTracking()` for reads |
| Module-level static mutable state | Scoped services or explicit synchronization |

## Testing

- xUnit, NUnit, or MSTest matching the project. Use `WebApplicationFactory` for integration tests and EF Core in-memory or SQLite for repository tests.
- One assertion focus per test; name tests by behavior.

## Verify

- `dotnet build` and `dotnet test` pass with no new nullable warnings.
- Cancellation tokens flow through async methods.
- No sync-over-async or broad exception swallowing in added code.
