---
name: lang-elixir
description: Elixir and Phoenix engineering conventions for concurrent backends and real-time apps. Use when working with .ex/.exs files, mix commands, pattern matching and the with expression, GenServer and supervision trees, Ecto schemas and changesets, Phoenix controllers and LiveView, or ExUnit tests.
---

# Elixir

Detect version first: `elixir --version`, `mix.exs` elixir/otp constraints, Phoenix version, and whether Ecto or LiveView is used.

## Commands

| Task | Command |
|---|---|
| Deps | `mix deps.get` |
| Compile | `mix compile --warnings-as-errors` |
| Dev server | `mix phx.server` or `iex -S mix phx.server` |
| Tests | `mix test` |
| Format | `mix format --check-formatted` then `mix format` |
| Static analysis | `mix credo --strict` and `mix dialyzer` if configured |
| Migrate | `mix ecto.migrate` |

## Conventions

- Pattern matching for control flow; function heads with pattern matches and guards over nested `if`.
- Tagged tuples for return values: `{:ok, value}`, `{:error, reason}`; never mix with bare values.
- `with` for chaining fallible steps; handle the `else` clauses explicitly.
- Immutable data and pipelines (`|>`) that read top to bottom; first argument is the data.
- Processes: GenServer for stateful processes, `Task` for one-off async work, `Registry`/`DynamicSupervisor` for dynamic children. Supervised children with restart strategies; never unsupervised `spawn` in application code.
- Shared state through ETS, `Agent`, or GenServer; prefer passing data over messages.
- Ecto: changesets validate and cast; contexts expose domain functions; `Repo.transaction` for multi-step writes; `preload` to avoid N+1; migrations reversible.
- Phoenix: thin controllers call contexts; plugs for auth; `render` with function components; LiveView keeps state in assigns, `stream` for large collections, `handle_event` validates input.
- Strings: binaries UTF-8; `~s`/heredocs for multiline; structs from modules not maps when shape matters.
- Documentation with `@doc`/`@spec` on public functions in libraries.

## Pitfalls

| Pitfall | Fix |
|---|---|
| `String.to_atom/1` on user input | Atoms are not garbage collected; use existing atoms or strings |
| Crash in GenServer `init`/`handle_call` | Let it crash; supervisor restarts; keep state consistent |
| Blocking call in LiveView mount | `assign_async` / `handle_async` for slow loads |
| N+1 in templates | `preload` in context query |
| Unmatched `with` else clause | Add catch-all or explicit error handling |
| Long-running work in request process | `Task.Supervisor.async_nolink` and track |
| Non-reversible migration | Write `down` or use `change` with reversible ops |
| Unformatted code failing CI | Run `mix format` before delivery |

## Verify

- `mix compile --warnings-as-errors`, `mix format --check-formatted`, `mix test` pass.
- No warning or credo issue introduced by new code.
- New processes are supervised; new queries preload associations used in rendering.
