---
name: lang-go
description: Go engineering conventions for services, CLIs, and libraries. Use when working with .go files, go.mod, goroutines and channels, error handling, HTTP handlers with net/http or chi, testing with go test, race detection, or Go module and build issues.
---

# Go

Detect toolchain first: `go version`, module path in `go.mod`, Go version directive, and whether the project uses `chi`, `gin`, `echo`, or `fiber`.

## Commands

| Task | Command |
|---|---|
| Run | `go run ./cmd/server` |
| Build | `go build ./...` |
| Test | `go test ./...` |
| Race tests | `go test ./... -race` |
| Vet | `go vet ./...` |
| Format | `gofmt -l .` then `gofmt -w .` |
| Tidy deps | `go mod tidy` |
| Staticcheck (if installed) | `staticcheck ./...` |

## Layout

```
cmd/<app>/main.go     thin entrypoints
internal/<pkg>/       private application code
pkg/<pkg>/            public reusable packages (only when needed)
migrations/, docs/    assets
```

Keep packages cohesive; avoid `util` and `common` dumping grounds.

## Conventions

- Accept interfaces, return structs. Define interfaces at the consumer, not the producer.
- Pass `context.Context` as the first parameter through all I/O boundaries; never store it in a struct.
- Errors: return early, wrap with context using `fmt.Errorf("loading user %d: %w", id, err)`. Check with `errors.Is`/`errors.As`. No `panic` for normal errors.
- Goroutines always have a known stop condition: `ctx.Done()`, `done` channel, or `errgroup`.
- Protect shared state with `sync.Mutex` or `sync/atomic`, or communicate via channels; run tests with `-race`.
- Use `errgroup` from `golang.org/x/sync` for concurrent tasks with error propagation.
- HTTP: Go 1.22+ supports method and path patterns in `http.ServeMux`. Set timeouts on `http.Server` (`ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout`). Limit body size with `http.MaxBytesReader`. Always close response bodies and check errors.
- JSON: explicit struct tags; handle unknown fields with decoding options when needed; validate input before use.
- Resources: `defer f.Close()` right after opening; check close errors for writes.
- Logging: `log/slog` structured logging.
- Testing: table-driven tests, `t.Run`, `t.TempDir()`, `t.Cleanup`, `httptest` for handlers.

## Pitfalls

| Pitfall | Fix |
|---|---|
| Loop variable capture in goroutines | Go 1.22+ fixes per-iteration vars; copy explicitly if older |
| Nil map write panic | Initialize with `make` before writing |
| Closing over a loop's `err` | Declare error inside loop or use `errgroup` |
| Unbuffered channel deadlock | Buffer or separate goroutine with known exit |
| Ignoring `rows.Err()` after iteration | Always check it |
| Context leak from `context.Background` in requests | Derive from request context |
| Large allocations in hot path | Reuse buffers, benchmark with `go test -bench` |
| Accidental struct copy containing mutex | Use pointer receivers / `go vet` |

## Verify

- `go build ./...`, `go vet ./...`, and `go test ./... -race` pass.
- `gofmt -l .` returns nothing.
- No leaked goroutines in new concurrent code; new errors are wrapped.
