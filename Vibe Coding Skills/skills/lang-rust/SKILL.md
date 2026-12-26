---
name: lang-rust
description: Rust engineering conventions for CLIs, services, and libraries. Use when working with .rs files, Cargo.toml, ownership and borrow errors, lifetimes, async with tokio and axum, serde, error handling with Result and thiserror, or Cargo build, test, clippy, and fmt workflows.
---

# Rust

Detect toolchain first: `rustc --version`, `cargo --version`, edition in `Cargo.toml` (2021 or 2024), workspace layout, and enabled features.

## Commands

| Task | Command |
|---|---|
| Build | `cargo build` |
| Run | `cargo run` or `cargo run -p <crate>` |
| Test | `cargo test` |
| Lint | `cargo clippy --all-targets -- -D warnings` |
| Format | `cargo fmt --check` then `cargo fmt` |
| Docs | `cargo doc --open` |
| Audit deps (if installed) | `cargo audit` |

## Layout

- Binary crate: `src/main.rs`, modules under `src/`.
- Library crate: `src/lib.rs` exports public API; `src/main.rs` thin wrapper.
- Workspace: `[workspace]` with `members = [...]`; shared deps in `[workspace.dependencies]`.
- Integration tests in `tests/`, unit tests in modules with `#[cfg(test)]`.

## Ownership and type patterns

- Model invariants with newtypes (`struct UserId(Uuid)`) and enums for states.
- Prefer borrowing (`&str`, `&[T]`, `&T`) in function parameters when ownership is not needed.
- Avoid cloning to silence borrow errors; understand the lifetime first, or restructure ownership.
- Return `Result<T, E>` from fallible code and `Option<T>` for absence. Never `unwrap()` or `expect()` outside tests and proven invariants.
- Error types per crate with `thiserror` for libraries; `anyhow` for application binaries with context (`.context("...")`).
- Use `?` with `From` conversions to keep code linear.
- Iterators over index loops when natural; avoid needless `collect()`.
- Strings: `&str` for borrowed text, `String` for owned; bytes for binary.
- Async: tokio runtime for services; do not hold `MutexGuard` across `.await` (use `tokio::sync::Mutex` if unavoidable); avoid blocking calls in async tasks (use `spawn_blocking`).

## Serde and axum notes

- Derive `Serialize`/`Deserialize` on DTOs; put wire types in a dedicated module; never use `#[serde(deny_unknown_fields)]` unless the contract requires it.
- axum: typed `State` shared via `Arc`; extractors implement `FromRequestParts` or `FromRequest`; map errors to responses with a central `IntoResponse` impl; tower layers for timeouts and tracing.

## Pitfalls

| Pitfall | Fix |
|---|---|
| Borrow checker fight on self-referential struct | Restructure to owned data or indices |
| `unwrap()` on external input | Return `Result`, validate |
| Cloning large data in loops | Borrow or use references / `Arc` |
| Blocking in async task | `spawn_blocking` or offload |
| `MutexGuard` held across await | Scope it or use async-aware lock |
| Feature unification surprises | Check `cargo tree -f "{p} {f}"` |
| Slow debug builds | Enable a dev profile with opt-level 1 and dependency optimization |

## Verify

- `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, and `cargo test` pass.
- No new `unwrap()`/`expect()` in non-test code paths.
- Public API error types documented and typed.
